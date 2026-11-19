"""Run a fixed offline load against an immutable application revision."""

import argparse
import json
import math
import os
import secrets
import sqlite3
import subprocess
import sys
import tempfile
import time
import zipfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from datetime import datetime
from pathlib import Path

import httpx
from workload import (
    ACKNOWLEDGMENT,
    APPROVAL,
    BURST_WAIT,
    CASE_MERCHANT,
    CASE_SENDER,
    DRIVER,
    RECEIPT,
    SEED_QUESTION,
    SUMMARY,
    WAKE_QUESTION,
    WORKER_INTERVAL,
    Merchant,
)

HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parents[1]
POLL_SECONDS = 0.1
METRICS = (
    "active_turn_workers",
    "max_turn_workers",
    "pending_burst_people",
    "active_coordination_workers",
    "max_coordination_workers",
    "pending_coordination_wakes",
    "lock_wait_failures",
)


def archive_revision(repository, revision, folder):
    git = ["git", "-C", str(repository)]
    sha = subprocess.check_output(
        [*git, "rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}"],
        text=True,
    ).strip()
    archive = folder / "source.zip"
    subprocess.run([*git, "archive", "--format=zip", f"--output={archive}", sha], check=True)
    source = folder / "app"
    with zipfile.ZipFile(archive) as bundle:
        bundle.extractall(source)
    archive.unlink()
    return sha, source


def child_environment(secret):
    system_keys = {
        "SYSTEMROOT",
        "WINDIR",
        "TEMP",
        "TMP",
        "TMPDIR",
        "PATH",
        "LANG",
        "LC_ALL",
        "PYTHONTZPATH",
    }
    environment = {key: value for key, value in os.environ.items() if key.upper() in system_keys}
    return environment | {"WASEL_LOAD_LOCAL_SECRET": secret, "PYTHONUTF8": "1"}


def wait_for(description, timeout, poll):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        result = poll()
        if result is not None:
            return result
        time.sleep(POLL_SECONDS)
    raise TimeoutError(f"Timed out waiting for {description}")


class ServiceRun:
    fixture_script = HERE / "offline_service.py"

    def __init__(self, folder, source, args, report):
        self.folder, self.source, self.args, self.report = folder, source, args, report
        self.secret = secrets.token_urlsafe(24)
        self.process = self.client = None
        self.cursor = 0
        self.recipient_messages = {}

    def start(self, *fixture_options):
        launch_file = self.folder / "launch.json"
        launch_file.unlink(missing_ok=True)
        environment = child_environment(self.secret)
        executable = sys.executable
        if os.name == "nt" and sys.prefix != sys.base_prefix:
            # The Windows venv redirector otherwise starts a grandchild we cannot kill via Popen.
            environment["__PYVENV_LAUNCHER__"] = executable
            executable = sys._base_executable
        command = [
            executable,
            "-B",
            str(self.fixture_script),
            str(self.source),
            str(self.folder),
            str(self.args.merchants),
            str(self.args.delay),
            str(self.args.turn_workers),
            str(self.args.coordination_workers),
            *fixture_options,
        ]
        with (self.folder / "service.log").open("a", encoding="utf-8") as log:
            log.write(f"\nStarting offline service ({' '.join(fixture_options) or 'load'})\n")
            log.flush()
            self.process = subprocess.Popen(
                command,
                cwd=self.folder,
                env=environment,
                stdin=subprocess.PIPE,
                stdout=log,
                stderr=subprocess.STDOUT,
            )
        self.report.setdefault("spawned_pids", []).append(self.process.pid)

        def launched():
            self.check_process()
            if launch_file.exists():
                return json.loads(launch_file.read_text(encoding="utf-8"))
            return None

        launch = wait_for("the offline service to bind", self.args.timeout, launched)
        self.client = httpx.Client(
            base_url=f"http://127.0.0.1:{launch['port']}",
            headers={"X-Wasel-Secret": self.secret},
            timeout=self.args.timeout,
            trust_env=False,
        )

        def ready():
            self.check_process()
            try:
                return self.client.get("/health").raise_for_status().json()
            except httpx.ConnectError:
                return None

        wait_for("HTTP readiness", self.args.timeout, ready)
        self.report["launcher"] = launch
        self.report.setdefault("launches", []).append(launch)

    def check_process(self):
        if self.process is not None and self.process.poll() is not None:
            raise RuntimeError(f"Offline service exited with code {self.process.returncode}")

    def close(self, *, abrupt=False):
        if self.client is not None:
            self.client.close()
            self.client = None
        if self.process is None:
            return None
        process = self.process
        if abrupt:
            self.check_process()
            process.kill()  # Keep stdin open until the OS has terminated the child.
            process.wait(timeout=12)
            process.stdin.close()
        else:
            process.stdin.close()
            try:
                process.wait(timeout=12)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
                self.report["errors"].append(
                    "Offline service did not shut down after closing stdin"
                )
            if process.returncode:
                self.report["errors"].append(f"Offline service exit code {process.returncode}")
        self.process = None
        return process.returncode

    def event(self, merchant, stage, **payload):
        return self.post_event(merchant.event(stage, **payload))

    def post_event(self, event):
        started = time.time()
        response = self.client.post("/channel/events", json=event).raise_for_status()
        return {
            "event": event,
            "sent_at": started,
            "accepted_at": time.time(),
            "route": response.json()["route"],
        }

    def sample(self):
        self.check_process()
        status = self.client.get("/health")
        health = status.json()
        workers = {key: health[key] for key in METRICS if key in health}
        if workers:
            self.report["worker_samples"].append(
                {"at": time.time(), "pid": self.process.pid, **workers}
            )
        if health.get("lock_wait_failures"):
            raise RuntimeError(
                f"Service reported {health['lock_wait_failures']} lock wait failures"
            )
        if status.is_error or health["burst_errors"] or health.get("turn_timing_failures"):
            raise RuntimeError(f"Service reported errors: {health}")
        while True:
            messages = (
                self.client.get(
                    "/channel/sent",
                    params={"after": self.cursor, "limit": 100},
                )
                .raise_for_status()
                .json()["messages"]
            )
            for message in messages:
                self.recipient_messages.setdefault(message["recipient"], []).append(message)
                self.report["replies"].append(message)
                self.cursor = message["sequence"]
            if len(messages) < 100:
                return health

    def sql(self, database, query, values=()):
        path = (self.folder / database).as_uri()
        with closing(sqlite3.connect(f"{path}?mode=ro", uri=True, timeout=1)) as connection:
            return connection.execute(query, values).fetchall()

    def evidence(self):
        return {
            "shipments": [
                {"number": number, "merchant": merchant, "source": source}
                for number, merchant, source in self.sql(
                    "simulator.sqlite3",
                    "SELECT number, merchant, source FROM orders ORDER BY rowid",
                )
            ],
            "pending_intake": self.sql("wasel.sqlite3", "SELECT COUNT(*) FROM topic_pending")[0][0],
        }

    def containing(self, sender, marker):
        return [
            message
            for message in self.recipient_messages.get(f"whatsapp:{sender}", [])
            if marker in message["text"]
        ]


def timestamp(message):
    return datetime.fromisoformat(message["sent_at"]).timestamp()


def send_details(run, merchant):
    messages = []
    for index, text in enumerate(merchant.details()):
        if index:
            time.sleep(0.05)
        messages.append(run.event(merchant, f"details-{index}", kind="text", text=text))
    return messages


def exercise(run):
    report = run.report
    merchants = [Merchant(index) for index in range(1, run.args.merchants + 1)]
    for merchant in merchants:
        report["inputs"].append(run.event(merchant, "menu", kind="menu", menu="order"))
    run.sample()
    if not all(len(run.recipient_messages.get(f"whatsapp:{m.sender}", [])) == 1 for m in merchants):
        raise RuntimeError("Expected one order menu greeting per merchant")
    seed = run.containing(CASE_SENDER, SEED_QUESTION)
    if (
        len(report["replies"]) != len(merchants) + 1
        or len(seed) != 1
        or report["launcher"]["portal_order"] not in seed[0]["text"]
    ):
        raise RuntimeError("Expected one coordination setup question for the website order")
    report["setup_through_sequence"] = run.cursor

    with ThreadPoolExecutor(max_workers=len(merchants)) as senders:
        for merchant_messages in senders.map(lambda m: send_details(run, m), merchants):
            report["inputs"].extend(merchant_messages)
        details = [item for item in report["inputs"] if "-details-" in item["event"]["message_id"]]
        detail_start = min(item["sent_at"] for item in details)

        def summaries_ready():
            run.sample()
            return all(run.containing(m.sender, SUMMARY) for m in merchants) or None

        wait_for("an order summary for every merchant", run.args.timeout, summaries_ready)
        for event in senders.map(
            lambda m: run.event(m, "approve", kind="text", text=APPROVAL),
            merchants,
        ):
            report["inputs"].append(event)

    def drained():
        health = run.sample()
        if not all(run.containing(m.sender, RECEIPT) for m in merchants):
            return None
        if not run.containing(DRIVER, WAKE_QUESTION) or health["jobs"] != {"done": len(merchants)}:
            return None
        if run.evidence()["pending_intake"]:
            return None
        wake = json.loads((run.folder / "wake.json").read_text(encoding="utf-8"))
        (wake["state"],) = run.sql(
            "wasel.sqlite3",
            "SELECT state FROM coordination_deadlines WHERE deadline_id=?",
            (wake["id"],),
        )[0]
        return (wake, time.time()) if wake["state"] != "pending" else None

    wake, drained_at = wait_for(
        "receipts, coordination wake and drained queues",
        run.args.timeout,
        drained,
    )
    report["wake"] = wake
    report["backlog_clear_seconds"] = round(drained_at - detail_start, 3)
    # Observe another scheduler cycle to catch an extra send after the expected results arrive.
    time.sleep(BURST_WAIT + 2 * WORKER_INTERVAL)
    run.sample()
    verify(run, merchants, details)


def verify(run, merchants, details):
    report = run.report
    report["evidence"] = run.evidence()
    shipments = report["evidence"]["shipments"]
    messages = [m for m in report["replies"] if m["sequence"] > report["setup_through_sequence"]]
    shipment_counts = Counter(order["merchant"] for order in shipments)
    expected = Counter([merchant.merchant_id for merchant in merchants] + [CASE_MERCHANT])
    errors = report["errors"]
    if shipment_counts != expected:
        errors.append(f"Missing or duplicate shipments: expected {expected}, got {shipment_counts}")
    if report["evidence"]["pending_intake"]:
        errors.append("Some intake messages remain in the durable queue")
    split_sender = f"whatsapp:{merchants[0].sender}"
    combined = run.sql(
        "usage/turns.sqlite3",
        "SELECT COUNT(*) FROM turns WHERE person=? AND messages=2 AND outcome='task'",
        (split_sender,),
    )[0][0]
    report["evidence"]["combined_detail_bursts"] = combined
    if combined != 1:
        errors.append("Expected the first merchant's two detail messages in one turn")
    reply_counts = Counter((m["recipient"], m["text"]) for m in messages)
    if duplicates := [key for key, count in reply_counts.items() if count > 1]:
        errors.append(f"Duplicate replies: {duplicates}")

    wake_messages = run.containing(DRIVER, WAKE_QUESTION)
    if (
        len(run.recipient_messages.get(f"whatsapp:{DRIVER}", [])) != 1
        or len(wake_messages) != 1
        or report["launcher"]["portal_order"] not in wake_messages[0]["text"]
    ):
        errors.append("Expected one wake reply to the driver about the website order")
    else:
        report["wake"]["reply_seconds"] = round(
            timestamp(wake_messages[0]) - report["wake"]["due_at"],
            3,
        )
    first_summary = min(timestamp(m) for m in messages if SUMMARY in m["text"])
    if report["wake"]["due_at"] >= first_summary:
        errors.append("The coordination wake was due after intake started replying")

    for merchant in merchants:
        summaries = run.containing(merchant.sender, SUMMARY)
        acknowledgments = run.containing(merchant.sender, ACKNOWLEDGMENT)
        receipts = run.containing(merchant.sender, RECEIPT)
        orders = [
            order["number"] for order in shipments if order["merchant"] == merchant.merchant_id
        ]
        personal_replies = [m for m in messages if m["recipient"] == f"whatsapp:{merchant.sender}"]
        if (
            any(len(group) != 1 for group in (summaries, acknowledgments, receipts))
            or len(personal_replies) != 3
        ):
            errors.append(f"{merchant.sender}: expected one summary, acknowledgment and receipt")
            continue
        summary, receipt = summaries[0], receipts[0]
        if not all(excerpt in summary["text"] for _, _, _, excerpt in merchant.fields):
            errors.append(f"{merchant.sender}: the summary lost details or belongs to someone else")
        reported_number = receipt["text"].partition(RECEIPT)[2].lstrip().partition(" ")[0]
        if orders != [reported_number]:
            errors.append(f"{merchant.sender}: receipt does not match its shipment")
        first_send = min(x["sent_at"] for x in details if x["event"]["sender"] == merchant.sender)
        report["first_reply_seconds"][merchant.sender] = round(
            timestamp(personal_replies[0]) - first_send,
            3,
        )

    allowed = {f"whatsapp:{m.sender}" for m in merchants} | {f"whatsapp:{DRIVER}"}
    if unexpected := {m["recipient"] for m in messages} - allowed:
        errors.append(f"Unexpected reply recipients: {sorted(unexpected)}")
    if any(WAKE_QUESTION in m["text"] and m["recipient"] != f"whatsapp:{DRIVER}" for m in messages):
        errors.append("The wake question went to the wrong person")


def write_report(folder, report):
    (folder / "result.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    timing = report["first_reply_seconds"]
    samples = report["worker_samples"]
    peak = {
        key: max(row[key] for row in samples if key in row)
        for key in METRICS
        if any(key in row for row in samples)
    }
    status = "FAIL" if report["errors"] else "PASS"
    lines = [
        f"# Offline service load test · {status}",
        "",
        f"Application {report['app_sha']}",
        "",
        f"Settings {json.dumps(report['settings'], sort_keys=True)}",
        "",
        f"Backlog clear time {report.get('backlog_clear_seconds', 'unavailable')} seconds.",
        (
            f"Coordination wake reply {report.get('wake', {}).get('reply_seconds', 'unavailable')} "
            "seconds after it was due."
        ),
        f"Peak sampled worker and queue counts {peak or 'unavailable on this version'}.",
    ]
    if timing:
        lines += ["", "| Merchant | First reply (s) |", "| --- | ---: |"]
        lines.extend(f"| {merchant} | {seconds:.3f} |" for merchant, seconds in timing.items())
    lines += ["", "## Integrity checks", ""]
    lines.extend(f"- {issue}" for issue in report["errors"])
    if not report["errors"]:
        lines.append("- One matching shipment and receipt per merchant. All intake work drained.")
        lines.append(
            "- One coordination wake reply to the intended driver. Zero duplicate replies."
        )
    lines += [
        "",
        "Exact HTTP inputs, agent replies and sampled metrics are in result.json.",
    ]
    (folder / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{status} {report['app_sha']} {folder / 'report.md'}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", required=True, help="Commit or ref from the application repo")
    parser.add_argument("--repo", type=Path, default=WORKSPACE / "WASEL")
    parser.add_argument("--merchants", type=int, default=12)
    parser.add_argument("--delay", type=float, default=0.6, help="Seconds per scripted intake call")
    parser.add_argument("--turn-workers", type=int, default=8)
    parser.add_argument("--coordination-workers", type=int, default=4)
    parser.add_argument("--timeout", type=float, default=90, help="Seconds per workload phase")
    args = parser.parse_args()
    if not 1 <= args.turn_workers < args.merchants <= 50:
        parser.error("Require 1 <= turn workers < merchants <= 50")
    if args.coordination_workers < 1 or any(
        not math.isfinite(value) or value <= 0 for value in (args.delay, args.timeout)
    ):
        parser.error("Coordination workers, delay and timeout must be positive")

    scratch = WORKSPACE / "scratch" / "service-load"
    scratch.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix="run-", dir=scratch))
    sha, source = archive_revision(args.repo, args.revision, folder)
    report = {
        "app_sha": sha,
        "settings": {
            "merchants": args.merchants,
            "model_delay_seconds": args.delay,
            "requested_turn_workers": args.turn_workers,
            "requested_coordination_workers": args.coordination_workers,
            "burst_wait_seconds": BURST_WAIT,
            "worker_interval_seconds": WORKER_INTERVAL,
            "poll_seconds": POLL_SECONDS,
            "timeout_seconds": args.timeout,
        },
        "errors": [],
        "inputs": [],
        "replies": [],
        "first_reply_seconds": {},
        "worker_samples": [],
    }
    run = ServiceRun(folder, source, args, report)
    try:
        run.start()
        exercise(run)
    except (OSError, ValueError, RuntimeError, httpx.HTTPError, sqlite3.Error) as error:
        report["errors"].append(f"{type(error).__name__}: {error}")
        if "launcher" in report:
            try:
                report["evidence"] = run.evidence()
            except sqlite3.Error as read_error:
                report["errors"].append(f"Could not read final database evidence: {read_error}")
    finally:
        run.close()
        write_report(folder, report)
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

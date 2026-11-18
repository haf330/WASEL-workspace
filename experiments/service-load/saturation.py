"""Verify M139 with saturated queues, an abrupt restart, and an uninterrupted control."""

import argparse
import json
import math
import os
import sqlite3
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from datetime import datetime
from pathlib import Path

import httpx
from check import LOCK_FAILURE, POOLS, check, read_json
from offline_service import write_json
from run import (
    WORKSPACE,
    ServiceRun,
    archive_revision,
    send_details,
    timestamp,
    wait_for,
)
from workload import (
    APPROVAL,
    BURST_WAIT,
    CASE_SENDER,
    GREETING,
    SEED_QUESTION,
    SUMMARY,
    WORKER_INTERVAL,
    Merchant,
)

PROFILES = {
    "small": (3, 3, 1, 1),
    "restart": (12, 8, 8, 4),
    "control": (12, 8, 8, 4),
}


class SaturationRun(ServiceRun):
    def sample(self):
        health = super().sample()
        self.report["last_health"] = health
        for active, limit, pending, setting in POOLS:
            expected = getattr(self.args, setting)
            if any(key not in health for key in (active, limit, pending, "lock_wait_failures")):
                raise RuntimeError(f"Missing M139 health metrics for {setting}")
            if health[limit] != expected or not 0 <= health[active] <= expected:
                raise RuntimeError(
                    f"{setting}: active={health[active]}, "
                    f"limit={health[limit]}, expected={expected}"
                )
        return health

    def durable_queues(self):
        return {
            "intake": [
                {"id": event_id, "person": person, "text": text, "attempts": attempts}
                for event_id, person, text, attempts in self.sql(
                    "wasel.sqlite3",
                    "SELECT dedupe_key, person, text, attempts FROM topic_pending "
                    "ORDER BY dedupe_key",
                )
            ],
            "wakes": [
                {"id": wake_id, "case_id": case_id, "due_at": due_at}
                for wake_id, case_id, due_at in self.sql(
                    "wasel.sqlite3",
                    "SELECT deadline_id, case_id, due_at FROM coordination_deadlines "
                    "WHERE kind='wake' AND state='pending' ORDER BY deadline_id",
                )
            ],
        }

    def start_phase(self, *, resume=False):
        options = ("--resume",) if resume else ()
        self.start("--wakes", str(self.args.wakes), *options)
        launch = self.report["launcher"]
        if launch["pid"] != self.process.pid or launch["resumed"] != resume:
            raise RuntimeError(f"Unexpected process launch record: {launch}")
        return launch


def portal_questions(run, orders):
    questions = run.containing(CASE_SENDER, SEED_QUESTION)
    return len(questions) == len(orders) and all(
        sum(order["number"] in question["text"] for question in questions) == 1 for order in orders
    )


def checkpoint(run, approvals, orders):
    expected_intake = sorted(
        (
            {
                "id": record["event"]["message_id"],
                "person": f"whatsapp:{record['event']['sender']}",
                "text": record["event"]["text"],
                "attempts": 0,
            }
            for record in approvals
        ),
        key=lambda item: item["id"],
    )
    if any(record["route"] != "held" for record in approvals):
        raise RuntimeError("The service did not accept every approval into its intake queue")
    signals = {pool: run.folder / f"{pool}-entered.json" for pool in ("intake", "coordination")}

    def saturated():
        health = run.sample()
        if not all(
            health[active] == health[limit] < health[pending] for active, limit, pending, _ in POOLS
        ):
            return None
        if not all(path.exists() for path in signals.values()):
            return None
        return health

    health = wait_for(
        "both full pools, queued work and model fixture signals",
        run.args.timeout,
        saturated,
    )
    script_signals = {
        pool: json.loads(path.read_text(encoding="utf-8")) for pool, path in signals.items()
    }
    if any(signal["pid"] != run.process.pid for signal in script_signals.values()):
        raise RuntimeError("A checkpoint signal came from a different process")
    state = run.durable_queues()
    wakes = read_json(run.folder / "wakes.json")
    expected_wakes = sorted(
        ({key: wake[key] for key in ("id", "case_id", "due_at")} for wake in wakes),
        key=lambda item: item["id"],
    )
    # The store serializes SQLite due_at values at fixed microsecond precision.
    for wake in expected_wakes:
        wake["due_at"] = datetime.fromisoformat(wake["due_at"]).isoformat(timespec="microseconds")
    shipment_count = run.sql(
        "simulator.sqlite3", "SELECT COUNT(*) FROM orders WHERE source='wasel'"
    )[0][0]
    if (
        state["intake"] != expected_intake
        or state["wakes"] != expected_wakes
        or len(wakes) != run.args.wakes
        or {(wake["id"], wake["case_id"]) for wake in wakes}
        != {(order["id"], order["case_id"]) for order in orders}
        or any(datetime.fromisoformat(wake["due_at"]).timestamp() > time.time() for wake in wakes)
        or health["jobs"]
        or shipment_count
    ):
        raise RuntimeError(f"Saturation checkpoint did not match the accepted work: {state}")
    run.report["wakes"] = wakes
    run.report["checkpoint"] = {
        "at": time.time(),
        "health": health,
        "signals": script_signals,
        "durable": state,
        "wasel_shipments": shipment_count,
    }
    write_json(run.folder / "checkpoint.json", run.report["checkpoint"])
    return state


def exercise(run, *, restart):
    report = run.report
    orders = run.start_phase()["portal_orders"]
    merchants = [Merchant(index) for index in range(1, run.args.merchants + 1)]
    write_json(
        run.folder / "expected.json",
        {
            "orders": [merchant.expected_order() for merchant in merchants],
            "wakes": orders,
            "limits": {
                "turn_workers": run.args.turn_workers,
                "coordination_workers": run.args.coordination_workers,
            },
        },
    )
    report["inputs"].extend(
        run.event(merchant, "menu", kind="menu", menu="order") for merchant in merchants
    )
    run.sample()
    if (
        not portal_questions(run, orders)
        or len(report["replies"]) != len(merchants) + len(orders)
        or any(len(run.containing(merchant.sender, GREETING)) != 1 for merchant in merchants)
    ):
        raise RuntimeError(
            "Expected one setup greeting per merchant and one seed question per case"
        )

    report["setup_through_sequence"] = run.cursor
    with ThreadPoolExecutor(max_workers=len(merchants)) as senders:
        for detail_group in senders.map(lambda merchant: send_details(run, merchant), merchants):
            report["inputs"].extend(detail_group)

        def summaries_ready():
            run.sample()
            return all(run.containing(merchant.sender, SUMMARY) for merchant in merchants) or None

        wait_for("an order summary per merchant", run.args.timeout, summaries_ready)
        detail_start = min(
            item["sent_at"]
            for item in report["inputs"]
            if "-details-" in item["event"]["message_id"]
        )
        summaries = [timestamp(reply) for reply in report["replies"] if SUMMARY in reply["text"]]
        report["first_reply_seconds"] = round(min(summaries) - detail_start, 3)

        def approve(merchant):
            return run.event(merchant, "approve", kind="text", text=APPROVAL)

        approvals = list(senders.map(approve, merchants))
        report["inputs"].extend(approvals)

    state = checkpoint(run, approvals, orders)
    if restart:
        original_pid = run.process.pid
        report["abrupt_exit"] = {
            "pid": original_pid,
            "kill_requested_at": time.time(),
            "returncode": run.close(abrupt=True),
            "exit_observed_at": time.time(),
        }
        if not report["abrupt_exit"]["returncode"]:
            raise RuntimeError("The original service did not exit with an abrupt-stop status")
        after_kill = run.durable_queues()
        report["durable_after_kill"] = after_kill
        report["wasel_shipments_after_kill"] = run.sql(
            "simulator.sqlite3", "SELECT COUNT(*) FROM orders WHERE source='wasel'"
        )[0][0]
        if state != after_kill or report["wasel_shipments_after_kill"]:
            raise RuntimeError("Queues changed or a shipment was created before the restart")
        restart_started = time.monotonic()
        launch = run.start_phase(resume=True)
        if launch["pid"] == original_pid:
            raise RuntimeError("Failed to observe a new process ID after restart")
        report["fresh_process_tested"] = True
        # Replay only a subset, keeping both replayed and untouched approvals in the workload.
        for record in approvals[::2]:
            replay = run.post_event(record["event"])
            report["replays"].append(replay)
            if replay["route"] != "duplicate":
                raise RuntimeError(f"Accepted ID failed replay deduplication: {replay}")
    else:
        (run.folder / "release").touch()

    def drained():
        health = run.sample()
        if health["jobs"].get("blocked"):
            raise RuntimeError(f"Shipment jobs blocked: {health['jobs']}")
        if any(health[active] or health[pending] for active, _, pending, _ in POOLS):
            return None
        if health["jobs"] != {"done": len(merchants)}:
            return None
        if any(run.durable_queues().values()):
            return None
        return time.monotonic()

    drained_at = wait_for("both queues and all shipment jobs to drain", run.args.timeout, drained)
    if restart:
        report["restart_to_drain_seconds"] = round(drained_at - restart_started, 3)
    # Observe another scheduler cycle before checking for extra replies or queue entries.
    time.sleep(BURST_WAIT + 2 * WORKER_INTERVAL)
    run.sample()
    report["evidence"] = run.evidence() | {"final_queues": run.durable_queues()}
    if any(report["evidence"]["final_queues"].values()) or any(
        report["last_health"][active] or report["last_health"][pending]
        for active, _, pending, _ in POOLS
    ):
        raise RuntimeError("Work remains after the drain check")
    if report["last_health"]["jobs"] != {"done": len(merchants)}:
        raise RuntimeError(f"Unexpected final shipment jobs: {report['last_health']['jobs']}")
    combined = run.sql(
        "usage/turns.sqlite3",
        "SELECT COUNT(*) FROM turns WHERE person=? AND messages=2 AND outcome='task'",
        (f"whatsapp:{merchants[0].sender}",),
    )[0][0]
    report["evidence"]["combined_detail_bursts"] = combined
    if combined != 1:
        raise RuntimeError("Expected the first merchant's two details in one turn")


def missing_receipt_check(folder, report, clean):
    from shutil import copyfile

    from workload import RECEIPT

    copy = folder / "missing-receipt"
    copy.mkdir()
    for name in ("expected.json", "service.log"):
        copyfile(folder / name, copy / name)
    for name in ("wasel.sqlite3", "simulator.sqlite3"):
        uri = (folder / name).as_uri() + "?mode=ro"
        with (
            closing(sqlite3.connect(uri, uri=True)) as source,
            closing(sqlite3.connect(copy / name)) as destination,
        ):
            source.backup(destination)
    receipt = next(message for message in report["replies"] if RECEIPT in message["text"])
    with closing(sqlite3.connect(copy / "wasel.sqlite3")) as connection, connection:
        deleted = connection.execute(
            "DELETE FROM channel_sent WHERE sequence=?", (receipt["sequence"],)
        ).rowcount
    write_json(copy / "result.json", report)
    result = check(copy, report)
    result["removed_receipt_sequence"] = receipt["sequence"]
    result["removed_receipt_recipient"] = receipt["recipient"]
    result["caught"] = (
        deleted == 1
        and result.get("messages") == clean["messages"] - 1
        and result["errors"]
        == [f"{receipt['recipient']}: expected greeting, summary, acknowledgment and receipt"]
    )
    write_json(copy / "check.json", result)
    return result


def run_profile(args, scratch, sha, source, name):
    folder = scratch / name
    folder.mkdir()
    profile = argparse.Namespace(**vars(args))
    (
        profile.merchants,
        profile.wakes,
        profile.turn_workers,
        profile.coordination_workers,
    ) = PROFILES[name]
    if args.turn_workers is not None:
        profile.turn_workers = args.turn_workers
        profile.merchants = max(profile.merchants, profile.turn_workers + 1)
    if args.coordination_workers is not None:
        profile.coordination_workers = args.coordination_workers
        profile.wakes = max(profile.wakes, profile.coordination_workers + 1)
    report = {
        "app_sha": sha,
        "driver_pid": os.getpid(),
        "profile": name,
        "settings": {
            key: getattr(profile, key)
            for key in (
                "merchants",
                "wakes",
                "turn_workers",
                "coordination_workers",
                "delay",
                "timeout",
            )
        },
        "restart_verified": False if name != "control" else None,
        "fresh_process_tested": False,
        "inputs": [],
        "replays": [],
        "replies": [],
        "worker_samples": [],
        "errors": [],
    }
    run = SaturationRun(folder, source, profile, report)
    try:
        exercise(run, restart=name != "control")
    except (OSError, ValueError, RuntimeError, httpx.HTTPError, sqlite3.Error) as error:
        report["errors"].append(f"{type(error).__name__}: {error}")
        if report.get("launches"):
            try:
                report["queues_at_failure"] = run.durable_queues()
            except sqlite3.Error as read_error:
                report["errors"].append(f"Could not read queue state: {read_error}")
    finally:
        (folder / "release").touch()
        run.close()
    if (folder / "service.log").is_file():
        log = (folder / "service.log").read_text(encoding="utf-8", errors="replace")
        if LOCK_FAILURE.search(log):
            report["errors"].append("SQLite lock failure reported in service.log")
    if (folder / "expected.json").exists():
        checked = check(folder, report)
        write_json(folder / "check.json", checked)
        report["errors"].extend(checked["errors"])
        if name == "restart" and not report["errors"]:
            try:
                negative = missing_receipt_check(folder, report, checked)
                report["missing_receipt_detected"] = negative["caught"]
                if not negative["caught"]:
                    report["errors"].append(
                        "Checker did not detect the deliberately missing receipt"
                    )
            except (OSError, sqlite3.Error, StopIteration) as error:
                report["errors"].append(f"Could not exercise the missing-receipt check: {error}")
    report["peaks"] = {
        key: max(sample[key] for sample in report["worker_samples"])
        for active, _, pending, _ in POOLS
        for key in (active, pending)
        if report["worker_samples"] and all(key in sample for sample in report["worker_samples"])
    }
    if name != "control":
        report["restart_verified"] = report["fresh_process_tested"] and not report["errors"]
    write_json(folder / "result.json", report)
    return report


def write_summary(scratch, sha, results):
    lines = [
        "# M139 queue saturation and abrupt restart",
        "",
        f"App `{sha}`. Scripted models, isolated SQLite files, local HTTP.",
        "",
        (
            "| Profile | Peak intake workers / pending people | Peak coordination workers / "
            "pending wakes | First reply (s) | Restart to drain (s) | Result |"
        ),
        "| --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for report in results:
        peaks = report["peaks"]
        intake, coordination = (
            f"{peaks.get(active, '—')} / {peaks.get(pending, '—')}"
            for active, _, pending, _ in POOLS
        )
        name = report["profile"]
        status = "FAIL" if report["errors"] else "PASS"
        lines.append(
            f"| [{name}]({name}/result.json) | {intake} | {coordination} | "
            f"{report.get('first_reply_seconds', '—')} | "
            f"{report.get('restart_to_drain_seconds', '—')} | {status} |"
        )
    lines += [
        "",
        (
            "Pending counts include active work. The saturation checkpoint requires both counts "
            "to exceed their worker limits while both pools are full."
        ),
        "",
        "## Failed checks",
        "",
    ]
    for report in results:
        lines.extend(f"- {report['profile']} — {error}" for error in report["errors"])
        if report["profile"] != "control" and not report["fresh_process_tested"]:
            lines.append(f"- {report['profile']} — restart recovery unverified")
    if not any(report["errors"] for report in results):
        lines.append("None.")
    path = scratch / "report.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(path, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=WORKSPACE / "WASEL")
    parser.add_argument("--revision", default="009ea93")
    parser.add_argument("--profile", choices=["all", *PROFILES], default="all")
    parser.add_argument("--delay", type=float, default=0.6, help="Seconds per scripted call")
    parser.add_argument("--timeout", type=float, default=90, help="Seconds per workload phase")
    limits = parser.add_mutually_exclusive_group()
    limits.add_argument("--turn-workers", type=int)
    limits.add_argument("--coordination-workers", type=int)
    args = parser.parse_args()
    if any(not math.isfinite(value) or value <= 0 for value in (args.delay, args.timeout)):
        parser.error("Delay and timeout must be positive and finite")
    changed = args.turn_workers if args.turn_workers is not None else args.coordination_workers
    if changed is not None and (args.profile != "restart" or not 1 <= changed <= 50):
        parser.error("A worker override requires --profile restart and a limit in 1..50")

    root = WORKSPACE / "scratch" / "service-load"
    root.mkdir(parents=True, exist_ok=True)
    scratch = Path(tempfile.mkdtemp(prefix="saturation-", dir=root))
    sha, source = archive_revision(args.repo, args.revision, scratch)
    profiles = PROFILES if args.profile == "all" else (args.profile,)
    results = []
    for name in profiles:
        print(f"Running {name} in {scratch / name}", flush=True)
        results.append(run_profile(args, scratch, sha, source, name))
    write_summary(scratch, sha, results)
    return int(any(report["errors"] for report in results))


if __name__ == "__main__":
    raise SystemExit(main())

"""P9 connected acceptance run: the whole service, driven only over HTTP, with restarts.

    WASEL/.venv/bin/python experiments/service-acceptance/run.py --mode offline
    WASEL/.venv/bin/python experiments/service-acceptance/run.py --mode live --scenarios S1

Offline mode starts `offline_service.py` (the real service with scripted model answers).
Live mode starts the real command `python -m wasel_runtime --settings FILE serve --test-chat`
and makes PAID model calls (and, for S5, Google calls): run it only with the owner's
go-ahead. Each scenario gets fresh databases under the output folder; the service is
stopped and started again in the middle of each one. Everything the service sent is read
from `/channel/sent`; nothing is read from inside the process. Invented data only.
SV38: the report also shows each turn's burst wait, duration and order-model calls, read
from the run's usage folder (`turns.sqlite3`, `calls.sqlite3`).
"""

import argparse
import asyncio
import json
import os
import re
import secrets
import signal
import socket
import sqlite3
import statistics
import subprocess
import sys
import time
import uuid
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

import httpx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
APP = ROOT / "WASEL"
WINDOWS = sys.platform == "win32"
sys.path.insert(0, str(HERE))

import scenarios as S  # noqa: E402

ARABIC = re.compile(r"[؀-ۿ]")


class Failed(Exception):
    pass


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def write_settings(folder: Path, mode: str, port: int, *, geography: bool) -> Path:
    examples = APP / "examples"
    text = (examples / "simulator.toml").read_text(encoding="utf-8")
    paths = {
        "application_database": folder / "wasel.sqlite3",
        "simulator_database": folder / "simulator.sqlite3",
        "accounts_file": examples / "accounts.json",
        "scenarios_file": examples / "scenarios.json",
        "geography_file": examples / "geography.json",
    }
    for key, value in paths.items():
        text, count = re.subn(
            rf'^{key} = ".*"$', f'{key} = "{value.as_posix()}"', text, flags=re.MULTILINE
        )
        if count != 1:
            raise ValueError(f"simulator.toml has no single {key}")
    offline = mode == "offline"
    service = [
        "",
        "[service]",
        f"port = {port}",
        f'usage_directory = "{(folder / "usage").as_posix()}"',
        f"lookup_wait_seconds = {1 if offline else 10}",
        "worker_seconds = 0.5",
        'coordination_merchants = ["fixture-merchant"]',
        'coordination_actor = "fixture-coordination-sender"',
        f"coordination_seconds = {2 if offline else 5}",
    ]
    if os.environ.get("WASEL_ACCEPTANCE_NO_TRACING"):
        service.append("tracing = false")  # tracing 2g: measure its cost against a run with it on
    if not offline:
        service += [
            f'pickup_model_settings = "{(examples / "pickup-luna.toml").as_posix()}"',
            'coordination_model_settings = "'
            f'{(examples / "coordination-decision.toml").as_posix()}"',
        ]
    if geography:
        service.append(f'geography_settings = "{(examples / "routing-intake.toml").as_posix()}"')
    if offline:
        service.append("tracing_langfuse = false")  # 2026-11-29: offline runs stay local
        service += ["", "[service.bursts]", "wait_seconds = 0.5", "longest_seconds = 3"]
    path = folder / "settings.toml"
    path.write_text(text + "\n".join(service) + "\n", encoding="utf-8")
    return path


def set_daytime(path: Path) -> None:
    """SV48: move the fresh simulator's clock to the next 10:00 Beirut time, so a scripted
    "after 5 pm today" is still ahead whenever the run happens."""
    from zoneinfo import ZoneInfo

    beirut = ZoneInfo("Asia/Beirut")
    now = datetime.now(beirut)
    target = now.replace(hour=S.DAYTIME_HOUR, minute=0, second=0, microsecond=0)
    if target <= now:
        target += timedelta(days=1)
    with sqlite3.connect(path) as db:
        db.execute(
            "UPDATE meta SET value=? WHERE key='offset'",
            (str(int((target - now).total_seconds())),),
        )


class Run:
    """One scenario: its folder, its service process and what was said."""

    def __init__(self, folder: Path, mode: str, *, geography=False, daytime=False):
        from wasel_core.memory.database import SQLiteDatabase
        from wasel_runtime.simulator.state import SimulatorState

        self.folder, self.mode = folder, mode
        folder.mkdir(parents=True)
        self.port = free_port()
        self.settings = write_settings(folder, mode, self.port, geography=geography)
        SQLiteDatabase.initialize(folder / "wasel.sqlite3", dataset="synthetic")
        SimulatorState.initialize(folder / "simulator.sqlite3")
        if daytime:
            set_daytime(folder / "simulator.sqlite3")
        self.secret = secrets.token_urlsafe(24)
        self.base = f"http://127.0.0.1:{self.port}"
        self.http = httpx.Client(base_url=self.base, timeout=60)
        self.process = None
        self.starts = 0
        self.transcript: list[dict] = []
        self.checks: list[dict] = []
        self.after = 0
        self.token = None
        self.burst_wait = 0.5 if mode == "offline" else 4
        self.people, self.case_chat = None, {}  # M145: model-played people, paid run only
        self.patience = 30 if mode == "offline" else 180

    # The service process.

    def start(self):
        self.starts += 1
        if self.mode == "offline":
            command = [sys.executable, str(HERE / "offline_service.py")]
            command += ["--settings", str(self.settings), "--port", str(self.port)]
        else:
            command = [sys.executable, "-m", "wasel_runtime", "--settings", str(self.settings)]
            command += ["serve", "--test-chat", "--credentials-file", str(APP / ".env")]
        log = open(self.folder / f"service-{self.starts}.log", "w", encoding="utf-8")
        env = os.environ | {"WASEL_CHANNEL_SECRET": self.secret}
        # Windows has no SIGINT for another process: give the service its own group so
        # `stop` can send Ctrl-Break, which uvicorn also shuts down on.
        group = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if WINDOWS else {}
        self.process = subprocess.Popen(
            command, cwd=APP, env=env, stdout=log, stderr=log, **group
        )
        deadline = time.monotonic() + 60
        while time.monotonic() < deadline:
            if self.process.poll() is not None:
                raise Failed(f"service exited at start {self.starts}; see its log")
            try:
                if self.http.get("/health").status_code == 200:
                    break
            except httpx.TransportError:
                pass
            time.sleep(0.2)
        else:
            raise Failed("service did not start")
        page = self.http.get("/test-chat").text
        self.token = page.split("const TOKEN = ", 1)[1].split(";", 1)[0].strip('"')
        self.note(f"service started (start {self.starts})")

    def stop(self):
        if self.process is None:
            return
        self.process.send_signal(signal.CTRL_BREAK_EVENT if WINDOWS else signal.SIGINT)
        try:
            self.process.wait(30)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait()
        self.process = None

    def unhandled(self) -> int:
        """Held messages not yet handled (waiting for their burst, or in a running turn).
        A burst whose turn failed stays held with a try counted; it is not waited for."""
        path = self.folder / "wasel.sqlite3"
        with sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True) as db:
            return db.execute("SELECT COUNT(*) FROM topic_pending WHERE attempts=0").fetchone()[0]

    def restart(self):
        # SV41: a restart in the middle of a turn loses that turn and merges its messages
        # with later ones; the scenarios mean to restart between turns, so wait for them.
        self.wait("held messages handled before the restart", lambda: self.unhandled() == 0)
        self.observe()
        self.stop()
        self.note("service stopped (restart)")
        self.start()

    # Talking to it.

    def note(self, text):
        self.transcript.append({"kind": "note", "text": text, "at": time.time()})

    def event(self, sender, kind="text", **fields):
        body = {"sender": sender, "message_id": str(uuid.uuid4()), "kind": kind} | fields
        shown = fields.get("text") or f"[{kind}: {fields.get('menu') or fields.get('choice')}]"
        self.transcript.append({"kind": "in", "who": sender, "text": shown, "at": time.time()})
        response = self.http.post(
            "/channel/events", json=body, headers={"X-Wasel-Secret": self.secret}
        )
        if response.status_code != 200:
            raise Failed(f"event refused: {response.status_code} {response.text}")
        return response.json()["route"]

    def control(self, action, **values):
        response = self.http.post(
            "/test-chat/control",
            json={"action": action} | values,
            headers={"X-Wasel-Token": self.token},
        )
        if response.status_code != 200:
            raise Failed(f"control {action} refused: {response.text}")
        result = response.json()["result"]
        self.note(f"test control {action}: {result}")
        return result

    def state(self, sender=S.MERCHANT):
        return self.http.get("/test-chat/state", params={"sender": sender}).json()

    def observe(self):
        got = self.http.get(
            "/channel/sent", params={"after": self.after}, headers={"X-Wasel-Secret": self.secret}
        ).json()["messages"]
        for message in got:
            self.after = message["sequence"]
            self.transcript.append(
                {
                    "kind": "out",
                    "who": message["recipient"].removeprefix("whatsapp:"),
                    "text": message["text"],
                    "choices": message["choices"],
                    "reference": message["reference"],
                    "at": time.time(),
                }
            )
        return got

    def sent(self, who):
        return [e for e in self.transcript if e["kind"] == "out" and e["who"] == who]

    def wait(self, what, predicate, timeout=None):
        deadline = time.monotonic() + (timeout or self.patience)
        while time.monotonic() < deadline:
            self.observe()
            found = predicate()
            if found:
                return found
            time.sleep(0.3)
        raise Failed(f"timed out waiting for: {what}")

    def reply_after(self, who, count, what):
        return self.wait(what, lambda: self.sent(who)[count:] or None)

    def quiet(self, seconds):
        """Wait until nothing new has been sent for `seconds`."""
        last, since = self.after, time.monotonic()
        deadline = time.monotonic() + self.patience
        while time.monotonic() < deadline:
            self.observe()
            if self.after != last:
                last, since = self.after, time.monotonic()
            elif time.monotonic() - since >= seconds:
                return
            time.sleep(0.3)

    def check(self, name, ok, detail=""):
        self.checks.append({"check": name, "passed": bool(ok), "detail": detail})


# Scenarios. Each returns nothing; checks are recorded on the run.


def order_texts(run):
    return [e["text"] for e in run.sent(S.MERCHANT)]


SUMMARY_MARKS = ("Full order summary", "ملخص الطلب الكامل")


def summary_from(run, start, done_text):
    """The latest summary sent since `start`. The agent may send it as soon as the details
    are complete; only if it has not, the merchant says they are done and we wait."""

    def latest():
        texts = [t for t in order_texts(run)[start:] if any(m in t for m in SUMMARY_MARKS)]
        return texts[-1] if texts else None

    run.observe()
    if latest() is None:
        run.event(S.MERCHANT, text=done_text)
        run.wait("the summary", latest)
    return latest()


def s1(run):
    m = S.MERCHANT
    run.event(m, "menu", menu="order")
    run.reply_after(m, 0, "the order greeting")
    for text in S.S1_START:
        run.event(m, text=text)
    run.check("a burst is answered once", run.event(m, text=S.S1_FIRST) == "held")
    # The address arrives while the turn for the phone number is running.
    time.sleep(run.burst_wait + 0.4)
    run.event(m, text=S.S1_DURING)
    run.quiet(run.burst_wait + 4)
    corrected_from = len(run.sent(m))
    run.event(m, text=S.S1_CORRECTION)
    run.quiet(run.burst_wait + 4)
    run.restart()
    summary = summary_from(run, corrected_from, S.S1_DONE)
    run.check("summary has the corrected price", "25" in summary and "20 USD" not in summary)
    run.check("summary has the phone sent first", "12025550123" in summary)
    run.check("summary has the address sent mid-turn", "Synthetic Area Alpha" in summary)
    count = len(run.sent(m))
    for text in S.S1_APPROVAL:
        run.event(m, text=text)
    result = run.wait(
        "the company result",
        lambda: next((t for t in order_texts(run)[count:] if "order number" in t.lower()), None),
    )
    run.check("the company result reaches the merchant", bool(result))
    orders = run.state()["company_orders"]
    run.check("exactly one company order", len(orders) == 1, str(len(orders)))


def s2(run):
    m = S.MERCHANT
    run.event(m, "menu", menu="order")
    run.reply_after(m, 0, "the order greeting")
    count = len(run.sent(m))
    for text in S.S2_DETAILS:
        run.event(m, text=text)
    run.reply_after(m, count, "a reply to the details")
    run.quiet(run.burst_wait + 3)
    run.restart()
    summary = summary_from(run, count, S.S2_DONE)
    run.check("summary keeps the Arabic name", "ريم حداد" in summary)
    count = len(run.sent(m))
    run.event(m, text=S.S2_APPROVAL)
    result = run.wait(
        "the company result",
        lambda: next(
            (t for t in order_texts(run)[count:] if "SIM-" in t),
            None,
        ),
    )
    replies = order_texts(run)
    run.check("the company result reaches the merchant", bool(result))
    english = re.compile(r"^[A-Za-z][A-Za-z ()/·]+:", re.MULTILINE)  # an English label line
    # Offline, the scripted order model always answers in English; only code text is checked.
    checked = [t for t in replies[1:] if not (run.mode == "offline" and t.startswith("Noted."))]
    run.check(
        "replies after the first Arabic message are in Arabic, labels included",
        all(ARABIC.search(t) and not english.search(t) for t in checked),
        "; ".join(m.group(0) for t in checked for m in english.finditer(t))[:200],
    )


def s3(run):
    m = S.MERCHANT
    for _ in range(2):
        run.control("website_order", merchant="fixture-merchant")
    run.event(m, "menu", menu="pickup")
    first = run.reply_after(m, 0, "the pickup summary")
    run.check("pickup lists the waiting orders", "SIM-" in first[0]["text"])
    run.restart()
    run.event(m, text=S.S3_YES)
    run.wait("the branch notice", lambda: run.sent(S.BRANCH_MANAGER) or None)
    run.quiet(run.burst_wait + 3)
    run.check("one notice to the branch", len(run.sent(S.BRANCH_MANAGER)) == 1)
    run.check("the pickup topic is closed", run.state()["panel"]["current_topic"] is None)


def s4(run):
    from wasel_core.conversation.outbox import ANSWER_NOW

    m = S.MERCHANT
    run.control("website_order", merchant="fixture-merchant")
    number = run.state()["company_orders"][-1]["number"]
    run.event(m, "menu", menu="order")
    run.reply_after(m, 0, "the order greeting")
    run.event(m, text=S.S4_ORDER)
    run.quiet(run.burst_wait + 4)
    busy_from = len(run.sent(m))
    run.control("delay", number=number, reason="No Answer")
    answers = dict.fromkeys(S.S4_FACTS, 0)  # replies so far, per person (SV48)
    seen = {who: len(run.sent(who)) for who in answers}
    seen[m] = busy_from
    about = lambda entry: number in entry["text"]  # noqa: E731  (a message about the case)
    restarted, tapped, reported = False, False, False
    deadline = time.monotonic() + (60 if run.mode == "offline" else 900)
    rounds = 0
    while time.monotonic() < deadline and rounds < 16 and not reported:
        run.quiet(run.burst_wait + (2 if run.mode == "offline" else 8))
        acted = False
        for who in answers:
            new = run.sent(who)[seen[who] :]
            seen[who] = len(run.sent(who))
            if who == m and not tapped:
                notice = next(
                    (e for e in new if any(c["id"] == ANSWER_NOW for c in e["choices"])), None
                )
                if notice is None:
                    continue  # order-chat replies; the merchant is busy entering the order
                before = run.sent(m)[busy_from : run.sent(m).index(notice)]
                run.check(
                    "the busy merchant gets a notice, not the question",
                    not any(about(e) for e in before),
                    notice["text"][:120],
                )
                run.event(m, "tap", choice=ANSWER_NOW)
                tapped = acted = True
                continue
            # NC7: only a person's first message about the case names the order; this run has
            # one case, so later messages to the case's people belong to it (the merchant's
            # once they chose to answer it).
            asked = [e for e in new if about(e) or who != m or (tapped and case_message(e))]
            if not asked or answers[who] >= S.S4_MAX_REPLIES:
                continue  # nothing asked about the case, or this person has said enough
            answers[who] += 1
            text = person_reply(run, who, asked)
            if text is None:
                continue
            run.event(who, text=text)
            acted = True
            if who == S.BRANCH_MANAGER:
                reported = True
            if who == m and not restarted:
                run.quiet(run.burst_wait + 3)
                run.restart()
                restarted = True
        rounds += 1
        if run.mode == "live" and restarted and case_agreement(run):
            break  # the agent now watches the agreed step quietly
        if not acted:
            if run.mode == "offline" and restarted:
                break
            if run.mode == "live":
                run.control("run_now")
    run.quiet(run.burst_wait + 3)
    run.check("the merchant was asked after leaving the order", tapped)
    run.check("the service restarted mid-case", restarted)
    open_cases = run.state()["panel"]["open_coordination_cases"]
    run.check(
        "the case is still known after the restart",
        open_cases is not None and open_cases >= 1,
        str(open_cases),
    )
    if run.mode == "live":
        # By design a case ends either with a report to the Branch Manager, or with an
        # agreed next step the agent then watches quietly. The second is read from the
        # case record (read-only), since nothing is sent for it.
        reported = any(number in e["text"] for e in run.sent(S.BRANCH_MANAGER))
        agreed = case_agreement(run)
        run.check(
            "the case ends in a manager report or an agreed next step",
            reported or agreed,
            f"agreed: {agreed}" if agreed else "",
        )


def case_agreement(run):
    """The agreed next step the coordination agent recorded, if any (read-only)."""
    with sqlite3.connect(
        f"{(run.folder / 'wasel.sqlite3').resolve().as_uri()}?mode=ro", uri=True
    ) as db:
        rows = db.execute(
            "SELECT payload FROM coordination_trace WHERE payload LIKE '%delay_agreed%' "
            "OR payload LIKE '%rejection_agreed%' ORDER BY sequence DESC LIMIT 1"
        ).fetchall()
    if not rows:
        return None
    data = json.loads(rows[0][0])["data"]
    return (data.get("agreement") or {}).get("next_step") or "agreed"


def s5(run):
    m = S.MERCHANT
    run.event(m, "menu", menu="order")
    run.reply_after(m, 0, "the order greeting")
    count = len(run.sent(m))
    for text in S.S5_DETAILS:
        run.event(m, text=text)
    run.reply_after(m, count, "a reply to the details")
    run.quiet(run.burst_wait + 4)
    summary = summary_from(run, count, S.S1_DONE)
    run.check("the summary has the address", "Hamra Street" in summary)
    count = len(run.sent(m))
    run.event(m, text="send it")
    result = run.wait(
        "the company result",
        lambda: next((t for t in order_texts(run)[count:] if "SIM-" in t), None),
        timeout=600,
    )
    run.check("the company result reaches the merchant", bool(result))
    with sqlite3.connect(run.folder / "wasel.sqlite3") as con:
        row = con.execute("SELECT payload FROM order_reviews").fetchone()
    review = json.loads(row[0]) if row else {}
    geo = ((review.get("checks") or {}).get("geo_resolution")) or {}
    run.check(
        "the worker ran the real resolver",
        geo.get("status") in ("resolved", "unresolved", "failed"),
        f"status {geo.get('status')}, reasons {geo.get('reasons')}",
    )


TECHNICAL = re.compile(
    r"Invalid model action|Expected (one|exactly)|limit reached|Traceback|interrupted\. Review"
    r"|offline model:|^'[a-z_]+'$",
    re.MULTILINE,
)


def no_technical_text(run):
    leaked = [
        e["text"][:80] for e in run.transcript if e["kind"] == "out" and TECHNICAL.search(e["text"])
    ]
    run.check("no technical text reached anyone", not leaked, "; ".join(leaked))


def no_repeated_message(run):
    """K5: the same text twice in a row to the same person is a duplicate send."""
    last, repeats = {}, []
    for entry in run.transcript:
        if entry["kind"] == "in":
            last.pop(entry["who"], None)  # the person wrote in between: a new answer
            continue
        if entry["kind"] != "out":
            continue
        if last.get(entry["who"]) == entry["text"]:
            repeats.append(f"{entry['who']}: {entry['text'][:60]}")
        last[entry["who"]] = entry["text"]
    run.check("no message was sent twice in a row", not repeats, "; ".join(repeats))


def s6(run):
    """The merchant never mentions the parcel type; the runner answers it only if asked."""
    m = S.MERCHANT
    run.event(m, "menu", menu="order")
    run.reply_after(m, 0, "the order greeting")
    start = len(run.sent(m))
    for text in S.S6_DETAILS:
        run.event(m, text=text)
    asked = None
    for nudge in (None, S.S1_DONE, S.S1_DONE):
        if nudge:
            run.event(m, text=nudge)
        count = len(run.sent(m))
        run.reply_after(m, count, "a reply")
        run.quiet(run.burst_wait + 4)
        asked = next(
            (
                t
                for t in order_texts(run)[start:]
                if re.search(r"bulky|heavy", t, re.I)
                and not any(mark in t for mark in SUMMARY_MARKS)
            ),
            None,
        )
        if asked:
            break
    run.check(
        "the agent asked whether the parcel is bulky or heavy", bool(asked), (asked or "")[:160]
    )
    if not asked:
        return
    run.event(m, text=S.S6_ANSWER)
    summary = summary_from(run, len(run.sent(m)), S.S1_DONE)
    run.check("the summary shows a normal parcel", "Parcel service: Normal" in summary)


def sim_now(run):
    """The simulator's clock (it follows real time plus its offset)."""
    from datetime import UTC

    with sqlite3.connect(
        f"{(run.folder / 'simulator.sqlite3').resolve().as_uri()}?mode=ro", uri=True
    ) as db:
        offset = int(db.execute("SELECT value FROM meta WHERE key='offset'").fetchone()[0])
    return datetime.now(UTC) + timedelta(seconds=offset)


def person_reply(run, who, asked):
    """What `who` says to the case messages in `asked`; None when they need no answer.

    M145: offline, the keyword answers; live, a model plays the person from their sheet only.
    """
    if run.mode == "offline":
        return S.s4_reply(who, asked[-1]["text"])
    sys.path.insert(0, str(ROOT / "experiments/coordination-play"))
    import people as played
    from wasel_core.coordination.timing import local_now
    from wasel_runtime.geography.settings import load_credentials_file

    if run.people is None:
        load_credentials_file(APP / ".env")
        run.people = played.ModelPeople(APP / "examples/coordination-decision.toml")
    chat = run.case_chat.setdefault(who, [])
    chat += [{"wasel_said": entry["text"]} for entry in asked]
    text = asyncio.run(
        run.people.answer(S.S4_ROLES[who], S.S4_SHEETS[who], chat, local_now(sim_now(run)))
    )
    if text:
        chat.append({"you_said": text})
    run.note(f"model-played {who}: {text!r}")
    return text


def case_message(entry) -> bool:
    """A coordination message (simulator banner), not an order-chat reply or a topic notice."""
    return entry["text"].startswith("SIMULATED - no real delivery")


def answer_case(run, number, answers, seen, *, rounds, until):
    """Each scripted person answers what messages about the case ask, until `until()`."""
    # NC7: later messages leave the order out; in these one-case runs they belong to it.
    about = case_message
    for _ in range(rounds):
        run.quiet(run.burst_wait + 8)
        if until():
            return True
        acted = False
        for who in answers:
            new = run.sent(who)[seen[who] :]
            seen[who] = len(run.sent(who))
            asked = [e for e in new if about(e)]
            if not asked or answers[who] >= S.S4_MAX_REPLIES:
                continue
            answers[who] += 1
            text = person_reply(run, who, asked)
            if text is None:
                continue
            run.event(who, text=text)
            acted = True
        if not acted:
            run.control("run_now")
    return until()


def trace_kinds(run, after=0):
    with sqlite3.connect(
        f"{(run.folder / 'wasel.sqlite3').resolve().as_uri()}?mode=ro", uri=True
    ) as db:
        rows = db.execute(
            "SELECT sequence, payload FROM coordination_trace WHERE sequence > ? ORDER BY sequence",
            (after,),
        ).fetchall()
    return [
        (seq, json.loads(payload)["kind"], json.loads(payload).get("data")) for seq, payload in rows
    ]


def s7(run):
    """A delay case reaches an agreed next step; then the agreed time passes with nothing
    new from the company. What does the agent do?"""
    run.control("website_order", merchant="fixture-merchant")
    number = run.state()["company_orders"][-1]["number"]
    run.control("delay", number=number, reason="No Answer")
    answers = dict.fromkeys(S.S4_FACTS, 0)
    seen = {who: len(run.sent(who)) for who in answers}
    agreed = answer_case(run, number, answers, seen, rounds=12, until=lambda: case_agreement(run))
    run.check("the case reaches an agreed next step", bool(agreed), str(case_agreement(run)))
    if not agreed:
        return
    mark = max((seq for seq, _, _ in trace_kinds(run)), default=0)
    sent_before = run.after
    run.control("advance", hours=25)  # well past "after 5 pm today"; no company step added
    answers = dict.fromkeys(S.S4_FACTS, 0)  # a fresh allowance after the time passes
    answer_case(
        run,
        number,
        answers,
        seen,
        rounds=8,
        until=lambda: any(number in e["text"] for e in run.sent(S.BRANCH_MANAGER)),
    )
    later = trace_kinds(run, mark)
    run.note("coordination record after the time passed: " + ", ".join(k for _, k, _ in later))
    # A deadline that only books the next check is not acting: count messages or a wake.
    acted = run.after > sent_before or any(k.startswith("wake") for _, k, _ in later)
    run.check(
        "the agent acted after the agreed time passed",
        acted,
        ", ".join(k for _, k, _ in later),
    )


SCENARIOS = {"S1": s1, "S2": s2, "S3": s3, "S4": s4, "S5": s5, "S6": s6, "S7": s7}
LIVE_ONLY = {"S5", "S6", "S7"}


def ledger(path: Path):
    if not path.is_file():
        return None
    with sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True) as db:
        return Decimal(db.execute("SELECT reserved FROM budget WHERE id=1").fetchone()[0])


def ledgers():
    data = APP / "data"
    return {
        name: ledger(data / f"{name}-usage.sqlite3")
        for name in ("pickup", "coordination", "geographic")
    }


def reported(folder: Path):
    path = folder / "usage" / "calls.sqlite3"
    if not path.is_file():
        return 0, Decimal(0)
    with sqlite3.connect(path) as db:
        rows = [r[0] for r in db.execute("SELECT reported FROM attempts")]
    return len(rows), sum((Decimal(r) for r in rows if r), Decimal(0))


def _read(path: Path, query: str):
    if not path.is_file():
        return []
    with sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True) as db:
        db.row_factory = sqlite3.Row
        try:
            return [dict(row) for row in db.execute(query)]
        except sqlite3.OperationalError:  # an older file without the timing columns
            return []


def timings(folder: Path) -> dict:
    """SV38: each handled message or burst with its wait, its duration and the order-model
    calls made inside it (matched by real time). Pickup, coordination and geography calls
    keep their own timings in their diagnostics and are not split out here."""
    usage = folder / "usage"
    turns = _read(usage / "turns.sqlite3", "SELECT * FROM turns ORDER BY id")
    calls = _read(
        usage / "calls.sqlite3",
        "SELECT phase, started_at, seconds, check_seconds, prompt_tokens, cached_tokens, "
        "refused FROM attempts ORDER BY id",
    )
    for call in calls:
        call["at"] = datetime.fromisoformat(call["started_at"]) if call["started_at"] else None
    matched = set()
    for turn in turns:
        start = datetime.fromisoformat(turn["real_started_at"])
        end = start + timedelta(seconds=turn["handled_seconds"] + 0.05)
        inside = [
            n for n, c in enumerate(calls) if c["at"] and start <= c["at"] <= end and n not in matched
        ]
        matched.update(inside)
        turn["calls"] = [calls[n] for n in inside]
        model = sum((calls[n]["seconds"] or 0) + (calls[n]["check_seconds"] or 0) for n in inside)
        turn["model_seconds"] = model
        turn["other_seconds"] = max(turn["handled_seconds"] - model, 0)
    outside = [c for n, c in enumerate(calls) if n not in matched]
    return {"turns": turns, "calls_outside_turns": outside}


def _phases(calls) -> str:
    parts = []
    for call in calls:
        part = f"{call['phase'] or 'call'} {call['seconds'] or 0:.1f}"
        if call["check_seconds"]:
            part += f" (+{call['check_seconds']:.1f} checks)"
        if call.get("refused"):
            part += " REFUSED"
        if call["cached_tokens"] is not None and call["prompt_tokens"]:
            part += f" [{call['cached_tokens']}/{call['prompt_tokens']} cached]"
        parts.append(part)
    return ", ".join(parts) or "-"


def timing_lines(result: dict) -> list[str]:
    turns = result.get("timings", {}).get("turns", [])
    if not turns:
        return []
    lines = [
        (
            "Timings (seconds; wait = burst wait after the last message, turn = handling, "
            "replies included):"
        ),
        "",
        "| # | who | messages | outcome | wait | turn | total | model calls |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for n, turn in enumerate(turns, 1):
        total = turn["waited_seconds"] + turn["handled_seconds"]
        lines.append(
            f"| {n} | {turn['person'].split(':', 1)[-1]} | {turn['messages']} | "
            f"{turn['outcome']} | {turn['waited_seconds']:.1f} | {turn['handled_seconds']:.1f} | "
            f"{total:.1f} | {_phases(turn['calls'])} |"
        )
    lines.append("")
    waited = sum(t["waited_seconds"] for t in turns)
    model = sum(t["model_seconds"] for t in turns)
    other = sum(t["other_seconds"] for t in turns)
    totals = sorted(t["waited_seconds"] + t["handled_seconds"] for t in turns)
    lines.append(
        f"Where the time goes ({len(turns)} turns): burst wait {waited:.1f}, order-model calls "
        f"{model:.1f}, everything else {other:.1f} (includes pickup and coordination model "
        f"calls). Per turn: median {statistics.median(totals):.1f}, longest {totals[-1]:.1f}."
    )
    refused = [c["refused"] for t in turns for c in t["calls"] if c.get("refused")]
    if refused:
        lines.append("Readings refused by our checks (the model was asked again):")
        lines += [f"- `{reason[:400]}`" for reason in refused]
    outside = result["timings"]["calls_outside_turns"]
    if outside:
        lines.append(f"Order-model calls outside any turn: {_phases(outside)}.")
    return [*lines, ""]


def cache_use(folder: Path) -> dict:
    """SV62: per kind of model work, calls, seconds, prompt tokens, how many the provider reused
    from its cache, output tokens and the real reported cost. Order chat comes from the usage
    folder, coordination from the case trace (every call records its model usage)."""
    order = _read(
        folder / "usage" / "calls.sqlite3",
        "SELECT seconds, prompt_tokens, cached_tokens, completion_tokens, reported FROM attempts",
    )
    rows = {"order chat": order, "coordination": []}
    for entry in _read(folder / "wasel.sqlite3", "SELECT payload FROM coordination_trace"):
        payload = json.loads(entry["payload"])
        if payload.get("kind") != "call":
            continue
        for call in payload["data"].get("model") or ():
            rows["coordination"].append(
                {
                    "seconds": call.get("elapsed_seconds"),
                    "prompt_tokens": call.get("prompt_tokens"),
                    "cached_tokens": call.get("cached_tokens"),
                    "written_tokens": call.get("cache_write_tokens"),
                    "completion_tokens": call.get("completion_tokens"),
                    "reported": call.get("reported_cost_usd"),
                }
            )
    summary = {}
    for kind, calls in rows.items():
        if not calls:
            continue
        summary[kind] = {
            "calls": len(calls),
            "seconds": round(sum(c["seconds"] or 0 for c in calls), 1),
            "prompt_tokens": sum(c["prompt_tokens"] or 0 for c in calls),
            "cached_tokens": sum(c["cached_tokens"] or 0 for c in calls),
            # SV63: tokens newly saved for reuse; not recorded for order chat (shown as -).
            "written_tokens": sum(c["written_tokens"] or 0 for c in calls)
            if any(c.get("written_tokens") is not None for c in calls)
            else None,
            "output_tokens": sum(c["completion_tokens"] or 0 for c in calls),
            "reported_usd": str(
                sum((Decimal(c["reported"]) for c in calls if c["reported"]), Decimal(0))
            ),
        }
    return summary


def cache_lines(result: dict) -> list[str]:
    summary = result.get("cache_use") or {}
    if not summary:
        return []
    lines = [
        "Model use and prompt cache (cached = prompt tokens the provider reused, a tenth of the "
        "input price; written = tokens newly saved for reuse, 1.25 times the input price; cost = "
        "what the provider reported):",
        "",
        "| work | calls | seconds | prompt tokens | cached | written | output tokens | cost USD |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for kind, row in summary.items():
        share = 100 * row["cached_tokens"] / row["prompt_tokens"] if row["prompt_tokens"] else 0
        lines.append(
            f"| {kind} | {row['calls']} | {row['seconds']} | {row['prompt_tokens']} | "
            f"{row['cached_tokens']} ({share:.0f}%) | "
            f"{'-' if row['written_tokens'] is None else row['written_tokens']} | "
            f"{row['output_tokens']} | "
            f"{row['reported_usd']} |"
        )
    return [*lines, ""]


def write_report(output: Path, mode: str, results: list[dict], spend: dict):
    lines = [f"# P9 connected run ({mode})", ""]
    total = sum(len(r["checks"]) for r in results)
    passed = sum(c["passed"] for r in results for c in r["checks"])
    lines += [f"Checks passed: {passed} of {total}.", ""]
    if spend:
        lines += ["Spending: " + json.dumps(spend, default=str), ""]
    for result in results:
        lines += [f"## {result['scenario']}: {result['status']}", ""]
        if result.get("error"):
            lines += [f"Stopped: {result['error']}", ""]
        for entry in result["transcript"]:
            if entry["kind"] == "note":
                lines.append(f"- *{entry['text']}*")
            else:
                arrow = "→ WASEL" if entry["kind"] == "in" else "WASEL →"
                who = entry["who"]
                head = f"{who} {arrow}" if entry["kind"] == "in" else f"{arrow} {who}"
                lines.append(f"- **{head}:**")
                lines += ["  > " + line for line in entry["text"].split("\n")]
                if entry.get("choices"):
                    lines.append("  > [" + " | ".join(c["title"] for c in entry["choices"]) + "]")
        lines += ["", *timing_lines(result), *cache_lines(result), "Checks:"]
        lines += [
            f"- {'PASS' if c['passed'] else 'FAIL'} {c['check']}"
            + (f" ({c['detail']})" if c["detail"] else "")
            for c in result["checks"]
        ]
        lines.append("")
    (output / "report.md").write_text("\n".join(lines), encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--mode", choices=("offline", "live"), required=True)
    parser.add_argument("--scenarios", default=None, help="comma list, e.g. S1,S3")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args(argv)
    names = (
        args.scenarios
        or ",".join(n for n in SCENARIOS if args.mode == "live" or n not in LIVE_ONLY)
    ).split(",")
    for name in names:
        if name not in SCENARIOS:
            parser.error(f"unknown scenario {name}")
        if name in LIVE_ONLY and args.mode == "offline":
            parser.error(f"{name} needs the live mode")
    output = (
        args.output.resolve()
        if args.output
        else ROOT / "scratch/service-acceptance" / time.strftime(f"%Y%m%dT%H%M%S-{args.mode}")
    )
    output.mkdir(parents=True, exist_ok=False)
    before = ledgers() if args.mode == "live" else {}
    results = []
    for name in names:
        run = Run(output / name, args.mode, geography=name == "S5", daytime=name in ("S4", "S7"))
        result = {"scenario": name, "status": "passed"}
        try:
            run.start()
            SCENARIOS[name](run)
            run.observe()
            no_technical_text(run)
            no_repeated_message(run)
        except Exception as error:  # report every failure, keep going
            result |= {"status": "stopped", "error": f"{type(error).__name__}: {error}"}
        finally:
            run.stop()
        if result["status"] == "passed" and not all(c["passed"] for c in run.checks):
            result["status"] = "failed"
        result |= {"checks": run.checks, "transcript": run.transcript, "starts": run.starts}
        if run.people is not None:
            result["people_replies"] = run.people.replies
            result["people_usd"] = str(run.people.cost)
        result["timings"] = timings(run.folder)
        result["cache_use"] = cache_use(run.folder) if args.mode == "live" else {}
        if args.mode == "live":
            result["order_chat_calls"], result["order_chat_usd"] = reported(run.folder)
        results.append(result)
        print(f"{name}: {result['status']}", flush=True)
    spend = {}
    if args.mode == "live":
        after = ledgers()
        spend = {
            "order_chat_reported_usd": str(sum((r["order_chat_usd"] for r in results), Decimal(0))),
            "order_chat_calls": sum(r["order_chat_calls"] for r in results),
            "reserved_upper_bound_usd": {
                k: str(after[k] - before[k])
                if after[k] is not None and before[k] is not None
                else None
                for k in after
            },
        }
    (output / "result.json").write_text(
        json.dumps({"mode": args.mode, "results": results, "spend": spend}, indent=2, default=str),
        encoding="utf-8",
    )
    write_report(output, args.mode, results, spend)
    print(f"Report: {output / 'report.md'}", flush=True)
    return 0 if all(r["status"] == "passed" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())

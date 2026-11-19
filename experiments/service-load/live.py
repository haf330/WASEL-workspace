"""Live coordination load test (SV64): Talabetak-like case arrivals with real model calls.

    WASEL/.venv/bin/python experiments/service-load/live.py --profile dry    # scripted models
    WASEL/.venv/bin/python experiments/service-load/live.py --profile live   # PAID, owner go-ahead

Plan and numbers: `latest/live_load_test_plan_2026-11-18.md`. One real service (`serve
--test-chat`, or the scripted `offline_service.py` for the dry profile) on the simulator, with
invented merchants and drivers: each case gets its own merchant and driver; all share the one
invented branch staff and Branch Manager. Cases alternate between a No Answer delay and a
rejected driver cancellation, opened on a schedule in three phases (average, peak with order
chats, and a morning burst). Scripted people answer what each message asks after a random
wait, quoting the message they answer (reply-to). Company events are only recorded; the
service's own loop picks them up (`run_now: false`). Everything is read over HTTP or from the
run's own SQLite files afterwards. Output: ignored `scratch/service-load/live-*/`.
"""

import argparse
import heapq
import json
import random
import re
import sqlite3
import sys
import time
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/service-acceptance"))

import run as acc  # noqa: E402

MANAGER = "synthetic:fixture-branch-manager"
STAFF = "synthetic:branch-staff"

# (phase, seconds, cases); the live numbers follow the plan (9-hour day: 22 cases an hour).
PROFILES = {
    "live": {
        "phases": [("average", 20 * 60, 7), ("peak", 20 * 60, 15), ("burst", 60, 8)],
        "order_chats": 5,
        "answer_seconds": (30, 120),
        "drain_seconds": 25 * 60,
    },
    "dry": {
        "phases": [("average", 40, 3), ("peak", 40, 4), ("burst", 5, 3)],
        "order_chats": 2,
        "answer_seconds": (1, 3),
        "drain_seconds": 120,
    },
}
MAX_REPLIES = 6  # per person per case, so a run always ends

# M145: the call times come from the test clock's start hour (the run starts at
# acc.S.DAYTIME_HOUR:00 Beirut), an hour and half an hour before it, so they are never ahead.
CALLS = (
    f"{acc.S.DAYTIME_HOUR - 1} am",
    f"{acc.S.DAYTIME_HOUR - 1}:30 am",
)
DELAY_FACTS = {
    "driver": (
        (
            ("what happened", "describe", "tell me what", "delivery attempt"),
            "I called the customer twice and nobody answered, so I kept the parcel.",
        ),
        (
            ("what time", "when did", "time did"),
            f"I called at about {CALLS[0]} and again at {CALLS[1]} this morning.",
        ),
        (("ring", "busy", "switched off", "out of service"), "It rang with no answer both times."),
        (("details", "correct", "wrong"), "The details you sent are correct."),
        (
            ("reach", "try again", "another attempt", "after 5", "go back", "still go"),
            "I can try again after 5 pm today.",
        ),
    ),
    "merchant": (
        (
            (
                "customer told",
                "customer tell",
                "customer say",
                "customer said",
                "what has the customer",
            ),
            "The customer told me she will be home after 5 pm today.",
        ),
        (("details", "correct", "wrong"), "The details you sent are correct."),
        (
            ("fine with", "ok with", "limit", "when can", "receive", "available"),
            "Delivering after 5 pm today is fine with her; she gave no other limits.",
        ),
    ),
}
CANCEL_FACTS = {
    "driver": (
        (
            ("what happened", "describe", "tell me what", "why", "cancel"),
            "I called the customer twice this morning and nobody answered, so I asked to cancel.",
        ),
        (
            ("what time", "when did", "time did"),
            f"About {CALLS[0]} and again at {CALLS[1]} this morning.",
        ),
        (
            ("ring", "busy", "switched off", "out of service", "number"),
            "I called the number on the order; it rang with no answer.",
        ),
        (("details", "correct", "wrong"), "The details you sent are correct."),
        (
            ("reach", "try again", "another attempt", "after 5", "go back", "still go", "deliver"),
            "I can try again after 5 pm today.",
        ),
    ),
    "merchant": (
        (
            (
                "customer told",
                "customer tell",
                "customer say",
                "customer said",
                "still want",
                "why",
            ),
            "The customer still wants the parcel and will be home after 5 pm today.",
        ),
        (("details", "correct", "wrong"), "The details you sent are correct."),
        (
            ("fine with", "ok with", "limit", "when can", "receive", "available"),
            "After 5 pm today is fine with her.",
        ),
    ),
}
SHARED = {
    "staff": (
        (
            ("shelf", "branch", "parcel", "where"),
            "The parcel is still with the driver, not on our shelf.",
        ),
    ),
    "manager": (((), "OK, have the driver try again after 5 pm today."),),
}
UNKNOWN = "I don't know."
ORDER_DETAILS = "New order for Sami Haddad\nhis number is +12025550144\nSynthetic Area Alpha, building C\nprice 30 USD"


def answer(facts, text, said=None):
    """M145: the one fact that best matches the message (most matching words, first on a tie),
    said once per person and case; a fact already said is only referred back to."""
    lowered = text.lower()

    def has(word):  # whole words only: "during" is not "ring"
        return re.search(rf"\b{re.escape(word)}\b", lowered) is not None

    scored = [
        (sum(has(w) for w in words) if words else 1, n, reply)
        for n, (words, reply) in enumerate(facts)
        if not words or any(has(w) for w in words)
    ]
    if not scored:
        return UNKNOWN
    ranked = [reply for _, _, reply in sorted(scored, key=lambda s: (-s[0], s[1]))]
    said = said if said is not None else set()
    fresh = next((reply for reply in ranked if reply not in said), None)
    if fresh is None:
        first = ranked[0]
        keep = first.startswith(("I ", "I'"))
        return "As I said, " + (first if keep else first[0].lower() + first[1:])
    said.add(fresh)
    return fresh


def write_accounts(folder: Path, cases: int, chats: int) -> Path:
    base = json.loads((acc.APP / "examples/accounts.json").read_text(encoding="utf-8"))
    pickup = base["merchants"][0]["pickup"]
    ids = [f"load-merchant-{n}" for n in range(cases)] + [f"load-chat-{n}" for n in range(chats)]
    for merchant in ids:
        base["merchants"].append(
            {
                "merchant_id": merchant,
                "display_name": f"Load shop {merchant}",
                "defaults": {},
                "pickup": pickup,
                "coordination_contact": {
                    "channel": "whatsapp",
                    "recipient_reference": f"{merchant}-sender",
                },
            }
        )
        base["accounts"].append(
            {
                "actor_reference": f"{merchant}-sender",
                "actor_id": f"{merchant}-actor",
                "entry_mode": "merchant",
                "merchant_ids": [merchant],
            }
        )
    for account in base["accounts"]:
        if account["actor_reference"] == "fixture-coordination-sender":
            account["merchant_ids"] += ids
    path = folder / "accounts.json"
    path.write_text(json.dumps(base), encoding="utf-8")
    return path


class LoadRun(acc.Run):
    def __init__(self, folder, mode, cases, chats):
        super().__init__(folder, mode, daytime=True)
        accounts = write_accounts(folder, cases, chats)
        text = self.settings.read_text(encoding="utf-8")
        text = text.replace((acc.APP / "examples/accounts.json").as_posix(), accounts.as_posix(), 1)
        merchants = ["fixture-merchant"] + [f"load-merchant-{n}" for n in range(cases)]
        text = text.replace(
            'coordination_merchants = ["fixture-merchant"]',
            "coordination_merchants = " + json.dumps(merchants),
            1,
        )
        self.settings.write_text(text, encoding="utf-8")


def plan(profile):
    """Trigger times (seconds from start), one per case, in phase order."""
    times, start, n = [], 0.0, 0
    for phase, seconds, count in profile["phases"]:
        step = seconds / count
        for k in range(count):
            kind = "delay" if n % 2 == 0 else "cancel"
            times.append({"case": n, "phase": phase, "at": start + k * step, "kind": kind})
            n += 1
        start += seconds
    return times, start


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--profile", choices=tuple(PROFILES), required=True)
    parser.add_argument("--seed", type=int, default=64)
    args = parser.parse_args(argv)
    profile = PROFILES[args.profile]
    mode = "live" if args.profile == "live" else "offline"
    rng = random.Random(args.seed)
    triggers, phases_end = plan(profile)
    chats = profile["order_chats"]
    output = ROOT / "scratch/service-load" / time.strftime(f"live-%Y%m%dT%H%M%S-{args.profile}")
    output.mkdir(parents=True)
    run = LoadRun(output / "run", mode, len(triggers), chats)
    run.patience = 30
    cases = {}  # case number -> facts
    answers = []  # heap: (due, seq, who, text, reference, case)
    replies = {}  # (who, case) -> count
    told = {}  # (who, case) -> facts already said (M145)
    answered = []  # (who, case, at)
    health = []
    seq = 0
    chat_state = {f"load-chat-{n}-sender": "idle" for n in range(chats)}
    chat_times = []  # (merchant, step, seconds)
    chat_start = (profile["phases"][0][1], profile["phases"][0][1] + profile["phases"][1][1])
    chat_at = {
        who: chat_start[0] + (n + 0.5) * (chat_start[1] - chat_start[0]) / max(chats, 1)
        for n, who in enumerate(chat_state)
    }
    chat_sent_at, chat_seen = {}, {}
    start = None
    try:
        run.start()
        start = time.monotonic()
        last_health, quiet_since, pending_triggers = 0.0, None, list(triggers)
        deadline = phases_end + profile["drain_seconds"]
        while True:
            now = time.monotonic() - start
            while pending_triggers and pending_triggers[0]["at"] <= now:
                t = pending_triggers.pop(0)
                merchant = f"load-merchant-{t['case']}"
                run.control("website_order", merchant=merchant)
                number = run.state()["company_orders"][-1]["number"]
                driver = f"load-driver-{t['case']}"
                if t["kind"] == "delay":
                    run.control(
                        "delay", number=number, reason="No Answer", driver=driver, run_now=False
                    )
                else:
                    run.control(
                        "cancel_rejected",
                        number=number,
                        reply="The customer still wants the parcel; please try again today.",
                        driver=driver,
                        run_now=False,
                    )
                cases[t["case"]] = t | {
                    "number": number,
                    "driver": f"synthetic:{driver}",
                    "merchant": f"{merchant}-sender",
                    "abs_opened": time.time(),
                }
            while answers and answers[0][0] <= now:
                _, _, who, text, reference, case = heapq.heappop(answers)
                run.event(who, text=text, reply_to=reference)
                answered.append({"who": who, "case": case, "abs": time.time()})
            for who, state in chat_state.items():
                mine = run.sent(who)
                if state == "idle" and now >= chat_at[who]:
                    chat_sent_at[who], chat_seen[who] = time.monotonic(), len(mine)
                    run.event(who, "menu", menu="order")
                    chat_state[who] = "greeting"
                elif state == "greeting" and len(mine) > chat_seen[who]:
                    chat_times.append((who, "greeting", time.monotonic() - chat_sent_at[who]))
                    chat_sent_at[who], chat_seen[who] = time.monotonic(), len(mine)
                    run.event(who, text=ORDER_DETAILS)
                    chat_state[who] = "details"
                elif state == "details" and len(mine) > chat_seen[who]:
                    chat_times.append((who, "details reply", time.monotonic() - chat_sent_at[who]))
                    if any("Confirm these details" in e["text"] for e in mine[chat_seen[who] :]):
                        chat_sent_at[who], chat_seen[who] = time.monotonic(), len(mine)
                        run.event(who, text="yes, send it")
                        chat_state[who] = "approval"
                    elif chat_seen.get(who + ":nudged"):
                        chat_state[who] = "done"  # no summary after one nudge; counted as such
                        chat_times.append((who, "no summary", 0.0))
                    else:
                        chat_sent_at[who], chat_seen[who] = time.monotonic(), len(mine)
                        chat_seen[who + ":nudged"] = True
                        run.event(who, text="That is all.")
                elif state == "approval" and len(mine) > chat_seen[who]:
                    chat_times.append((who, "approval reply", time.monotonic() - chat_sent_at[who]))
                    chat_state[who] = "done"
            new = run.observe()
            for message in new:
                who = message["recipient"].removeprefix("whatsapp:")
                text = message["text"]
                # NC7: only a first message names the order; drivers and merchants have one
                # case each here, so their recipient identifies it.
                case = next((n for n, c in cases.items() if c["number"] in text), None)
                if case is None:
                    case = next(
                        (n for n, c in cases.items() if who in (c["driver"], c["merchant"])), None
                    )
                if case is None:
                    continue
                c = cases[case]
                role = (
                    "driver"
                    if who == c["driver"]
                    else "merchant"
                    if who == c["merchant"]
                    else "manager"
                    if who == MANAGER
                    else "staff"
                    if who == STAFF
                    else None
                )
                if role is None or replies.get((who, case), 0) >= MAX_REPLIES:
                    continue
                facts = (
                    SHARED.get(role)
                    or (DELAY_FACTS if c["kind"] == "delay" else CANCEL_FACTS)[role]
                )
                replies[(who, case)] = replies.get((who, case), 0) + 1
                seq += 1
                due = now + rng.uniform(*profile["answer_seconds"])
                heapq.heappush(
                    answers,
                    (
                        due,
                        seq,
                        who,
                        answer(facts, text, told.setdefault((who, case), set())),
                        message["reference"],
                        case,
                    ),
                )
            if now - last_health >= 5:
                last_health = now
                h = run.http.get("/health").json()
                health.append(
                    {"at": round(now, 1)}
                    | {
                        k: h.get(k)
                        for k in (
                            "active_coordination_workers",
                            "pending_coordination_wakes",
                            "active_turn_workers",
                            "pending_burst_people",
                            "lock_wait_failures",
                            "coordination_error",
                            "worker_error",
                        )
                    }
                )
            busy = (
                pending_triggers or answers or any(s not in ("done",) for s in chat_state.values())
            )
            if new or busy:
                quiet_since = None
            elif quiet_since is None:
                quiet_since = now
            if (not busy and quiet_since is not None and now - quiet_since > 90) or now > deadline:
                break
            time.sleep(0.5)
    finally:
        run.observe() if run.process else None
        run.stop()
    result = summarise(run, cases, answered, health, chat_times)
    result["profile"] = args.profile
    (output / "result.json").write_text(json.dumps(result, indent=1, default=str), encoding="utf-8")
    (output / "report.md").write_text(report(result), encoding="utf-8")
    print(f"Report: {output / 'report.md'}")
    return 0 if result["checks_passed"] else 1


def _db(run):
    path = run.folder / "wasel.sqlite3"
    db = sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    return db


def _service_waits(db):
    """SV64 review: from the service's own records, for each reply a person sent in a case: the
    time until a wake started on it (queueing) and until the agent's next message in the case."""
    from datetime import datetime

    def at(value):
        return datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()

    case_of, starts, outs = {}, {}, {}
    for row in db.execute("SELECT case_id, payload FROM coordination_trace ORDER BY sequence"):
        p = json.loads(row["payload"])
        data, when = p.get("data") or {}, at(p["recorded_at"])
        if p["kind"] == "open_message_identity":
            case_of[data["message_id"]] = row["case_id"]
        elif p["kind"] == "wake_started":
            starts.setdefault(row["case_id"], []).append(when)
        elif p["kind"] == "message":
            outs.setdefault(row["case_id"], []).append(when)
    queued, answered = [], []
    for row in db.execute("SELECT payload FROM coordination_messages WHERE direction='inbound'"):
        p = json.loads(row["payload"])
        case = case_of.get(p.get("message_id"))
        if case is None or "received_at" not in p:
            continue
        received = at(p["received_at"])
        start = next((x for x in starts.get(case, ()) if x >= received - 0.5), None)
        reply = next((x for x in outs.get(case, ()) if x > received), None)
        if start is not None:
            queued.append(start - received)
        if reply is not None:
            answered.append(reply - received)
    return {
        "queued": {"median": pct(queued, 0.5), "p95": pct(queued, 0.95), "max": pct(queued, 1.0)},
        "next_message": {
            "count": len(answered),
            "median": pct(answered, 0.5),
            "p95": pct(answered, 0.95),
            "max": pct(answered, 1.0),
        },
    }


def pct(values, q):
    if not values:
        return None
    values = sorted(values)
    return round(values[min(len(values) - 1, int(q * len(values)))], 1)


def summarise(run, cases, answered, health, chat_times):
    out = [e for e in run.transcript if e["kind"] == "out"]
    # Wait after each scripted reply: until WASEL's next message to that person about that case.
    waits = []
    for a in answered:
        number = cases[a["case"]]["number"]
        nxt = next(
            (
                e["at"]
                for e in out
                if e["who"] == a["who"] and number in e["text"] and e["at"] > a["abs"]
            ),
            None,
        )
        if nxt is not None:
            waits.append(nxt - a["abs"])
    first_contact = []
    for c in cases.values():
        first = next((e["at"] for e in out if c["number"] in e["text"]), None)
        if first is not None:
            first_contact.append(first - c["abs_opened"])
    db = _db(run)
    numbers = {c["number"]: n for n, c in cases.items()}
    case_ids = {}
    for row in db.execute(
        "SELECT case_id, company_order_number, closed_at FROM coordination_cases"
    ):
        if row["company_order_number"] in numbers:
            case_ids[row["case_id"]] = (numbers[row["company_order_number"]], row["closed_at"])
    calls, wakes, agreed, model_failures = [], [], set(), 0
    for row in db.execute("SELECT case_id, payload FROM coordination_trace ORDER BY sequence"):
        if row["case_id"] not in case_ids:
            continue
        p = json.loads(row["payload"])
        kind, data = p.get("kind"), p.get("data") or {}
        if kind in ("delay_agreed", "rejection_agreed", "open_handoff"):
            agreed.add(case_ids[row["case_id"]][0])
        if kind == "call":
            for m in data.get("model") or ():
                calls.append(m)
        if kind == "wake_finished":
            wakes.append(data)
            model_failures += int(data.get("model_retries") or 0)
    service_waits = _service_waits(db)
    db.close()
    reported = {
        n
        for n, c in cases.items()
        if any(c["number"] in e["text"] for e in out if e["who"] == MANAGER)
    }
    closed = {n for n, closed_at in case_ids.values() if closed_at}
    settled = agreed | reported | closed
    opened = {n for n, _ in case_ids.values()}
    wrong = [
        e["text"][:80]
        for e in out
        for n, c in cases.items()
        if c["number"] in e["text"] and e["who"] not in (c["driver"], c["merchant"], MANAGER, STAFF)
    ]
    repeats, repeated = 0, []
    by_person = {}
    for e in out:
        if by_person.get(e["who"]) == e["text"]:
            repeats += 1
            repeated.append(f"{e['who']}: {e['text'][:80]}")
        by_person[e["who"]] = e["text"]
    prompt = sum(m.get("prompt_tokens") or 0 for m in calls)
    cached = sum(m.get("cached_tokens") or 0 for m in calls)
    cost = sum(
        (Decimal(m["reported_cost_usd"]) for m in calls if m.get("reported_cost_usd")), Decimal(0)
    )
    log = "".join(
        p.read_text(encoding="utf-8", errors="replace") for p in run.folder.glob("service-*.log")
    )
    rate_limited = log.count(" 429") + log.lower().count("rate limit")
    by_phase = {}
    for n, c in cases.items():
        by_phase.setdefault(c["phase"], []).append(n)
    checks = {
        "every case opened": len(opened) == len(cases),
        "every case ended in an agreement, a report, a handoff or a close": settled >= set(cases),
        "no message about a case went to someone outside it": not wrong,
        "no message sent twice in a row": repeats == 0,
        "no coordination or worker error": not any(
            h.get("coordination_error") or h.get("worker_error") for h in health
        ),
        "no lock wait failures": not any(h.get("lock_wait_failures") for h in health),
    }
    return {
        "cases": len(cases),
        "scripted_answers": len(answered),
        "phases": {k: len(v) for k, v in by_phase.items()},
        "opened": len(opened),
        "agreed": len(agreed),
        "reported": len(reported),
        "closed": len(closed),
        "unsettled": sorted(set(cases) - settled),
        "service_waits_seconds": service_waits,
        "reply_wait_seconds": {
            "count": len(waits),
            "median": pct(waits, 0.5),
            "p95": pct(waits, 0.95),
            "max": pct(waits, 1.0),
        },
        "first_contact_seconds": {
            "count": len(first_contact),
            "median": pct(first_contact, 0.5),
            "p95": pct(first_contact, 0.95),
            "max": pct(first_contact, 1.0),
        },
        "model_calls": len(calls),
        "model_seconds": round(sum(m.get("elapsed_seconds") or 0 for m in calls), 1),
        "model_call_seconds": {
            "median": pct([m.get("elapsed_seconds") or 0 for m in calls], 0.5),
            "p95": pct([m.get("elapsed_seconds") or 0 for m in calls], 0.95),
            "max": pct([m.get("elapsed_seconds") or 0 for m in calls], 1.0),
        },
        "wakes": len(wakes),
        "model_retries": model_failures,
        "rate_limit_lines_in_log": rate_limited,
        "prompt_tokens": prompt,
        "cached_share": round(100 * cached / prompt) if prompt else None,
        "cost_usd": str(cost),
        "cost_per_case_usd": str((cost / len(cases)).quantize(Decimal("0.0001")))
        if cases
        else None,
        "peak_coordination_workers": max(
            (h.get("active_coordination_workers") or 0 for h in health), default=0
        ),
        "peak_pending_wakes": max(
            (h.get("pending_coordination_wakes") or 0 for h in health), default=0
        ),
        "peak_turn_workers": max((h.get("active_turn_workers") or 0 for h in health), default=0),
        "order_chat_seconds": [
            {"who": w, "step": s, "seconds": round(t, 1)} for w, s, t in chat_times
        ],
        "health": health,
        "wrong_recipient": wrong[:5],
        "repeats": repeats,
        "repeated": repeated[:5],
        "checks": checks,
        "checks_passed": all(checks.values()),
    }


def report(r):
    lines = [
        f"# Live coordination load test ({r['profile']})",
        "",
        f"Cases {r['cases']} {r['phases']}: opened {r['opened']}, agreed {r['agreed']}, "
        f"reported {r['reported']}, closed {r['closed']}, unsettled {r['unsettled']}.",
        "",
        f"- Scripted answers sent: {r['scripted_answers']}",
        f"- From a person's reply (service records): queued before the agent starts {r['service_waits_seconds']['queued']}; until the agent's next message in the case {r['service_waits_seconds']['next_message']}",
        f"- Until WASEL's next message to that same person (includes waiting for others) (s): {r['reply_wait_seconds']}",
        f"- From the company event to WASEL's first message about the case (s): {r['first_contact_seconds']}",
        f"- Model calls {r['model_calls']}, {r['model_seconds']} s in all; per call {r['model_call_seconds']}; wakes {r['wakes']}; retries {r['model_retries']}; rate-limit lines in the log {r['rate_limit_lines_in_log']}",
        f"- Peaks: coordination workers {r['peak_coordination_workers']} of 4, waiting wakes {r['peak_pending_wakes']}, order-chat workers {r['peak_turn_workers']}",
        f"- Cost USD {r['cost_usd']} ({r['cost_per_case_usd']} per case); prompt reused {r['cached_share']}%",
        f"- Order chats: {r['order_chat_seconds']}",
        "",
        "Checks:",
    ]
    lines += [f"- {'PASS' if ok else 'FAIL'} {name}" for name, ok in r["checks"].items()]
    if r["repeated"]:
        lines += ["", "Sent twice in a row: " + "; ".join(r["repeated"])]
    if r["wrong_recipient"]:
        lines += ["", "Wrong recipients: " + "; ".join(r["wrong_recipient"])]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    sys.exit(main())

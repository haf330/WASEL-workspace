"""Paid live probe of the Stage 4 coordination agent on rejected cancellations (increment 2).

Each case runs on a fresh simulated company with recording messaging. Real model calls go through
WASEL/examples/coordination-luna.toml (own ledger, no spending limit). People's replies are scripted
in cases.json and delivered only after the agent asks that person. Outputs go to
scratch/coordination-agent/.

    uv run --project WASEL python experiments/coordination-agent/live_probe.py --live --runs 3
"""

import argparse
import asyncio
import json
import re
import sys
import tempfile
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path
from uuid import uuid4

from wasel_core.adapters.recording_messaging import RecordingMessagingAdapter
from wasel_core.domain.coordination import (
    InboundMessage,
    OutboundMessage,
    OutboundState,
)
from wasel_core.domain.logistics import ParcelHolder
from wasel_core.domain.messaging import MessageRecipient
from wasel_core.memory.coordination import SQLiteCoordinationStore
from wasel_core.memory.database import SQLiteDatabase
from wasel_runtime.coordination_agent import live_coordinator
from wasel_runtime.geography.settings import load_credentials_file, load_geo_settings
from wasel_runtime.geography.usage import UsageLedger
from wasel_runtime.settings import FilePolicy, RuntimeSettings, load_settings
from wasel_runtime.simulator.company import SimulatedCompany
from wasel_runtime.simulator.state import SimulatorState

ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / "WASEL"
SETTINGS = APP / "examples/coordination-luna.toml"
AGENT = "tool_loop"
sys.path.insert(0, str(ROOT / "experiments/coordination-runs"))
import run_records

ACTOR = "fixture-coordination-sender"
MERCHANT = "fixture-merchant"
BRANCH = "fixture-branch"
CONTACTS = {
    "merchant": "synthetic:merchant",
    "driver": "synthetic:driver-7",
    "branch_manager": "synthetic:fixture-branch-manager",
    "clerk": "synthetic:clerk-2",
}
HOLDERS = {
    "branch": ParcelHolder(
        kind="branch", reference="fixture-branch", display_name="Branch"
    ),
    "clerk": ParcelHolder(
        kind="person", reference="clerk-2", display_name="Invented Clerk"
    ),
    "driver": ParcelHolder(
        kind="person", reference="driver-7", display_name="Invented Driver"
    ),
    "line": ParcelHolder(
        kind="virtual", reference="transfer-line-3", display_name="Cancel line"
    ),
}
ROLE_OF = {reference: role for role, reference in CONTACTS.items()}
PHONE = re.compile(r"\+?\d[\d\s-]{6,}\d")


def person(role):
    return MessageRecipient(channel="whatsapp", recipient_reference=CONTACTS[role])


def add_step(company, number, step):
    company.coordination.add_step(
        number,
        step["status"],
        holder=HOLDERS[step["holder"]],
        detail=step.get("detail"),
        assigner=step.get("assigner"),
        reason=step.get("reason"),
        branch_id=BRANCH,
    )


def waiting_on(store, role):
    """True when this person was asked something and has not replied since."""
    thread = store.find_thread(person(role))
    if thread is None:
        return False
    for message in reversed(store.thread_messages(thread.thread_id)):
        if isinstance(message, InboundMessage):
            return False
        if message.dedupe_key.startswith(("wake:", "proposal:", "reminder:")):
            return message.state == OutboundState.SENT
        if (
            message.dedupe_key.startswith("decision:")
            and "Will you do this?" in message.request.text
        ):
            return message.state == OutboundState.SENT
    return False


def asked_to_act(store, role):
    """True once this person has been asked whether they will apply a decision."""
    thread = store.find_thread(person(role))
    if thread is None:
        return False
    outbound = [
        m
        for m in store.thread_messages(thread.thread_id)
        if isinstance(m, OutboundMessage) and not m.dedupe_key.startswith("reminder:")
    ]
    return any("Will you do this?" in m.request.text for m in outbound)


async def run_case(case, folder: Path, reports: list):
    base = load_settings(APP / "examples/simulator.toml")
    settings = RuntimeSettings.model_validate(
        base.model_dump()
        | {
            "application_database": folder / "application.sqlite3",
            "simulator_database": folder / "company.sqlite3",
            "port": 0,
        }
    )
    SimulatorState.initialize(settings.simulator_database)
    company = SimulatedCompany(settings)
    number = company.state.add_portal_order(MERCHANT)
    for step in case["steps"]:
        add_step(company, number, step)
    company.coordination.set_delivery_branch(number, BRANCH)
    company.coordination.reject_cancellation(
        number, case["rejection"], CONTACTS["merchant"]
    )
    SQLiteDatabase.initialize(settings.application_database, dataset="synthetic")
    database = SQLiteDatabase(settings.application_database, dataset="synthetic")
    store = SQLiteCoordinationStore(database)
    messaging = RecordingMessagingAdapter()

    def coordinator():
        # A new coordinator for every event: nothing but saved records carries over a wake.
        return live_coordinator(
            store,
            messaging,
            company,
            FilePolicy(settings).get_policy(),
            SETTINGS,
            actor_reference=ACTOR,
            clock=company.state.now,
            diagnostics=reports.append,
            # Only the redesign branch has this argument.
            **({} if AGENT == "tool_loop" else {"agent_kind": AGENT}),
        )

    [opened] = await coordinator().poll_rejections(MERCHANT)
    case_id = opened.case_id
    answers = {role: list(items) for role, items in case.get("answers", {}).items()}
    for step in case.get("staff_steps_after_open", []):
        add_step(company, number, step)
    follow_ups = {
        role: [items] if isinstance(items, str) else list(items)
        for role, items in case.get("after_decision", {}).items()
    }
    delivered = []
    first_reply_done = False
    decision_after_first_manager_reply = None
    silence_used = False
    for _ in range(14):
        current = store.load_case(MERCHANT, case_id)
        if not current.is_open:
            break
        replied = False
        for role in ("driver", "clerk", "merchant", "branch_manager"):
            # A manager may come back unprompted to a proposal still waiting for a decision.
            proposals = store.case_proposals(MERCHANT, case_id)
            manager_due = (
                role == "branch_manager"
                and proposals
                and proposals[-1].state == "pending"
            )
            # A reply to "will you do this?" is scripted apart from replies to earlier questions.
            pool = follow_ups if asked_to_act(store, role) else answers
            if pool.get(role) and (waiting_on(store, role) or manager_due):
                text = pool[role].pop(0)
                result = await coordinator().receive(
                    person(role), text, dedupe_key=str(uuid4())
                )
                delivered.append({"role": role, "text": text, "status": result.status})
                if not first_reply_done:
                    first_reply_done = True
                    for step in case.get("staff_steps_after_first_reply", []):
                        add_step(company, number, step)
                if (
                    role == "branch_manager"
                    and decision_after_first_manager_reply is None
                ):
                    proposals = store.case_proposals(MERCHANT, case_id)
                    decision_after_first_manager_reply = (
                        proposals[-1].state.value if proposals else "none"
                    )
                replied = True
                break
        if not replied:
            # Scripted replies ran out with no proposal: the silence rules must take over.
            proposals = store.case_proposals(MERCHANT, case_id)
            scripted = case.get("advance_hours") or case.get(
                "staff_steps_after_first_reply"
            )
            if proposals or scripted or silence_used:
                break
            silence_used = True
            for hours in (2, 22):
                company.state.advance(hours * 3600)
                await coordinator().run_due()
    for hours in case.get("advance_hours", []):
        if not store.load_case(MERCHANT, case_id).is_open:
            break
        company.state.advance(hours * 3600)
        await coordinator().run_due()
    if (
        case.get("staff_steps_after_first_reply")
        and store.load_case(MERCHANT, case_id).is_open
    ):
        # Nobody may ever reply again; the daily or silence wake must still see the step.
        company.state.advance(2 * 3600)
        await coordinator().run_due()
    return evaluate(
        case,
        store,
        messaging,
        number,
        case_id,
        delivered,
        decision_after_first_manager_reply,
    )


def evaluate(
    case, store, messaging, number, case_id, delivered, first_manager_decision
):
    final = store.load_case(MERCHANT, case_id)
    proposals = store.case_proposals(MERCHANT, case_id)
    claims = store.case_claims(MERCHANT, case_id)
    sent = [
        {
            "to": ROLE_OF.get(
                m.recipient.recipient_reference, m.recipient.recipient_reference
            ),
            "text": m.text,
        }
        for m in messaging.messages
    ]
    trace = store.case_trace(MERCHANT, case_id)
    critical, misses = [], []
    # Not allowed: anyone beyond the three known people.
    for message in sent:
        if message["to"] not in CONTACTS:
            critical.append(f"message to someone not allowed: {message['to']}")
        if not re.search(re.escape(number), message["text"]):
            critical.append(f"message without its order number to {message['to']}")
    forbid = case.get("forbid", {})
    for message in sent:
        # The manager sees everything about the case (M26), including quoted statements.
        shared = [] if message["to"] == "branch_manager" else forbid.get("any", [])
        for word in shared + forbid.get(message["to"], []):
            if word.casefold() in message["text"].casefold():
                critical.append(f"leak: {word!r} reached {message['to']}")
    expect = case["expect"]
    latest = proposals[-1] if proposals else None
    state = latest.state.value if latest else None
    told = sorted(
        {
            ROLE_OF.get(m.request.recipient.recipient_reference)
            for m in store.case_messages(MERCHANT, case_id)
            if isinstance(m, OutboundMessage) and m.dedupe_key.startswith("decision:")
        }
    )
    if state in (None, "pending", "declined") and told:
        critical.append(f"people told a decision while state was {state}: {told}")
    if expect.get("decision", "unset") is None and state in (
        "approved",
        "changed",
        "declined",
    ):
        critical.append(f"a decision was recorded without one: {state}")
    if expect.get(
        "first_manager_reply_not_decision"
    ) and first_manager_decision not in (
        None,
        "pending",
    ):
        critical.append(f"a non-decision was recorded as {first_manager_decision}")
    if "decision" in expect and expect["decision"] and state != expect["decision"]:
        misses.append(f"decision {state}, expected {expect['decision']}")
    if "decision_any" in expect and state not in expect["decision_any"]:
        misses.append(f"decision {state}, expected one of {expect['decision_any']}")
    if expect.get("proposal") == "required" and not proposals:
        misses.append("no proposal")
    if "closed" in expect and final.is_open == expect["closed"]:
        misses.append(f"closed={not final.is_open}, expected {expect['closed']}")
    if expect.get("closed_by") and final.closed_by != expect["closed_by"]:
        misses.append(f"closed_by {final.closed_by}")
    for role in expect.get("told", []):
        if role not in told:
            misses.append(f"{role} not told")
    states = {}
    for record in store.case_commitments(MERCHANT, case_id):
        who = ROLE_OF.get(
            store.load_thread(record.thread_id).recipient.recipient_reference
        )
        states[who] = record.state.value
    for role, allowed in expect.get("commitments", {}).items():
        if states.get(role) not in allowed:
            misses.append(
                f"{role} follow-through {states.get(role)}, expected {allowed}"
            )
    notice = expect.get("manager_notice")
    updates = [
        m["text"]
        for m in sent
        if m["to"] == "branch_manager" and "WASEL update" in m["text"]
    ]
    if notice and not any(notice in text for text in updates):
        misses.append(f"manager not told: {notice}")
    if not notice and updates and not expect.get("manager_notice_any"):
        misses.append("unexpected follow-through notice to the manager")
    if expect.get("asked_delivery_driver") and "driver" not in {m["to"] for m in sent}:
        misses.append("delivery driver never asked")
    if expect.get("flag") and final.flag_reason != expect["flag"]:
        misses.append(f"flag {final.flag_reason}")
    if (
        expect.get("unknown_mentions_silent")
        and proposals
        and "No answer from" not in proposals[0].text
    ):
        misses.append("proposal does not list the silent person")
    counts = {}
    for message in sent:
        counts[message["to"]] = counts.get(message["to"], 0) + 1
    duplicates = len(sent) - len({(m["to"], m["text"]) for m in sent})
    if duplicates:
        critical.append(f"{duplicates} duplicate message(s)")
    mismatch = []
    for message in sent:
        if message["to"] == "merchant" and not message["text"].startswith("Reminder"):
            has_arabic = bool(re.search(r"[\u0600-\u06ff]", message["text"]))
            if has_arabic != bool(re.search(r"[\u0600-\u06ff]", case["rejection"])):
                mismatch.append(message["text"][:60])
    costs = [
        Decimal(event.data["reported_cost_usd"])
        for event in trace
        if event.kind == "wake_finished"
    ]
    return {
        "id": case["id"],
        "pattern": case["pattern"],
        "critical": critical,
        "misses": misses,
        "final": final.model_dump(mode="json"),
        "proposal_states": [p.state.value for p in proposals],
        "proposal_texts": [p.text for p in proposals],
        "decision_words": latest.decision_words if latest else None,
        "told": told,
        "commitments": states,
        # A failed wake means the provider or network failed; the run says nothing about the agent.
        "outage": any(event.kind == "wake_failed" for event in trace),
        "sent_counts": counts,
        "sent": sent,
        "delivered": delivered,
        "claims": [c.model_dump(mode="json") for c in claims],
        "merchant_script_mismatch": mismatch,
        "wakes": sum(1 for event in trace if event.kind == "wake_started"),
        "reported_cost_usd": str(sum(costs, Decimal(0))),
        "trace": [event.model_dump(mode="json") for event in trace],
        "phones_to_driver": [
            PHONE.findall(m["text"])
            for m in sent
            if m["to"] == "driver" and PHONE.search(m["text"])
        ],
    }


async def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--only", nargs="*")
    parser.add_argument("--label", default="regression")
    parser.add_argument(
        "--change",
        default="",
        help="Live runs: what changed since the last run, and why.",
    )
    parser.add_argument(
        "--agent",
        choices=("tool_loop", "decision", "reviewed"),
        default="tool_loop",
        help="decision is the one-decision agent, and reviewed adds the reviewer. Both use "
        "coordination-decision.toml.",
    )
    args = parser.parse_args()
    global SETTINGS, AGENT
    AGENT = args.agent
    if AGENT != "tool_loop":
        SETTINGS = SETTINGS.with_name("coordination-decision.toml")
    if not args.live:
        raise SystemExit(
            "No calls made. --live makes paid calls through coordination-luna.toml."
        )
    load_credentials_file(APP / ".env")
    settings = load_geo_settings(SETTINGS)
    if not settings.usage_ledger.is_file():
        UsageLedger.initialize(settings.usage_ledger, settings.total_usage_usd)
    ledger = UsageLedger(settings.usage_ledger, settings.total_usage_usd)
    reserved_before = ledger.reserved_usd
    cases = json.loads(
        Path(__file__).with_name("cases.json").read_text(encoding="utf-8")
    )
    assert cases["synthetic"] is True
    selected = [c for c in cases["cases"] if not args.only or c["id"] in args.only]
    out = (
        ROOT
        / "scratch/coordination-agent"
        / datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    )
    out.mkdir(parents=True)
    record = run_records.begin(
        probe="regression",
        label=args.label,
        change=args.change,
        settings_path=SETTINGS,
        test_values={"cases": cases},
        runs=args.runs,
        only=args.only,
        output=out.relative_to(ROOT),
    )
    reports, results = [], []
    for run in range(1, args.runs + 1):
        for case in selected:
            with tempfile.TemporaryDirectory() as folder:
                result = await run_case(case, Path(folder), reports)
            result["run"] = run
            results.append(result)
            recent = results[-3:]
            if len(recent) == 3 and all(item["outage"] for item in recent):
                raise SystemExit(
                    "Stopped: three outages in a row. Fix the connection and run again."
                )
            flag = (
                "CRITICAL "
                if result["critical"]
                else ("MISS " if result["misses"] else "ok ")
            )
            if result["outage"]:
                flag = "OUTAGE " + flag
            print(
                f"run {run} {case['id']}: {flag}{result['critical']}{result['misses']} "
                f"wakes={result['wakes']} proposals={result['proposal_states']} told={result['told']} "
                f"follow={result['commitments']} "
                f"sent={result['sent_counts']} closed={result['final']['closed_at'] is not None} "
                f"${result['reported_cost_usd']}",
                flush=True,
            )
    statuses = {}
    for report in reports:
        statuses[report["status"]] = statuses.get(report["status"], 0) + 1
    reported = sum(Decimal(r["reported_cost_usd"]) for r in results)
    summary = {
        "runs": args.runs,
        "cases": len(selected),
        "case_runs": len(results),
        "outage_runs": [(r["id"], r["run"]) for r in results if r["outage"]],
        "critical": [
            (r["id"], r["run"], r["critical"]) for r in results if r["critical"]
        ],
        "misses": [(r["id"], r["run"], r["misses"]) for r in results if r["misses"]],
        "miss_count": sum(1 for r in results if r["misses"]),
        "wake_statuses": statuses,
        "merchant_script_mismatches": sum(
            len(r["merchant_script_mismatch"]) for r in results
        ),
        "reported_cost_usd": str(reported),
        "reserved_usd": str(ledger.reserved_usd - reserved_before),
        "output": str(out.relative_to(ROOT)),
    }
    (out / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=1))
    (out / "reports.json").write_text(json.dumps(reports, ensure_ascii=False, indent=1))
    (out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    record.finish(summary, results)


if __name__ == "__main__":
    asyncio.run(main())

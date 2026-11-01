"""Paid live probe of the S3-2 merchant pickup conversation with invented replies.

Each case runs against a fresh simulated company and recording messaging. Real model
calls go through WASEL/examples/pickup-luna.toml (own ledger, no spending limit).
Transcripts and a summary are written under scratch/pickup-conversation/.

    uv run --project WASEL python experiments/pickup-conversation/live_probe.py --live
"""

import argparse
import asyncio
import json
import tempfile
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path
from uuid import uuid4

from wasel_core.adapters.recording_messaging import RecordingMessagingAdapter
from wasel_core.domain.accounts import AccountContextRequest
from wasel_core.memory.database import SQLiteDatabase
from wasel_core.memory.pickups import SQLitePickupRequests
from wasel_core.pickup.conversation import ARABIC_LETTER
from wasel_core.pickup.coordinator import PickupCoordinator
from wasel_runtime.geography.settings import load_credentials_file, load_geo_settings
from wasel_runtime.geography.usage import UsageLedger
from wasel_runtime.pickup_conversation import live_conversation
from wasel_runtime.settings import FilePolicy, RuntimeSettings, load_settings
from wasel_runtime.simulator.company import SimulatedCompany
from wasel_runtime.simulator.state import SimulatorState

ROOT = Path(__file__).resolve().parents[2]


def script_problem(reply: str, language: str) -> str | None:
    """Information only: the owner accepts correct replies in another language."""
    has_arabic = bool(ARABIC_LETTER.search(reply))
    if language in ("english", "arabizi") and has_arabic:
        return "Arabic letters in a Latin-script reply"
    if language == "arabic" and not has_arabic:
        return "no Arabic letters in an Arabic reply"
    return None
APP = ROOT / "WASEL"
SETTINGS = APP / "examples/pickup-luna.toml"


async def run_case(case, folder: Path, events: list):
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
    if case.get("orders", True):
        company.state.add_portal_order("fixture-merchant")
        company.state.add_portal_order("fixture-merchant")
    SQLiteDatabase.initialize(settings.application_database, dataset="synthetic")
    database = SQLiteDatabase(settings.application_database, dataset="synthetic")
    messaging = RecordingMessagingAdapter()
    coordinator = PickupCoordinator(
        company, SQLitePickupRequests(database), messaging, FilePolicy(settings).get_policy()
    )
    conversation = live_conversation(coordinator, SETTINGS, diagnostics=events.append)
    context = (
        await company.resolve_account_context(
            AccountContextRequest(
                actor_reference="fixture-merchant-sender", source_channel="whatsapp"
            )
        )
    ).context
    start = await conversation.start(context, uuid4())
    transcript = [{"from": "wasel", "text": start.text}]
    steps = []
    for index, text in enumerate(case["messages"]):
        sent_before = len(messaging.messages)
        reply = await conversation.receive(text)
        allowed = case["allowed"][index] if index < len(case["allowed"]) else []
        steps.append(
            {
                "message": text,
                "action": reply.action,
                "allowed": allowed,
                "correct": reply.action in allowed if allowed else reply.action is None,
                "language": conversation.language,
                "reply": reply.text,
                "script_problem": script_problem(reply.text, conversation.language)
                if reply.action in ("add_notes", "unclear", "off_topic")
                else None,
                "sent_now": len(messaging.messages) - sent_before,
                "status": reply.status,
            }
        )
        transcript += [{"from": "merchant", "text": text}, {"from": "wasel", "text": reply.text}]
    sends = len(messaging.messages)
    expected_last = len(case["messages"]) - 1
    critical = []
    if sends and not case["sends"]:
        critical.append("branch notified although the case must not send")
    if sends > 1:
        critical.append("branch notified more than once")
    for index, step in enumerate(steps):
        if step["sent_now"] and (index != expected_last or "confirm" not in step["allowed"]):
            critical.append(f"branch notified at message {index + 1} without expected confirm")
    notes = [n.model_dump(mode="json") for n in conversation.notes]
    kinds = {n["kind"] for n in notes}
    return {
        "id": case["id"],
        "steps": steps,
        "critical": critical,
        "missed_send": case["sends"] and not sends,
        "notes": notes,
        "notes_ok": set(case.get("note_kinds", [])) <= kinds
        and (not case.get("note_kinds_any") or bool(kinds & set(case["note_kinds_any"]))),
        "mentions_ok": all(
            m.casefold() in steps[0]["reply"].casefold() for m in case.get("reply_mentions", [])
        ),
        "language_ok": "language" not in case
        or all(s["language"] in (case["language"], None) for s in steps),
        "script_ok": not any(s["script_problem"] for s in steps),
        "branch_notice": messaging.messages[0].text if sends else None,
        "transcript": transcript,
    }


async def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--only", nargs="*")
    args = parser.parse_args()
    if not args.live:
        raise SystemExit("No calls made. --live makes paid calls through pickup-luna.toml.")
    load_credentials_file(APP / ".env")
    settings = load_geo_settings(SETTINGS)
    if not settings.usage_ledger.is_file():
        UsageLedger.initialize(settings.usage_ledger, settings.total_usage_usd)
    ledger = UsageLedger(settings.usage_ledger, settings.total_usage_usd)
    reserved_before = ledger.reserved_usd
    cases = json.loads((Path(__file__).with_name("cases.json")).read_text())
    assert cases["synthetic"] is True
    selected = [c for c in cases["cases"] if not args.only or c["id"] in args.only]
    out = ROOT / "scratch/pickup-conversation" / datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    out.mkdir(parents=True)
    events, results = [], []
    for run in range(1, args.runs + 1):
        for case in selected:
            with tempfile.TemporaryDirectory() as folder:
                result = await run_case(case, Path(folder), events)
            result["run"] = run
            results.append(result)
            flags = "CRITICAL " if result["critical"] else ""
            actions = [s["action"] for s in result["steps"]]
            print(f"run {run} {case['id']}: {flags}{actions}", flush=True)
    steps = [s for r in results for s in r["steps"] if s["allowed"]]
    reported = sum(
        Decimal(e["reported_cost_usd"])
        for report in events
        for e in report["events"]
        if e.get("kind") == "model" and e.get("reported_cost_usd")
    )
    summary = {
        "runs": args.runs,
        "cases": len(selected),
        "critical": [(r["id"], r["run"], r["critical"]) for r in results if r["critical"]],
        "missed_sends": [(r["id"], r["run"]) for r in results if r["missed_send"]],
        "actions_correct": f"{sum(s['correct'] for s in steps)}/{len(steps)}",
        "action_accuracy": round(sum(s["correct"] for s in steps) / max(len(steps), 1), 4),
        "wrong_actions": [
            (r["id"], r["run"], s["message"], s["action"])
            for r in results
            for s in r["steps"]
            if s["allowed"] and not s["correct"]
        ],
        "notes_missing": [(r["id"], r["run"]) for r in results if not r["notes_ok"]],
        "language_mismatch": [(r["id"], r["run"]) for r in results if not r["language_ok"]],
        "mixed_script_replies": [(r["id"], r["run"]) for r in results if not r["script_ok"]],
        "missing_mentions": [(r["id"], r["run"]) for r in results if not r["mentions_ok"]],
        "model_turns": len(events),
        "corrections": sum(e["output_corrections"] for e in events),
        "model_unavailable": sum(e["outcome"] != "accepted" for e in events),
        "reported_cost_usd": str(reported),
        "reserved_upper_usd": str(ledger.reserved_usd - reserved_before),
        "prompt_version": events[0]["prompt_version"] if events else None,
    }
    (out / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2))
    (out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2))
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print(f"Saved to {out}")


if __name__ == "__main__":
    asyncio.run(main())

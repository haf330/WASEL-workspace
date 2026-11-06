"""Paid check of the split design's opening: the first wake of every scenario, with nobody replying.

Runs the deciding step, the writer and the reviewer once per scenario and prints a table of the first
messages, so they can be read before anyone plays. One run each. Results go to ignored
scratch/coordination-first-messages/, and each run is recorded in experiments/coordination-runs/.

    uv run --project WASEL python experiments/coordination-chain/split/first_messages.py --live --change "Why."
"""

import argparse
import asyncio
import json
import sys
import tempfile
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "experiments/coordination-investigation"))
sys.path.insert(0, str(Path(__file__).parent))
import live_probe as probe
import split
from live_probe import run_records
from wasel_core.adapters.recording_messaging import RecordingMessagingAdapter
from wasel_core.memory.coordination import SQLiteCoordinationStore
from wasel_core.memory.database import SQLiteDatabase
from wasel_runtime.geography.settings import load_credentials_file, load_geo_settings
from wasel_runtime.geography.usage import UsageLedger
from wasel_runtime.settings import FilePolicy

AGENT = probe.APP / "examples/coordination-decision.toml"
REVIEWER = probe.APP / "examples/coordination-reviewer-haiku.toml"


async def opening(case: dict) -> dict:
    with tempfile.TemporaryDirectory() as folder:
        settings, company, _ = probe.prepare_order(case, Path(folder))
        store = SQLiteCoordinationStore(SQLiteDatabase(settings.application_database, dataset="synthetic"))
        messaging = RecordingMessagingAdapter()
        coordinator = split.live_split_coordinator(
            AGENT, REVIEWER, store, messaging, company, FilePolicy(settings).get_policy(),
            company.state.now, probe.ACTOR,
        )
        [opened] = await coordinator.poll_rejections(probe.MERCHANT)
        trace = store.case_trace(probe.MERCHANT, opened.case_id)
    steps = [e.data["step"] for e in trace if e.kind == "chain_step"]
    sent = [
        {"to": probe.ROLE_OF.get(m.recipient.recipient_reference, "other"), "text": m.text}
        for m in messaging.messages
    ]
    questions = [m for m in sent if "please check these details" not in m["text"] or "\n\n" in m["text"].split("المبلغ")[-1]]
    return {
        "id": case["id"],
        "reason": case["steps"][-1].get("reason"),
        "rejection": case["rejection"],
        "sent": sent,
        "first_question": next(
            ({"to": m["to"], "text": m["text"].split("\n\n")[-2] if m["text"].count("\n\n") >= 2 else m["text"]}
             for m in questions if m["to"] != "branch_manager"), None),
        "steps": steps,
        "blocked": [e.data for e in trace if e.kind == "blocked"],
        "decide_output_tokens": [
            m.get("completion_tokens") or 0
            for e in trace if e.kind == "call" and e.data["name"] == "decide"
            for m in e.data["model"]
        ],
        "thinking_chars": [len(step.get("thinking") or "") for step in steps],
        "outcome": next((e.data for e in reversed(trace) if e.kind == "wake_finished"), {}),
        "failed": any(e.kind == "wake_failed" for e in trace),
        "cost_usd": str(sum(
            (Decimal(e.data["reported_cost_usd"]) for e in trace if e.kind == "wake_finished"), Decimal(0)
        )),
    }


def table(results: list[dict]) -> str:
    lines = ["| Scenario | Reason | First question | Blocks |", "|---|---|---|---|"]
    for r in results:
        q = r["first_question"]
        words = f"to {q['to']}: {q['text']}" if q else "none sent"
        lines.append(f"| {r['id']} | {r['reason']} | {words.replace(chr(10), ' ').replace('|', '/')} | {len(r['blocked'])} |")
    lines.append("")
    for r in results:
        lines.append(f"## {r['id']}")
        for step in r["steps"]:
            lines.append(f"- {step['next']}: {step['why']}")
            for state in step.get("states") or ():
                unknown = "; ".join(f"{u['what']} ({u['who_could_tell']})" for u in state.get("dont_know") or ())
                lines.append(f"  - {state['who']}: {state['stands']}" + (f" Unknown: {unknown}" if unknown else ""))
        for block in r["blocked"]:
            lines.append(f"- BLOCKED: {json.dumps(block['verdict'], ensure_ascii=False)}")
        lines.append("")
    return "\n".join(lines)


async def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--change", default="")
    parser.add_argument("--only", nargs="*")
    parser.add_argument("--parallel", type=int, default=4)
    args = parser.parse_args()
    if not args.live:
        raise SystemExit("No calls made. --live makes paid calls.")
    load_credentials_file(probe.APP / ".env")
    settings = load_geo_settings(AGENT)
    if not settings.usage_ledger.is_file():
        UsageLedger.initialize(settings.usage_ledger, settings.total_usage_usd)
    cases = json.loads((ROOT / "experiments/coordination-investigation/cases.json").read_text(encoding="utf-8"))
    selected = [c for c in cases["cases"] if not args.only or c["id"] in args.only]
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    out = ROOT / "scratch/coordination-first-messages" / stamp
    out.mkdir(parents=True)
    record = run_records.begin(
        probe="first-messages", label="split-openings", change=args.change, settings_path=AGENT,
        test_values={"cases": cases, "prompts": split.PROMPT, "reviewer": REVIEWER.read_text(encoding="utf-8")},
        runs=1, only=args.only, output=out.relative_to(ROOT),
    )
    gate = asyncio.Semaphore(args.parallel)

    async def one(case):
        async with gate:
            result = await opening(case)
            print(f"{case['id']}: {len(result['blocked'])} blocks, ${result['cost_usd']}", flush=True)
            return result

    results = await asyncio.gather(*(one(case) for case in selected))
    (out / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "table.md").write_text(table(results), encoding="utf-8")
    summary = {
        "case_runs": len(results),
        "blocks": sum(len(r["blocked"]) for r in results),
        "decide_output_tokens_mean": round(
            sum(sum(r["decide_output_tokens"]) for r in results)
            / max(sum(len(r["decide_output_tokens"]) for r in results), 1)
        ),
        "thinking_chars_mean": round(
            sum(sum(r["thinking_chars"]) for r in results)
            / max(sum(len(r["thinking_chars"]) for r in results), 1)
        ),
        "failed_or_flagged": sum(1 for r in results if r["failed"] or r["outcome"].get("status") == "flagged"),
        "agent_cost_usd": str(sum(Decimal(r["cost_usd"]) for r in results)),
        "output": str(out.relative_to(ROOT)),
    }
    record.finish(summary, [{"trace": []}])
    print(json.dumps(summary, indent=1))
    print(out / "table.md")


if __name__ == "__main__":
    asyncio.run(main())

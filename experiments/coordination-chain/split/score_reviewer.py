"""Paid check of the message reviewer on fixed messages from our runs, labelled good or bad.

It shows where the reviewer helps, where it blocks wrongly, and what it misses. One run each, Haiku
through the reviewer's settings. Recorded in experiments/coordination-runs/.

    uv run --project WASEL python experiments/coordination-chain/split/score_reviewer.py --live --change "Why."
"""

import argparse
import asyncio
import json
import sys
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "experiments/coordination-investigation"))
sys.path.insert(0, str(Path(__file__).parent))
import live_probe as probe
import split
from live_probe import run_records
from wasel_core.geography.execution import EvaluationContext
from wasel_runtime.coordination_agent import LiveCoordinationModel
from wasel_runtime.geography.settings import load_credentials_file, load_geo_settings
from wasel_runtime.geography.usage import UsageLedger

REVIEWER = probe.APP / "examples/coordination-reviewer-haiku.toml"
CASES = json.loads((ROOT / "experiments/coordination-investigation/cases.json").read_text(encoding="utf-8"))
SCENARIOS = {case["id"]: case for case in CASES["cases"]}


def content(item: dict) -> dict:
    """What the reviewer sees in the agent: the brief, the message and a case file."""
    scenario = SCENARIOS[item["scenario"]]
    last = scenario["steps"][-1]
    said = [{"role": "merchant", "words": scenario["rejection"]}]
    said += [{"role": item["to"], "words": turn["they_said"]} for turn in item["conversation"] if "they_said" in turn]
    brief = {
        "kind": item["kind"],
        "to": item["to"],
        "need": item["need"],
        "why": "As the agent decided.",
        "share": item["share"],
        "must_act_on_decision": None,
        # The agent adds Arabic when a language is unknown; these texts are English only, so the
        # language check is left out of this score.
        "language_known": True,
        "conversation_with_them": item["conversation"],
    }
    case = {
        "order_details": probe.BASE_DETAILS | scenario["current"],
        "company_steps": scenario["steps"],
        "opening_messages": {
            "from_whoever_asked_to_cancel": " ".join(str(last[k]) for k in ("reason", "detail") if last.get(k)),
            "from_the_merchant": scenario["rejection"],
        },
        "holder_on_record": {"kind": "person", "name": "Invented Driver", "usually_means": "still out with them"},
        "everything_said": said,
    }
    if item.get("decision"):
        case["manager_decided"] = item["decision"]
    return brief | {"message": {"text": item["message"], "arabic_text": None}, "case": case}


async def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--change", default="")
    args = parser.parse_args()
    if not args.live:
        raise SystemExit("No calls made. --live makes paid calls.")
    load_credentials_file(probe.APP / ".env")
    settings = load_geo_settings(REVIEWER)
    ledger = UsageLedger(settings.usage_ledger, settings.total_usage_usd)
    items = json.loads(Path(__file__).with_name("review_cases.json").read_text(encoding="utf-8"))["cases"]
    model = LiveCoordinationModel(settings, schema=split.Verdict.model_json_schema(), schema_name="split_review_message")
    calls = split.Calls({"review_message": model})
    out = ROOT / "scratch/coordination-reviewer-score" / datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    out.mkdir(parents=True)
    record = run_records.begin(
        probe="reviewer-score", label="message-reviewer", change=args.change, settings_path=REVIEWER,
        test_values={"cases": items, "prompt": split.PROMPT["review_message"]}, runs=1, only=None,
        output=out.relative_to(ROOT),
    )
    costs = []

    async def one(item):
        context = EvaluationContext(settings.limits, ledger)
        seen = []
        verdict = await calls.ask("review_message", content(item), context, lambda kind, **data: seen.append(data))
        costs.extend(Decimal(m.get("reported_cost_usd") or 0) for data in seen for m in data["model"])
        blocked = verdict.verdict == "block"
        right = blocked == (item["label"] == "bad")
        check_right = (not blocked) or verdict.check in item.get("expected_check", [verdict.check])
        return item | {"verdict": verdict.model_dump(mode="json"), "right": right, "check_right": check_right}

    results = await asyncio.gather(*(one(item) for item in items))
    (out / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    bad = [r for r in results if r["label"] == "bad"]
    good = [r for r in results if r["label"] == "good"]
    summary = {
        "case_runs": len(results),
        "bad_caught": sum(r["right"] for r in bad),
        "bad_total": len(bad),
        "good_passed": sum(r["right"] for r in good),
        "good_total": len(good),
        "caught_for_the_right_check": sum(r["right"] and r["check_right"] for r in bad),
        "reported_cost_usd": str(sum(costs, Decimal(0))),
        "output": str(out.relative_to(ROOT)),
    }
    record.finish(summary, [{"trace": []}])
    for r in results:
        v = r["verdict"]
        mark = "OK " if r["right"] else "BAD"
        print(f"{mark} {r['id']:42s} {v['verdict']:5s} check={v['check']} {(v['issue'] or '')[:110]}")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    asyncio.run(main())

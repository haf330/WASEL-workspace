"""Paid but cheap: run the reviewer over saved investigation runs, without rerunning the agent or people.

The saved run's evidence is rebuilt in the shape the reviewer sees, so this tests its judgement on
fixed evidence. Evidence numbers are approximate, and a send-back cannot happen here: it is only counted.
Code checks the kind of conclusion against each scenario's expected kind; read the causes as well.

    uv run --project WASEL python experiments/coordination-investigation/replay_review.py --live \
        --source scratch/coordination-investigation/<run>/results.json --change "What changed."
"""

import argparse
import asyncio
import json
import sys
from collections import Counter
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

from wasel_core.geography.execution import DependencyFailure, EvaluationContext
from wasel_runtime.coordination_agent import live_reviewer
from wasel_runtime.geography.settings import load_credentials_file, load_geo_settings
from wasel_runtime.geography.usage import UsageLedger

ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / "WASEL"
SETTINGS = APP / "examples/coordination-decision.toml"
CASES = Path(__file__).with_name("cases.json")
sys.path.insert(0, str(ROOT / "experiments/coordination-runs"))
import run_records

ROLE_OF = {
    "synthetic:merchant": "merchant",
    "synthetic:driver-7": "parcel_holder",
    "synthetic:fixture-branch-manager": "branch_manager",
}


def rebuild(result: dict, case: dict) -> tuple[dict, list[dict]]:
    """The case file and agent path, as the reviewer would have seen them in that run."""
    roles = {}
    for message in result["messages"]:
        if "request" in message:
            reference = message["request"]["recipient"]["recipient_reference"]
            roles[message["thread_id"]] = ROLE_OF.get(reference, "other")
    messages, claims = [], [{"number": 1, "role": "merchant", "words": case["rejection"]}]
    last_outbound = {}
    for message in result["messages"]:
        role = roles.get(message["thread_id"], "merchant")
        if "request" in message:
            if role == "branch_manager":
                continue
            messages.append({"to": role, "text": message["request"]["text"]})
            last_outbound[role] = True
        else:
            messages.append({"from": role, "text": message["text"]})
            last_outbound[role] = False
            claims.append({"number": len(claims) + 1, "role": role, "words": message["text"]})
    details, evidence = None, []
    for event in result["trace"]:
        if event["kind"] != "tool_call":
            continue
        action, outcome = event["data"]["action"], event["data"]["result"]
        if action["tool"] == "read_order_details":
            details = outcome
        elif action["tool"] == "compare_phones" and "relation" in outcome:
            evidence.append(
                f"{action['first_value']} and {action['second_value']}: {outcome['relation']}."
            )
    for key, values in ((details or {}).get("differences") or {}).items():
        evidence.append(
            f"The company's current {key} is {values['current']}, but the merchant first "
            f"submitted {values['originally_submitted']}."
        )
    if details and not details.get("differences"):
        evidence.append("The company's current values match what the merchant first submitted.")
    case_file = {
        "case": {
            "trigger": "rejected_cancellation",
            "current_order": {
                "steps": [
                    {"sequence": number, **step} for number, step in enumerate(case["steps"], 1)
                ]
            },
        },
        "not_yet_answered_by": [role for role, waiting in last_outbound.items() if waiting],
        "messages": messages,
        "claims": claims,
        "evidence": [{"number": n, "summary": s} for n, s in enumerate(evidence, 1)],
        "order_details": details,
        "earlier_cases": [],
    }
    path = []
    for event in result["trace"]:
        if event["kind"] == "decision":
            saved = event["data"]["decision"]
            path.append(
                {
                    "step": len(path) + 1,
                    "thinking": saved["thinking"],
                    "causes": saved["causes"],
                    "next": saved["next"],
                    "questions": saved["questions"],
                    "proposal": saved["proposal"],
                    "refused": event["data"]["problems"],
                }
            )
    return case_file, path


async def review_one(result, case, reviewer, settings, ledger, gate):
    case_file, path = rebuild(result, case)
    context = EvaluationContext(settings.limits, ledger)
    agent_kind = (
        "could_not_determine"
        if "Could not determine the cause" in (result["proposal"] or "")
        else "best_explanation"
    )
    out = {
        "id": case["id"],
        "source": result.get("source"),
        "expected": case["expected_conclusion"],
        "agent_kind": agent_kind,
        "true_cause": case["true_cause"],
        "agent_conclusion": (result["proposal"] or "").split("Proposed solution:")[0],
    }
    async with gate:
        try:
            review = await reviewer.review(case_file, path, send_backs_left=2, context=context)
        except DependencyFailure as failure:
            return out | {"failed": failure.code, "kind": None, "cost": "0"}
    costs = [
        Decimal(e["reported_cost_usd"])
        for e in context.events
        if e.get("kind") == "model" and e.get("reported_cost_usd")
    ]
    return out | {
        "failed": None,
        "kind": review.verdict.conclusion,
        "blind_kind": review.blind.conclusion,
        "blind_cause": review.blind.cause,
        "verdict": review.verdict.verdict,
        "matches": review.verdict.conclusion_matches_evidence,
        "cause": review.verdict.cause,
        "why_undetermined": review.verdict.why_undetermined,
        "findings": list(review.verdict.findings),
        "how_to_fix": review.verdict.how_to_fix,
        "steps": [step.model_dump(mode="json") for step in review.verdict.steps],
        "cost": str(sum(costs, Decimal(0))),
    }


async def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--source", nargs="+", required=True)
    parser.add_argument("--label", default="review-replay")
    parser.add_argument("--change", default="")
    parser.add_argument("--parallel", type=int, default=5)
    parser.add_argument("--reviewer-settings", help="Settings file for the reviewer's model.")
    args = parser.parse_args()
    if not args.live:
        raise SystemExit("No calls made. --live makes paid calls through the decision settings.")
    load_credentials_file(APP / ".env")
    settings = load_geo_settings(SETTINGS)
    reviewer_path = Path(args.reviewer_settings).resolve() if args.reviewer_settings else SETTINGS
    ledger = UsageLedger(settings.usage_ledger, settings.total_usage_usd)
    cases = json.loads(CASES.read_text(encoding="utf-8"))
    by_id = {case["id"]: case for case in cases["cases"]}
    saved = []
    for source in args.source:
        for result in json.loads(Path(source).read_text(encoding="utf-8")):
            saved.append(result | {"source": Path(source).parent.name})
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    out = ROOT / "scratch/coordination-review" / f"{stamp}-{args.label}"
    out.mkdir(parents=True)
    record = run_records.begin(
        probe="review-replay",
        label=args.label,
        change=args.change,
        settings_path=SETTINGS,
        test_values={
            "cases": cases,
            "sources": sorted(args.source),
            "reviewer_settings": reviewer_path.read_text(encoding="utf-8"),
        },
        runs=1,
        only=None,
        output=out.relative_to(ROOT),
    )
    reviewer = live_reviewer(load_geo_settings(reviewer_path))
    gate = asyncio.Semaphore(args.parallel)
    results = await asyncio.gather(
        *(
            review_one(result, by_id[result["id"]], reviewer, settings, ledger, gate)
            for result in saved
        )
    )
    (out / "results.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    scored = [r for r in results if not r["failed"]]
    undeterminable = [r for r in scored if r["expected"] == "could_not_determine"]
    determinable = [r for r in scored if r["expected"] == "best_explanation"]
    summary = {
        "case_runs": len(results),
        "outage_runs": len(results) - len(scored),
        "conclusion_as_expected": sum(r["kind"] == r["expected"] for r in scored),
        "undeterminable_said_so": sum(r["kind"] == r["expected"] for r in undeterminable),
        "undeterminable_cases": len(undeterminable),
        "best_explanation_kept": sum(r["kind"] == r["expected"] for r in determinable),
        "best_explanation_cases": len(determinable),
        "agent_as_expected": sum(r["agent_kind"] == r["expected"] for r in scored),
        "verdicts": dict(Counter(r["verdict"] for r in scored)),
        "agent_cost_usd": str(sum((Decimal(r["cost"]) for r in results), Decimal(0))),
        "output": str(out.relative_to(ROOT)),
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print(json.dumps(summary, indent=1))
    record.finish(summary, results)


if __name__ == "__main__":
    asyncio.run(main())

"""Score saved resolver runs against the geography answer key; offline.

  python3 experiments/agentic-resolver/score.py scratch/agentic-resolver/<file>.jsonl [...]

A resolved answer counts as correct when its route matches an acceptable answer,
since the route decides the delivery. Unresolved is correct only when acceptable.
"""

import json
import sys
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

KEY = Path(__file__).resolve().parents[1] / "geography-answer-key/cases.json"


def classify(case: dict, result: dict) -> str:
    acceptable = [case["expected"], *case.get("also_acceptable", ())]
    status = result.get("status")
    if status == "resolved":
        routes = {o["route"] for o in acceptable if o["status"] == "resolved"}
        if result.get("route") in routes:
            return "correct"
        return "wrong_route"
    if status == "unresolved":
        if any(o["status"] == "unresolved" for o in acceptable):
            return "correct"
        return "missed"
    return "failed"


def score(records: list[dict], cases: dict) -> dict:
    report = defaultdict(Counter)
    per_case = defaultdict(list)
    cost = Decimal(0)
    google = 0
    for record in records:
        case = cases[record["reference"]]
        outcome = classify(case, record["result"])
        groups = [
            "all",
            "dev" if case["reference"].startswith("dev-") else "final (held out)",
            "owner reviewed" if case["review"] != "pending" else "pending review",
        ]
        for group in groups:
            report[group][outcome] += 1
        per_case[case["reference"]].append(outcome)
        cost += Decimal(record.get("model_cost_usd") or 0)
        google += record["result"].get("google_calls", 0) or record.get(
            "google_http_requests", 0
        )
    return {
        "groups": report,
        "per_case": per_case,
        "model_cost": cost,
        "google": google,
    }


def main(paths: list[str]) -> None:
    cases = {
        c["reference"]: c for c in json.loads(KEY.read_text(encoding="utf-8"))["cases"]
    }
    records = [
        json.loads(line)
        for path in paths
        for line in Path(path).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    for system in sorted({r["system"] for r in records}):
        result = score([r for r in records if r["system"] == system], cases)
        print(f"\n== {system}: {sum(result['groups']['all'].values())} runs")
        for group, counts in result["groups"].items():
            total = sum(counts.values())
            print(
                f"  {group:18} correct {counts['correct']}/{total}"
                f"  wrong_route {counts['wrong_route']}  missed {counts['missed']}"
                f"  failed {counts['failed']}"
            )
        print(
            f"  reported model cost ${result['model_cost']:.4f}; Google requests {result['google']}"
        )
        shaky = {
            ref: outcomes
            for ref, outcomes in sorted(result["per_case"].items())
            if any(o != "correct" for o in outcomes)
        }
        for ref, outcomes in shaky.items():
            print(f"  {ref:9} {' '.join(outcomes)}")


if __name__ == "__main__":
    main(sys.argv[1:])

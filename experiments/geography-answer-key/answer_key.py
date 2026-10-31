"""Check the draft geographic answer key and render its review sheet.

Offline only. No model, Google or network call. The private curated reference is
read only when explicitly supplied; it is never copied into the outputs.
"""

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).parent
STATUSES = {"resolved", "unresolved"}
CONFIDENCE = ("high", "medium", "low")


def load_cases(path: Path = HERE / "cases.json"):
    return json.loads(path.read_text(encoding="utf-8"))


def outcome_errors(prefix: str, outcome: dict) -> list[str]:
    errors = []
    status = outcome.get("status")
    if status not in STATUSES:
        errors.append(f"{prefix}: status must be resolved or unresolved")
    if status == "resolved" and not (outcome.get("areas") and outcome.get("route")):
        errors.append(f"{prefix}: resolved needs areas and route")
    if status == "unresolved" and (outcome.get("areas") or outcome.get("route")):
        errors.append(f"{prefix}: unresolved keeps areas only in partial_ok")
    return errors


def schema_errors(key: dict) -> list[str]:
    errors = []
    cases = key["cases"]
    refs = [case["reference"] for case in cases]
    if len(refs) != len(set(refs)):
        errors.append("duplicate case references")
    for case in cases:
        ref = case["reference"]
        if not case.get("original_address", "").strip():
            errors.append(f"{ref}: missing original address")
        expected = case["expected"]
        errors += outcome_errors(ref, expected)
        for index, alternative in enumerate(case.get("also_acceptable", ())):
            errors += outcome_errors(f"{ref} alternative {index}", alternative)
        if case.get("confidence") not in CONFIDENCE:
            errors.append(f"{ref}: confidence must be one of {CONFIDENCE}")
        accepted = set(expected.get("areas", ())) | set(expected.get("partial_ok", ()))
        for alternative in case.get("also_acceptable", ()):
            accepted |= set(alternative.get("areas", ())) | set(
                alternative.get("partial_ok", ())
            )
        if accepted & set(case.get("must_not", ())):
            errors.append(f"{ref}: an area is both accepted and forbidden")
        if not case.get("rationale", "").strip():
            errors.append(f"{ref}: missing rationale")
    return errors


def reference_errors(key: dict, reference_path: Path) -> list[str]:
    """Every cited label must exist; every stated route must be its normal route."""
    data = json.loads(reference_path.read_text(encoding="utf-8"))
    routes = defaultdict(set)
    for item in data["assignments"]:
        if item["service"] == "normal":
            routes[item["area"]].add(item["route_id"])
    errors = []
    for case in key["cases"]:
        ref = case["reference"]
        outcomes = [case["expected"], *case.get("also_acceptable", ())]
        labels = set(case.get("must_not", ()))
        for outcome in outcomes:
            labels |= set(outcome.get("areas", ())) | set(outcome.get("partial_ok", ()))
            for area in outcome.get("areas", ()):
                if area in routes and outcome["route"] not in routes[area]:
                    errors.append(
                        f"{ref}: {area} has normal route {sorted(routes[area])}, "
                        f"not {outcome['route']}"
                    )
        errors += [
            f"{ref}: unknown company area {label!r}" for label in labels - set(routes)
        ]
    return errors


def describe(outcome: dict) -> str:
    if outcome["status"] == "unresolved":
        partial = outcome.get("partial_ok") or ()
        return "unresolved" + (f" (may keep {', '.join(partial)})" if partial else "")
    text = f"{' or '.join(outcome['areas'])} → {outcome['route']}"
    if outcome.get("partial_ok"):
        text += (
            f" (broader {', '.join(outcome['partial_ok'])} acceptable only as partial)"
        )
    return text


def render_sheet(key: dict) -> str:
    cases = key["cases"]
    counts = Counter(case["confidence"] for case in cases)
    statuses = Counter(case["expected"]["status"] for case in cases)
    lines = [
        "# Geographic answer key — review sheet",
        "",
        "Generated from `cases.json` by `answer_key.py --sheet`; edit the JSON, not this file.",
        "",
        (
            f"**Status: {key['review_status']}.** {len(cases)} cases: "
            f"{statuses['resolved']} expected resolved, {statuses['unresolved']} unresolved. "
            f"Confidence: {counts['high']} high, {counts['medium']} medium, {counts['low']} low."
        ),
        "",
        "Review the low and medium cases first. For each case, confirm or correct the",
        "expected outcome, then set its `review` field in `cases.json` to `confirmed`",
        "or `corrected`.",
        "",
    ]
    for level in CONFIDENCE:
        group = [case for case in cases if case["confidence"] == level]
        if not group:
            continue
        lines += [f"## {level.capitalize()} confidence ({len(group)})", ""]
        for case in group:
            lines += [
                f"### {case['reference']} — review: {case['review']}",
                "",
                f"> {case['original_address']}",
                "",
                f"- **Expected:** {describe(case['expected'])}",
            ]
            for alternative in case.get("also_acceptable", ()):
                lines.append(f"- **Also acceptable:** {describe(alternative)}")
            if case.get("must_not"):
                lines.append(f"- **Must not choose:** {', '.join(case['must_not'])}")
            if case.get("map_link"):
                lines.append(f"- **Map link supplied:** {case['map_link']}")
            lines.append(f"- **Why:** {case['rationale']}")
            if case.get("owner_note"):
                lines.append(f"- **Owner:** {case['owner_note']}")
            lines.append("")
    return "\n".join(lines).rstrip()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, help="private curated routing JSON")
    parser.add_argument("--sheet", action="store_true", help="rewrite review.md")
    args = parser.parse_args(argv)
    key = load_cases()
    errors = schema_errors(key)
    if args.reference:
        errors += reference_errors(key, args.reference)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    if args.sheet:
        (HERE / "review.md").write_text(render_sheet(key) + "\n", encoding="utf-8")
    checked = "schema and company reference" if args.reference else "schema only"
    print(f"{len(key['cases'])} cases pass ({checked})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

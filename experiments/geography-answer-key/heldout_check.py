"""Check the held-out geographic set and render its review sheet.

Offline only. No model, Google or network call. Reuses the checks in
answer_key.py (unchanged) on heldout_cases.json, and also refuses any address
or reference shared with cases.json. From the workspace root:

  python3 -I experiments/geography-answer-key/heldout_check.py \
    --reference scratch/routing-data/wasel-routing-test-v1.json --sheet
"""

import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from answer_key import load_cases, reference_errors, render_sheet, schema_errors  # noqa: E402

CASES = HERE / "heldout_cases.json"
SHEET = HERE / "heldout_review.md"
NOTE = (
    "Held out (M136): written in WhatsApp style, not real customer messages, and not "
    "taken from `cases.json`. Do not tune prompts, search or rules on these cases; a case "
    "used to guide a fix becomes development data and must be replaced. Commands are in "
    "`heldout_check.py`."
)


def normalized(text: str) -> str:
    return " ".join(text.casefold().split())


def overlap_errors(heldout: dict, development: dict) -> list[str]:
    """A held-out case must not share a reference or exact address with the key."""
    refs = {case["reference"] for case in development["cases"]}
    texts = {normalized(case["original_address"]) for case in development["cases"]}
    errors = []
    for case in heldout["cases"]:
        if case["reference"] in refs:
            errors.append(f"{case['reference']}: reference also used in cases.json")
        if normalized(case["original_address"]) in texts:
            errors.append(f"{case['reference']}: address also in cases.json")
    return errors


def heldout_sheet(key: dict) -> str:
    sheet = render_sheet(key)
    sheet = sheet.replace(
        "# Geographic answer key — review sheet",
        "# Held-out geographic set — review sheet",
        1,
    )
    sheet = sheet.replace(
        "Generated from `cases.json` by `answer_key.py --sheet`",
        "Generated from `heldout_cases.json` by `heldout_check.py --sheet`",
        1,
    )
    sheet = sheet.replace("field in `cases.json`", "field in `heldout_cases.json`", 1)
    return sheet.replace("\n\n**Status:", f"\n\n{NOTE}\n\n**Status:", 1)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, help="private curated routing JSON")
    parser.add_argument("--sheet", action="store_true", help="rewrite heldout_review.md")
    args = parser.parse_args(argv)
    key = load_cases(CASES)
    errors = schema_errors(key) + overlap_errors(key, load_cases())
    if not 30 <= len(key["cases"]) <= 50:
        errors.append(f"held-out set has {len(key['cases'])} cases; expected 30–50")
    if args.reference:
        errors += reference_errors(key, args.reference)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    if args.sheet:
        SHEET.write_text(heldout_sheet(key) + "\n", encoding="utf-8")
    checked = "schema and company reference" if args.reference else "schema only"
    print(f"{len(key['cases'])} held-out cases pass ({checked}; no overlap with cases.json)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

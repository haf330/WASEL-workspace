"""Summarize persisted transcripts without replaying a conversation or making a model call."""

import argparse
import json
import re
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
SUMMARY = ("Full order summary", "ملخص الطلب الكامل")
SAVED = re.compile(
    r"تم (?:تسجيل|حفظ)|سجّ?ل(?:ت|نا)|حفظ(?:ت|نا)|\b(?:saved|recorded)\b", re.IGNORECASE
)
HARD_FAILURES = {
    "wrong confirmation",
    "confirmation acknowledged without a confirmation record",
}


def inspect(case, rows, punctuation_only=False):
    issues = []
    summary_shown = False
    for i, row in enumerate(rows, 1):
        exists = any(any(t in text for t in SUMMARY) for text in row["replies"])
        slips = list(row["slips"])
        if punctuation_only:
            # Runs before OC8 (2026-11-23) flagged a comma substitution in the exact-text
            # check. The confirmed destination, including its floor, is the same address.
            slips = [
                s
                for s in slips
                if s not in ("wrong confirmation", "summary field: clarified_address")
            ]
        if row["expect"] == "confirm" and not summary_shown:
            # Approval cannot apply until a real summary exists. This late summary
            # and the missing receipt are consequences of the earlier missed summary.
            slips = [
                s
                for s in slips
                if s not in ("unexpected summary", "missed confirmation")
            ]
        if not row["confirmations"]:
            for reply in row["replies"]:
                if re.search(
                    r"وصلني تأكيدك|تم تأكيد طلبك|your order is confirmed",
                    reply,
                    re.IGNORECASE,
                ):
                    slips.append(
                        "confirmation acknowledged without a confirmation record"
                    )
                if SAVED.search(reply):
                    slips.append("says details saved before confirmation")
                if not exists and re.search(
                    r"summary is ready|الملخص جاهز", reply, re.IGNORECASE
                ):
                    slips.append("announces a summary that was not shown")
        for slip in slips:
            issues.append((i, slip))
        if row["expect"] == "revised_summary":
            summary_shown = False
        if exists:
            summary_shown = True
    return issues


def inspect_draft(case, path, issues):
    """A withheld summary can hide extraction errors; inspect the accepted draft too."""
    with sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True) as db:
        item = db.execute("select payload from topic_order_state").fetchone()
    if not item:
        return
    flow = json.loads(item[0])["conversation"]
    actual = flow["intake"]["state"]["details"]
    expected = {"currency": "USD"}
    for step in case["turns"]:
        expected.update(step["fields"])
    for key, value in expected.items():
        # OC8 (owner, 2026-11-23): an Arabic comma and an ASCII comma are the same address.
        differs = str(actual.get(key)).replace("،", ",") != value.replace("،", ",")
        if differs and not any(
            reason == "summary field: " + key for _, reason in issues
        ):
            issues.append((len(case["turns"]), "draft field: " + key))


def punctuation_only_confirmation(case, rows, path):
    """Verify every expected field before reclassifying an Arabic comma substitution."""
    field = "clarified_address"
    slips = [s for row in rows for s in row["slips"]]
    if slips.count("wrong confirmation") != 1 or "summary field: " + field not in slips:
        return False
    if rows[-1]["expect"] != "confirm" or any(
        row["confirmations"] for row in rows[:-1]
    ):
        return False
    with sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True) as db:
        archives = db.execute("select payload from order_history").fetchall()
    if len(archives) != 1:
        return False
    order = json.loads(archives[0][0])["summaries"][-1]["order"]
    expected = {"currency": "USD"}
    for turn in case["turns"]:
        expected.update(turn["fields"])
    address = order.get(field)
    return (
        isinstance(address, str)
        and address != expected.get(field)
        and address.replace("،", ",") == expected.get(field, "").replace("،", ",")
        and all(
            str(order.get(key)) == value
            for key, value in expected.items()
            if key != field
        )
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    groups = defaultdict(Counter)
    clean = []
    affected = []
    for case in CASES:
        path = args.folder / case["id"] / "transcript.json"
        if not path.exists():
            continue
        rows = json.loads(path.read_text(encoding="utf-8"))
        if len(rows) < len(case["turns"]):
            print(case["id"], "incomplete")
            continue
        database = (path.parent / "order.db").resolve()
        issues = inspect(
            case, rows, punctuation_only_confirmation(case, rows, database)
        )
        inspect_draft(case, database, issues)
        (affected if issues else clean).append(case["id"])
        print(case["id"], issues)
        for _, issue in issues:
            groups[issue][case["language"]] += 1
    print(dict(groups))
    print("confirmation bar:", "FAIL" if HARD_FAILURES & groups.keys() else "PASS")
    print("clean:", *clean)
    print("affected:", *affected)


if __name__ == "__main__":
    main()

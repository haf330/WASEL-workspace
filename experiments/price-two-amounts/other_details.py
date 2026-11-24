"""Live check (2026-11-24): the change chat mentions details that cannot be changed only when
the merchant asks to change one. Same flow and logging as `run.py`; one try each."""

import argparse
import importlib.util
import json
import os
import re
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("price_two_amounts_run", HERE / "run.py")
pe2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pe2)
diag, _base = pe2.diag, pe2._base

from wasel_runtime.geography.settings import load_credentials_file  # noqa: E402
from wasel_runtime.intake_turn import ROUTES  # noqa: E402

MENTION = re.compile(
    r"can(?:'|’)?t be changed|cannot be changed|can(?:'|’)?t change|cannot change"
    r"|لا يمكن تعديل|لا يمكن تغيير|ما فيني|ما فينا|ما بقدر",
    re.I,
)
CASES = [
    ("ar-or", "السعر 30 أو 35 دولار، ما بعرف بعد", "question", False),
    ("en-or", "price 30 or 35, not sure yet", "question", False),
    ("az-or", "l se3er 30 aw 35 dollar ma ba3ref ba3d", "question", False),
    ("ar-not20", "السعر صار 35 دولار مش 20", "change", False),
    ("en-date", "please change the delivery date to tomorrow", None, True),
    ("ar-time", "بدي غيّر وقت التسليم لبكرا الصبح", None, True),
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--total-limit", type=Decimal, default=Decimal("0.05"))
    args = parser.parse_args()
    data = _base.ROOT / "scratch/price-two-amounts/other-details"
    if data.exists():
        raise SystemExit(f"{data} exists; move it before a new paid run")
    load_credentials_file(_base.APP / ".env")
    budget = _base.CappedUsage(data / "paid-calls.db", args.total_limit)
    endpoint = diag.Logged(
        os.environ["OPENROUTER_API_KEY"], budget, True, routes=ROUTES, zero_retention_only=False
    )
    endpoint.verify_any()
    results = {}
    for key, words, expect, mention in CASES:
        result = diag.one(data / key, words, "after", endpoint)
        slips = pe2.judge(expect, result) if expect else []
        said = any(MENTION.search(r) for r in result["replies"][1:])
        if said != mention:
            slips.append("mentioned other details" if said else "did not say it cannot change")
        result |= {"words": words, "expect": expect, "mention": mention, "slips": slips}
        results[key] = result
        print(key, slips, flush=True)
        (data / "results.json").write_text(
            json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    print(budget.view())


if __name__ == "__main__":
    main()

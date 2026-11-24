"""PE2 live check (2026-11-24): two amounts in one price clause are the model's to read.

Eight invented change chats, real order model, simulated company: "35 not 20" in Arabic,
English and Arabizi should change the price to 35; genuinely unclear wordings should get a
question and no summary; a two-currency price stays held by code and gets a question. Each
chat confirms an order with the free scripted chat, then the change chat shows it and the
merchant types one price message. Reuses `experiments/order-being-sent/diagnose.py`, which
logs every model call.
"""

import argparse
import importlib.util
import json
import os
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location(
    "being_sent_diagnose", HERE.parent / "order-being-sent/diagnose.py"
)
diag = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(diag)
_base = diag._base

from wasel_runtime.geography.settings import load_credentials_file  # noqa: E402
from wasel_runtime.intake_turn import ROUTES  # noqa: E402

CASES = [
    ("ar-not20", "السعر صار 35 دولار مش 20", "change"),
    ("en-not20", "price 35 dollars, not 20", "change"),
    ("az-not20", "l se3er sar 35 dollar mish 20", "change"),
    ("en-not20-plain", "the price is 35 now not 20", "change"),
    ("ar-or", "السعر 30 أو 35 دولار، ما بعرف بعد", "question"),
    ("en-or", "price 30 or 35, not sure yet", "question"),
    ("az-or", "l se3er 30 aw 35 dollar ma ba3ref ba3d", "question"),
    ("en-two-currencies", "price 35 USD not 3000000 LBP", "question"),
]


def judge(expect, result):
    replies = result["replies"]
    changes = [r for r in replies if r.startswith(diag.run.CHANGES)]
    summary = any(t in r for t in diag.run.TITLES for r in replies)
    if expect == "change":
        if not changes or "35 USD" not in changes[-1] or not summary:
            return ["no change to 35 USD"]
        return []
    found = []
    if changes or summary:
        found.append("changed instead of asking")
    if not replies or not any(q in replies[-1] for q in ("?", "؟")):
        found.append("no question")
    return found


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--total-limit", type=Decimal, default=Decimal("0.05"))
    args = parser.parse_args()
    data = _base.ROOT / "scratch/price-two-amounts/live"
    if data.exists():
        raise SystemExit(f"{data} exists; move it before a new paid run")
    load_credentials_file(_base.APP / ".env")
    budget = _base.CappedUsage(data / "paid-calls.db", args.total_limit)
    endpoint = diag.Logged(
        os.environ["OPENROUTER_API_KEY"], budget, True, routes=ROUTES, zero_retention_only=False
    )
    endpoint.verify_any()
    results = {}
    for key, words, expect in CASES:
        result = diag.one(data / key, words, "after", endpoint)
        result |= {"words": words, "expect": expect, "slips": judge(expect, result)}
        results[key] = result
        print(key, expect, result["slips"], flush=True)
        (data / "results.json").write_text(
            json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    print(budget.view())


if __name__ == "__main__":
    main()

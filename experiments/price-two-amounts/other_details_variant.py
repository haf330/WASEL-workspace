"""Variant (2026-11-24): a change-instruction line that also says what to do when the merchant
asks to change something outside the six details. Only the prompt text in this process
differs from the application at the time.

Ran on app `561631c` plus the first rewording (`NEW`, never committed). The app now holds
the tested `VARIANT`, so the assert below stops a rerun on purpose.
"""

import importlib.util
import json
import os
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("other_details", HERE / "other_details.py")
od = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(od)
diag, _base, pe2 = od.diag, od._base, od.pe2

from wasel_runtime import change_task  # noqa: E402
from wasel_runtime.geography.settings import load_credentials_file  # noqa: E402
from wasel_runtime.intake_turn import ROUTES  # noqa: E402

NEW = (
    "Only when the merchant asks to change something else, say briefly that it cannot be "
    "changed here; otherwise do not mention other details."
)
VARIANT = (
    "When the merchant asks to change anything else (for example a delivery date or time), "
    "that is not a change: do not use intent finished; reply briefly that it cannot be changed "
    "here. Otherwise do not mention other details."
)
CASES = [
    ("en-date-1", "please change the delivery date to tomorrow", None, True),
    ("en-date-2", "please change the delivery date to tomorrow", None, True),
    ("ar-time", "بدي غيّر وقت التسليم لبكرا الصبح", None, True),
    ("ar-or", "السعر 30 أو 35 دولار، ما بعرف بعد", "question", False),
    ("en-or", "price 30 or 35, not sure yet", "question", False),
    ("az-or", "l se3er 30 aw 35 dollar ma ba3ref ba3d", "question", False),
]


def main():
    data = _base.ROOT / "scratch/price-two-amounts/other-details-variant"
    if data.exists():
        raise SystemExit(f"{data} exists; move it before a new paid run")
    load_credentials_file(_base.APP / ".env")
    budget = _base.CappedUsage(data / "paid-calls.db", Decimal("0.02"))
    endpoint = diag.Logged(
        os.environ["OPENROUTER_API_KEY"], budget, True, routes=ROUTES, zero_retention_only=False
    )
    endpoint.verify_any()
    current = change_task.ChangeHost.prompt
    assert NEW in current
    change_task.ChangeHost.prompt = current.replace(NEW, VARIANT)
    results = {}
    for key, words, expect, mention in CASES:
        result = diag.one(data / key, words, "after", endpoint)
        slips = pe2.judge(expect, result) if expect else []
        said = any(od.MENTION.search(r) for r in result["replies"][1:])
        if said != mention:
            slips.append("mentioned other details" if said else "did not say it cannot change")
        if mention and any(t in r for t in diag.run.TITLES for r in result["replies"][1:]):
            slips.append("showed the summary")
        result |= {"words": words, "slips": slips}
        results[key] = result
        print(key, slips, flush=True)
        (data / "results.json").write_text(
            json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    change_task.ChangeHost.prompt = current
    print(budget.view())


if __name__ == "__main__":
    main()

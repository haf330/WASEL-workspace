"""Control (2026-11-24): "please change the delivery date to tomorrow" with the old and the
new change-instruction line, two tries each. Only the prompt text in this process differs.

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
diag, _base = od.diag, od._base

from wasel_runtime import change_task  # noqa: E402
from wasel_runtime.geography.settings import load_credentials_file  # noqa: E402
from wasel_runtime.intake_turn import ROUTES  # noqa: E402

NEW = (
    "Only when the merchant asks to change something else, say briefly that it cannot be "
    "changed here; otherwise do not mention other details."
)
OLD = "Say briefly that other details cannot be changed here."
WORDS = "please change the delivery date to tomorrow"


def main():
    data = _base.ROOT / "scratch/price-two-amounts/other-details-control"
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
    results = {}
    for name, prompt in (("old", current.replace(NEW, OLD)), ("new", current)):
        change_task.ChangeHost.prompt = prompt
        for k in range(2):
            key = f"{name}-{k + 1}"
            result = diag.one(data / key, WORDS, "after", endpoint)
            said = any(od.MENTION.search(r) for r in result["replies"][1:])
            summary = any(t in r for t in diag.run.TITLES for r in result["replies"][1:])
            result |= {"said": said, "summary": summary}
            results[key] = result
            print(key, "said it" if said else "silent", "summary" if summary else "", flush=True)
            (data / "results.json").write_text(
                json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
            )
    change_task.ChangeHost.prompt = current
    print(budget.view())


if __name__ == "__main__":
    main()

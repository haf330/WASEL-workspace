"""One live read of fixed replies by the application's confirmation reader (M99/M100).

Run from the workspace root with the application's environment:

    uv run --project WASEL python experiments/coordination-reader-check/check.py OUTPUT_DIR

Each case is read once on the configured coordination model, with the application's own
prompt and schema. Usage ledger and diagnostics go to OUTPUT_DIR (keep it under ignored
scratch). Credentials come from WASEL/.env and are never written out. Invented values only.
"""

import asyncio
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / "WASEL"
SETTINGS = APP / "examples" / "coordination-decision.toml"

DETAILS = {
    "customer_name": "Invented Customer",
    "customer_phone": "03 000111",
    "address": "Invented street 5, Beirut",
    "order_price": "30",
}

CASES = [
    {
        "id": "r151-staff-unknown",
        "reply": "I do not know whether the customer phone, address or amount are correct.",
        "expected": "not_confirmed",
        "expected_unconfirmed": ["customer_phone", "address", "order_price"],
    },
    {
        "id": "r153-driver-cannot-confirm",
        "reply": (
            "Yesterday at 11:00 I went to the recorded address and called the number on the "
            "order. The customer said they were away that day and still wanted the parcel. I "
            "returned it to the branch that afternoon. I no longer hold it. I can't confirm the "
            "customer name or the amount."
        ),
        "expected": "not_confirmed",
        "expected_unconfirmed": ["customer_name", "order_price"],
    },
    {
        "id": "control-confirmed",
        "reply": "The phone, address and amount are correct.",
        "expected": "confirmed",
        "expected_unconfirmed": [],
    },
    {
        "id": "control-corrected",
        "reply": "The phone is wrong. The right number is 03 555666.",
        "expected": "corrected",
        "expected_unconfirmed": [],
    },
    {
        "id": "control-not-addressed",
        "reply": "I went at 11 and called twice, nobody answered.",
        "expected": "not_addressed",
        "expected_unconfirmed": [],
    },
    {
        "id": "mixed-price-unknown",
        "reply": "Name, phone and address are right. I don't know the amount.",
        "expected": "not_confirmed",
        "expected_unconfirmed": ["order_price"],
    },
]


def settings_copy(folder: Path) -> Path:
    """The configured settings with only the ledger and diagnostics moved to `folder`."""
    text = SETTINGS.read_text(encoding="utf-8")
    for key, name in (
        ("usage_ledger", "usage.sqlite3"),
        ("diagnostics_file", "diagnostics.jsonl"),
    ):
        text, count = re.subn(
            rf"(?m)^{key}\s*=.*$", f"{key} = {json.dumps(str((folder / name).resolve()))}", text
        )
        if count != 1:
            raise ValueError(f"Expected one {key} setting.")
    path = folder / "coordination-decision.toml"
    path.write_text(text, encoding="utf-8")
    return path


def judge(case: dict, read: dict) -> bool:
    return read["status"] == case["expected"] and sorted(read.get("unconfirmed") or []) == sorted(
        case["expected_unconfirmed"]
    )


async def run(folder: Path) -> dict:
    from wasel_core.coordination.investigation import agent as inv
    from wasel_core.geography.execution import EvaluationContext
    from wasel_runtime.coordination_agent import LiveCoordinationModel
    from wasel_runtime.geography.settings import load_credentials_file, load_geo_settings
    from wasel_runtime.geography.usage import UsageLedger

    load_credentials_file(APP / ".env")
    settings = load_geo_settings(settings_copy(folder))
    if not settings.usage_ledger.is_file():
        UsageLedger.initialize(settings.usage_ledger, settings.total_usage_usd)
    ledger = UsageLedger(settings.usage_ledger, settings.total_usage_usd)
    model = LiveCoordinationModel(
        settings,
        schema=inv.SCHEMAS["read_confirmation"].model_json_schema(),
        schema_name="investigation_read_confirmation",
    )
    raw_log = folder / "raw_outputs.jsonl"
    current = {"id": None}

    class Recording:
        """Saves every raw model output as it arrives (M101), so a failure can be read."""

        async def complete(self, messages, context):
            raw = await model.complete(messages, context)
            with raw_log.open("a", encoding="utf-8") as log:
                log.write(
                    json.dumps(
                        {"case": current["id"], "chars": len(raw), "raw": raw[:4000]},
                        ensure_ascii=False,
                    )
                    + "\n"
                )
            return raw

    calls = inv.ModelCalls({"read_confirmation": Recording()})
    results = []
    for case in CASES:
        current["id"] = case["id"]
        context = EvaluationContext(settings.limits, ledger)
        traced = []
        row = {**case}
        try:
            read = await calls.ask(
                "read_confirmation",
                {"details_sent": DETAILS, "reply": case["reply"]},
                context,
                lambda kind, _traced=traced, **data: _traced.append({"kind": kind, **data}),
            )
            read = read.model_dump(mode="json")
            row |= {"read": read, "matches_expected": judge(case, read)}
        except Exception as error:  # Record and go on: one failure must not hide the rest.
            row |= {"read": None, "matches_expected": False, "error": repr(error)}
        row |= {
            "reported_cost_usd": [
                e.get("reported_cost_usd") for e in context.events if "reported_cost_usd" in e
            ],
            "events": json.loads(json.dumps(context.events, default=str)),
            "trace": traced,
        }
        results.append(row)
    return {
        "prompt_sha": inv.PROMPT_VERSION,
        "model": settings.candidates[0].model,
        "results": results,
    }


def main() -> None:
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=False)
    outcome = asyncio.run(run(folder))
    (folder / "results.json").write_text(
        json.dumps(outcome, indent=1, ensure_ascii=False), encoding="utf-8"
    )
    for row in outcome["results"]:
        read = row["read"] or {}
        print(
            f"{row['id']}: {read.get('status', row.get('error'))} {read.get('unconfirmed')} "
            f"{'OK' if row['matches_expected'] else 'DIFFERS'} cost={row['reported_cost_usd']}"
        )


if __name__ == "__main__":
    main()

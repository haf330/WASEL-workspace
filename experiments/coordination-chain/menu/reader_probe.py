"""Bounded reader-only probe. Import/run offline unless --live is explicitly supplied."""

import argparse
import asyncio
import hashlib
import json
import os
import subprocess
from copy import deepcopy
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace

import menu
from wasel_core.geography.execution import (
    DependencyFailure,
    EvaluationContext,
    GeographicLimits,
)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CASES = HERE / "reader_cases.json"
MAX_ATTEMPTS = 21
CAP_USD = Decimal("0.50")


class Snapshot(menu.MenuAgent):
    """Read-only literal trace adapter for the existing projection, without tools or a store."""

    def __init__(self, history):
        self.entries = [
            SimpleNamespace(
                data={
                    "thread_id": "invented-holder",
                    "role": "parcel_holder",
                    "holder_step": None,
                    "read": deepcopy(read),
                }
            )
            for read in history
        ]

    def _events(self, tools, kind):
        return self.entries if kind == "reply_read" else []


def load_cases():
    cases = json.loads(CASES.read_text(encoding="utf-8"))["cases"]
    if [case["id"] for case in cases] != [f"L{i}" for i in range(1, 8)]:
        raise ValueError("the bounded probe requires the seven fixed cases")
    return cases


def reader_input(case):
    snapshot = Snapshot(case["history"])
    source = snapshot._e8_source(None)
    e8 = next(item for item in menu.items_for("No Answer") if item["id"] == "E8")
    return {
        "from": "parcel_holder",
        "reply": case["reply"],
        "our_last_message_to_them": case["our_last_message_to_them"],
        "asked_points": deepcopy(case["asked_points"]),
        "items": [{"id": "E8", "fact": e8["fact"], "answer": "yes_no"}],
        "their_earlier_entries": [
            {"id": fact["id"], "said": fact["text"], "of": fact["of"]}
            for fact in snapshot._facts(None)
            if not fact["replaced_by"]
        ],
        "recorded_e8": {
            "value": source[1].get("value"),
            "entry_id": source[1].get("fact_id"),
        }
        if source
        else None,
    }


def inspect_result(case, result):
    """Structural evidence only. Free-text meaning needs the prewritten manual review."""
    read = result.model_dump(mode="json")
    expected = case["expected"]
    items = [item for item in read["items"] if item["id"] == "E8"]
    linked = []
    for item in items:
        index = item["said_index"]
        linked.append(
            read["said"][index]
            if index is not None and index < len(read["said"])
            else None
        )
    checks = {
        "only_offered_items": all(item["id"] == "E8" for item in read["items"]),
        "replacement_targets": sorted(read["replaces"]) == sorted(expected["targets"]),
        "e8_value": (not items and expected["may_omit_e8"])
        or (len(items) == 1 and items[0]["value"] in expected["values"]),
        "source_link": all(
            entry is not None and entry["of"] == "self" for entry in linked
        ),
        "asked_points": {p["id"]: p["answered"] for p in read["points"]}
        == {p["id"]: True for p in case["asked_points"]},
    }
    snapshot = Snapshot(case["history"])
    accepted = deepcopy(read)
    snapshot._accept_items(
        None,
        accepted,
        [item for item in menu.items_for("No Answer") if item["id"] == "E8"],
        "invented-holder",
        "parcel_holder",
        None,
    )
    snapshot.entries.append(
        SimpleNamespace(
            data={
                "thread_id": "invented-holder",
                "role": "parcel_holder",
                "holder_step": None,
                "read": accepted,
            }
        )
    )
    gate = snapshot._item_reads(None).get("E8")
    checks["effective_gate"] = gate == expected["gate"]
    return {
        "checks": checks,
        "selected_statements": linked,
        "accepted": accepted,
        "effective_e8": gate,
        "fact_history": snapshot._facts(None),
        "manual_criteria": expected["manual"],
        "manual_review": "pending",
    }


class RecordedReader:
    def __init__(self, model):
        self.model = model
        self.exchanges = []

    async def complete(self, messages, context):
        if len(self.exchanges) >= MAX_ATTEMPTS:
            raise DependencyFailure("reader_probe_call_limit")
        record = {"messages": deepcopy(messages)}
        self.exchanges.append(record)
        record["raw"] = await self.model.complete(messages, context)
        return record["raw"]


async def run_cases(model, allowance, output, metadata):
    recorder = RecordedReader(model)
    calls = menu.MenuCalls({"read_reply": recorder})  # no picker, writer or agent loop
    report = {"metadata": metadata, "cases": [], "status": "running"}
    for case in load_cases():
        context = EvaluationContext(
            GeographicLimits(
                model_attempts=3,
                model_retries=0,
                total_seconds=180,
                model_seconds=60,
            ),
            allowance,
        )
        row = {"id": case["id"], "input": reader_input(case)}
        before = len(recorder.exchanges)
        traces = []
        try:
            result = await calls.ask(
                "read_reply",
                row["input"],
                context,
                lambda kind, target=traces, **data: target.append(
                    {"kind": kind, **data}
                ),
            )
            row.update(
                result=result.model_dump(mode="json"),
                inspection=inspect_result(case, result),
            )
        except DependencyFailure as error:
            row["failure"] = error.code
            report["status"] = "stopped"
        row.update(
            exchanges=recorder.exchanges[before:],
            context_events=context.events,
            model_attempts=context.model_attempts,
            traces=traces,
        )
        report["cases"].append(row)
        report["reserved_upper_usd"] = str(allowance.reserved_usd)
        (output / "results.json").write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        print(
            f"{case['id']}: {'stopped' if 'failure' in row else 'read; manual review pending'}",
            flush=True,
        )
        if "failure" in row:
            break
    else:
        report["status"] = "complete"
    report["provider_attempts"] = sum(
        event.get("kind") == "http"
        for row in report["cases"]
        for event in row["context_events"]
    )
    report["reported_costs_usd"] = [
        event["reported_cost_usd"]
        for row in report["cases"]
        for event in row["context_events"]
        if event.get("kind") == "model"
    ]
    (output / "results.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return report


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--live",
        action="store_true",
        help="Explicitly authorize the seven-case live pass",
    )
    parser.add_argument("--settings", type=Path)
    parser.add_argument("--credentials", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    if not args.live:
        parser.error("No calls made. --live and isolated --output are required.")
    if args.settings is None or args.output is None:
        parser.error("--settings and --output are required")
    output = args.output.resolve()
    if not output.is_relative_to((ROOT / "scratch").resolve()):
        parser.error("--output must be a fresh directory inside workspace scratch/")
    from wasel_runtime.coordination_agent import LiveCoordinationModel
    from wasel_runtime.geography.settings import (
        load_credentials_file,
        load_geo_settings,
    )
    from wasel_runtime.geography.usage import UsageLedger

    settings = load_geo_settings(args.settings)
    if not settings.pricing_checked_at or not settings.provider_terms_checked:
        raise ValueError("configured pricing/provider checks required")
    if args.credentials:
        load_credentials_file(args.credentials)
    if not os.environ.get("OPENROUTER_API_KEY"):
        raise ValueError("missing_credentials")
    load_cases()
    output.mkdir(parents=True, exist_ok=False)
    ledger_path = output / "usage.sqlite3"
    UsageLedger.initialize(ledger_path, CAP_USD)
    ledger = UsageLedger(ledger_path, CAP_USD)
    metadata = {
        "started_utc": datetime.now(UTC).isoformat(),
        "workspace_ref": subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True
        ).strip(),
        "cases_sha256": digest(CASES),
        "probe_sha256": digest(Path(__file__)),
        "menu_sha256": digest(HERE / "menu.py"),
        "prompt_sha256": hashlib.sha256(menu.PROMPT["read_reply"].encode()).hexdigest(),
        "schema_sha256": hashlib.sha256(
            json.dumps(menu.MenuReplyRead.model_json_schema(), sort_keys=True).encode()
        ).hexdigest(),
        "endpoint": settings.candidates[0].model_dump(mode="json"),
        "pricing_checked_at_in_settings": settings.pricing_checked_at.isoformat(),
        "cap_usd": str(CAP_USD),
        "max_attempts": MAX_ATTEMPTS,
        "scope": "Seven invented English E8-only input slices; no actions or sending; manual semantics review required",
    }
    model = LiveCoordinationModel(
        settings,
        schema=menu.MenuReplyRead.model_json_schema(),
        schema_name="menu_read_reply",
    )
    result = asyncio.run(run_cases(model, ledger, output, metadata))
    return 0 if result["status"] == "complete" else 1


if __name__ == "__main__":
    raise SystemExit(main())

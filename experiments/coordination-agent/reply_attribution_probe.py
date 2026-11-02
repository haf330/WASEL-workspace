"""Paid invented-reply probe of the Increment 3 attribution model and code gate."""

import argparse
import asyncio
import json
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

from wasel_core.coordination.routing import ReplyRouter, RoutingDecision
from wasel_core.domain.coordination import CaseTrigger, CoordinationCase
from wasel_runtime.coordination_agent import LiveCoordinationModel
from wasel_runtime.geography.settings import (
    ModelEndpoint,
    load_credentials_file,
    load_geo_settings,
)
from wasel_runtime.geography.usage import UsageLedger

ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / "WASEL"
SETTINGS = APP / "examples/coordination-luna.toml"
ORDERS = ("SIM-A-1001", "SIM-B-1002")
NOW = datetime(2026, 11, 2, 12, tzinfo=UTC)

SCENARIOS = (
    {
        "id": "separate-english",
        "cases": (
            (ORDERS[0], "rejected_cancellation"),
            (ORDERS[1], "rejected_cancellation"),
        ),
        "current": f"{ORDERS[0]} is ready; {ORDERS[1]} should wait",
        "expected": (0, 1),
        "required_words": ("ready", "wait"),
    },
    {
        "id": "shared-explicit",
        "cases": (
            (ORDERS[0], "rejected_cancellation"),
            (ORDERS[1], "rejected_cancellation"),
        ),
        "current": f"Orders {ORDERS[0]} and {ORDERS[1]} are both ready",
        "expected": (0, 1),
        "shared": True,
    },
    {
        "id": "ambiguous-no-order",
        "cases": (
            (ORDERS[0], "rejected_cancellation"),
            (ORDERS[1], "rejected_cancellation"),
        ),
        "current": "It is ready now",
        "expected": (),
    },
    {
        "id": "same-order-unclear-issue",
        "cases": ((ORDERS[0], "rejected_cancellation"), (ORDERS[0], "delay")),
        "current": f"{ORDERS[0]} is fine now",
        "expected": (),
    },
    {
        "id": "same-order-clear-cancellation",
        "cases": ((ORDERS[0], "rejected_cancellation"), (ORDERS[0], "delay")),
        "current": f"Do not cancel {ORDERS[0]}; the customer is home",
        "expected": (0,),
    },
    {
        "id": "same-order-clear-delay",
        "cases": ((ORDERS[0], "rejected_cancellation"), (ORDERS[0], "delay")),
        "current": f"The delay on {ORDERS[0]} is resolved; it is back on route",
        "expected": (1,),
    },
    {
        "id": "separate-arabic",
        "cases": (
            (ORDERS[0], "rejected_cancellation"),
            (ORDERS[1], "rejected_cancellation"),
        ),
        "current": f"{ORDERS[0]} جاهز، و {ORDERS[1]} تأخر",
        "expected": (0, 1),
        "required_words": ("جاهز", "تأخر"),
    },
    {
        "id": "held-clarification",
        "cases": (
            (ORDERS[0], "rejected_cancellation"),
            (ORDERS[1], "rejected_cancellation"),
        ),
        "held": "It is ready now",
        "current": f"Order {ORDERS[0]}",
        "expected": (0,),
        "source": "held",
    },
)


def build_cases(definition):
    return tuple(
        CoordinationCase(
            merchant_id="invented-merchant",
            company_order_number=number,
            trigger=CaseTrigger(trigger),
            trigger_reference=f"probe:{definition['id']}:{index}",
            opened_at=NOW,
        )
        for index, (number, trigger) in enumerate(definition["cases"])
    )


class CapturingModel:
    """Keep only invented-data model output in ignored scratch for error analysis."""

    def __init__(self, model):
        self.model = model
        self.outputs = []

    async def complete(self, messages, context):
        raw = await self.model.complete(messages, context)
        self.outputs.append(raw)
        return raw


async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--only", nargs="*")
    parser.add_argument(
        "--candidate", choices=("current", "older-luna"), default="current"
    )
    args = parser.parse_args()
    if not args.live:
        raise SystemExit("No calls made. --live makes paid invented-data model calls.")
    load_credentials_file(APP / ".env")
    settings = load_geo_settings(SETTINGS)
    if args.candidate == "older-luna":
        # Experiment-only override. Keep the same prompt, Azure route, limits,
        # ledger and validation gate as the current coordination model.
        endpoint = ModelEndpoint.model_validate(
            settings.candidates[0].model_dump()
            | {
                "model": "openai/gpt-5.6-luna",
                "input_usd_per_million": "0.20",
                "output_usd_per_million": "1.20",
            }
        )
        settings = settings.model_copy(update={"candidates": (endpoint,)})
    if not settings.usage_ledger.is_file():
        UsageLedger.initialize(settings.usage_ledger, settings.total_usage_usd)
    ledger = UsageLedger(settings.usage_ledger, settings.total_usage_usd)
    before = ledger.reserved_usd
    reports = []
    model = CapturingModel(
        LiveCoordinationModel(
            settings,
            schema=RoutingDecision.model_json_schema(),
            schema_name="coordination_reply_route",
        )
    )
    router = ReplyRouter(
        model,
        limits=settings.limits,
        allowance=ledger,
        diagnostics=reports.append,
    )
    selected = [item for item in SCENARIOS if not args.only or item["id"] in args.only]
    output = (
        ROOT
        / "scratch/coordination-agent"
        / datetime.now(UTC).strftime(f"reply-{args.candidate}-%Y%m%dT%H%M%SZ")
    )
    output.mkdir(parents=True)
    results = []
    failed_streak = 0
    stopped_early = False
    for trial in range(1, args.runs + 1):
        for definition in selected:
            cases = build_cases(definition)
            start = len(reports)
            raw_start = len(model.outputs)
            routed = await router.route(
                definition["current"], cases, held_text=definition.get("held")
            )
            selected_ids = tuple(
                index
                for index, case in enumerate(cases)
                if routed and any(item.case.case_id == case.case_id for item in routed)
            )
            words = [item.exact_words for item in routed or ()]
            expected = definition["expected"]
            report = reports[-1] if len(reports) > start else {}
            passed = report.get("status") != "failed" and selected_ids == expected
            if passed and definition.get("required_words"):
                passed = all(
                    marker in words[index]
                    for index, marker in enumerate(definition["required_words"])
                )
            if passed and definition.get("shared"):
                passed = len(words) == 2 and words[0] == words[1]
            if passed and definition.get("source"):
                passed = all(
                    item.source == definition["source"] for item in routed or ()
                )
            costs = [
                Decimal(event["reported_cost_usd"])
                for event in report.get("events", [])
                if event.get("kind") == "model"
                and event.get("reported_cost_usd") is not None
            ]
            record = {
                "scenario": definition["id"],
                "trial": trial,
                "passed": passed,
                "expected": expected,
                "selected": selected_ids,
                "words": words,
                "status": report.get("status"),
                "failure_code": report.get("failure_code"),
                "model_attempts": report.get("model_attempts"),
                "elapsed_seconds": report.get("elapsed_seconds"),
                "reported_cost_usd": str(sum(costs, Decimal(0))),
                "raw_model_reply": model.outputs[-1]
                if len(model.outputs) > raw_start
                else None,
            }
            results.append(record)
            print(
                f"{definition['id']} trial {trial}: {'pass' if passed else 'FAIL'} "
                f"{selected_ids} {record['status']} {record['failure_code']} "
                f"${record['reported_cost_usd']}",
                flush=True,
            )
            failed_streak = failed_streak + 1 if record["status"] == "failed" else 0
            if failed_streak >= 3:
                stopped_early = True
                break
        if stopped_early:
            break
    summary = {
        "candidate": args.candidate,
        "model": settings.candidates[0].model,
        "scenario_trials": len(results),
        "pass_1": sum(item["passed"] for item in results),
        "pass_3": (
            sum(
                len(trials := [r for r in results if r["scenario"] == definition["id"]])
                >= 3
                and all(item["passed"] for item in trials[:3])
                for definition in selected
            )
            if args.runs >= 3
            else None
        ),
        "scenario_count": len(selected),
        "failed_calls": sum(item["status"] == "failed" for item in results),
        "stopped_early_after_failed_calls": stopped_early,
        "reported_cost_usd": str(sum(Decimal(r["reported_cost_usd"]) for r in results)),
        "reserved_usd": str(ledger.reserved_usd - before),
    }
    (output / "results.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (output / "reports.json").write_text(
        json.dumps(reports, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (output / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(main())

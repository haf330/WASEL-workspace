"""Score the application's reply router on the labelled set (R3 of M117/M118).

    uv run --project WASEL python experiments/coordination-router-set/run.py OUTPUT --offline
    uv run --project WASEL python experiments/coordination-router-set/run.py OUTPUT --samples 3

`--offline` uses scripted models that answer from the labels, to check the harness for free.
A live run needs APPROVED labels and the owner's go-ahead. It uses the live Decisions chooser
and the capped Luna span model exactly as `live_coordinator` builds them, with the usage
ledger and diagnostics in OUTPUT (keep it under ignored scratch). Every raw choice, its
probability and token use are saved, so the threshold and the Luna cap can be set from data.
"""

import argparse
import asyncio
import json
import re
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / "WASEL"
HERE = Path(__file__).resolve().parent
NOW = datetime(2026, 11, 15, 12, tzinfo=UTC)


def build(item):
    from wasel_core.domain.coordination import CaseTrigger, CoordinationCase

    cases, keys, conversations = [], {}, {}
    for key, spec in item["cases"].items():
        case = CoordinationCase(
            merchant_id="router-set-merchant",
            company_order_number=spec["order"],
            trigger=CaseTrigger(spec["issue"]),
            trigger_reference=f"router-set:{item['id']}:{key}",
            opened_at=NOW,
        )
        cases.append(case)
        keys[case.case_id] = key
        conversations[case.case_id] = spec["conversation"]
    return tuple(cases), keys, conversations


class Recording:
    """Keeps every raw chooser answer or span output for this run."""

    def __init__(self, inner, log):
        self.inner, self.log = inner, log

    async def judge(self, state, questions, context):
        yes = await self.inner.judge(state, questions, context)
        self.log.append({"kind": "judge", "yes": yes})
        return yes

    async def complete(self, messages, context):
        raw = await self.inner.complete(messages, context)
        self.log.append({"kind": "spans", "raw": raw})
        return raw


class ScriptedChooser:
    """Offline: a clear yes for the expected single case, no for the rest."""

    def __init__(self):
        self.expected = []

    async def judge(self, state, questions, context):
        cases = state["this_persons_open_cases"]
        target = self.expected[0] if len(self.expected) == 1 else None
        return {key: 0.95 if cases[key]["order_number"] == target else 0.02 for key in questions}


class ScriptedSpans:
    """Offline: returns the expected cases with the whole reply or each order's clause."""

    def __init__(self):
        self.answer = {"unclear": True, "spans": []}

    async def complete(self, messages, context):
        return json.dumps(self.answer)


def clause(reply, number):
    parts = [p.strip() for p in re.split(r";", reply)]
    return next((p for p in parts if number in p), reply)


def score(expected, attached):
    if not expected:
        return "correct_hold" if not attached else "wrong"
    if not attached:
        return "unnecessary_hold"
    if set(attached) - set(expected):
        return "wrong"
    return "correct" if set(attached) == set(expected) else "partial"


async def run(output, samples, offline, luna_only=False, cases_file="cases.json"):
    from wasel_core.coordination.routing import ReplyRouter, RoutingDecision
    from wasel_core.geography.execution import GeographicLimits

    spec = json.loads((HERE / cases_file).read_text(encoding="utf-8"))
    if not offline:
        assert spec["status"].startswith("APPROVED"), "Live runs need approved labels."
    if offline:

        class Allowance:
            def reserve(self, upper):
                pass

        allowance, limits = Allowance(), GeographicLimits()
        chooser, spans = ScriptedChooser(), ScriptedSpans()
    else:
        from wasel_runtime.coordination_agent import ROUTER_MAX_OUTPUT_TOKENS, LiveCoordinationModel
        from wasel_runtime.coordination_decisions import LiveDecisionsChooser
        from wasel_runtime.geography.settings import load_credentials_file, load_geo_settings
        from wasel_runtime.geography.usage import UsageLedger

        load_credentials_file(APP / ".env")
        text = (APP / "examples/coordination-decision.toml").read_text(encoding="utf-8")
        for key, name in (("usage_ledger", "usage.sqlite3"), ("diagnostics_file", "diag.jsonl")):
            text = re.sub(
                rf"(?m)^{key}\s*=.*$", f"{key} = {json.dumps(str((output / name).resolve()))}", text
            )
        (output / "settings.toml").write_text(text, encoding="utf-8")
        settings = load_geo_settings(output / "settings.toml")
        UsageLedger.initialize(settings.usage_ledger, settings.total_usage_usd)
        allowance, limits = (
            UsageLedger(settings.usage_ledger, settings.total_usage_usd),
            settings.limits,
        )
        router_settings = settings.model_copy(
            update={
                "candidates": tuple(
                    e.model_copy(
                        update={
                            "max_output_tokens": ROUTER_MAX_OUTPUT_TOKENS,
                            "reasoning_effort": "low",
                        }
                    )
                    for e in settings.candidates
                )
            }
        )
        chooser = LiveDecisionsChooser()
        spans = LiveCoordinationModel(
            router_settings,
            schema=RoutingDecision.model_json_schema(),
            schema_name="coordination_reply_route",
        )
    rows = []
    for item in spec["items"]:
        cases, keys, conversations = build(item)
        orders = {k: v["order"] for k, v in item["cases"].items()}
        for sample in range(1, samples + 1):
            log, reports = [], []
            if offline:
                chooser.expected = [orders[k] for k in item["expected"]]
                by_key = {keys[c.case_id]: c for c in cases}
                spans.answer = {
                    "unclear": not item["expected"],
                    "spans": [
                        {
                            "case_id": str(by_key[k].case_id),
                            "order_number": orders[k],
                            "exact_words": item.get("held") or clause(item["reply"], orders[k]),
                            "source": "held" if item.get("held") else "current",
                        }
                        for k in item["expected"]
                    ],
                }
            router = ReplyRouter(
                Recording(spans, log),
                chooser=None if luna_only else Recording(chooser, log),
                limits=limits,
                allowance=allowance,
                diagnostics=reports.append,
            )
            result = await router.route(
                item["reply"], cases, held_text=item.get("held"), conversations=conversations
            )
            attached = sorted(keys[r.case.case_id] for r in result or ())
            report = reports[-1] if reports else {}
            costs = [
                e.get("reported_cost_usd")
                for e in report.get("events", [])
                if e.get("kind") == "model" and e.get("reported_cost_usd") is not None
            ]
            tokens = [
                e.get("completion_tokens")
                for e in report.get("events", [])
                if e.get("kind") == "model"
            ]
            rows.append(
                {
                    "id": item["id"],
                    "sample": sample,
                    "expected": item["expected"],
                    "attached": attached,
                    "grade": score(item["expected"], attached),
                    "path": report.get("path"),
                    "status": report.get("status"),
                    "failure_code": report.get("failure_code"),
                    "raw": log,
                    "cost_usd": costs,
                    "completion_tokens": tokens,
                }
            )
            print(
                f"{item['id']} s{sample}: {rows[-1]['grade']} via {rows[-1]['path']} -> {attached}"
            )
    return rows


def summarize(rows):
    grades = {}
    for row in rows:
        grades[row["grade"]] = grades.get(row["grade"], 0) + 1
    should_attach = [r for r in rows if r["expected"]]
    attached = [r for r in rows if r["attached"]]
    choice_points = [
        {"id": r["id"], "yes": entry["yes"], "grade": r["grade"]}
        for r in rows
        for entry in r["raw"]
        if entry["kind"] == "judge"
    ]
    cost = sum(Decimal(str(c)) for r in rows for c in r["cost_usd"])
    span_tokens = [
        t for r in rows if r["path"] == "spans" for t in r["completion_tokens"] if t is not None
    ]
    return {
        "grades": grades,
        "wrong_attachments": grades.get("wrong", 0),
        "unnecessary_hold_rate": round(
            grades.get("unnecessary_hold", 0) / max(len(should_attach), 1), 3
        ),
        "coverage": round(len(attached) / max(len(rows), 1), 3),
        "choice_points": choice_points,
        "max_span_completion_tokens": max(span_tokens) if span_tokens else None,
        "reported_cost_usd": str(cost),
    }


def agreement(rows):
    """M117's rule: attach only when every sample of an item attached the same cases."""
    by_item = {}
    for row in rows:
        by_item.setdefault(row["id"], (row["expected"], []))[1].append(tuple(row["attached"]))
    grades = {}
    for expected, results in by_item.values():
        attached = list(results[0]) if len(set(results)) == 1 else []
        grade = score(expected, attached)
        grades[grade] = grades.get(grade, 0) + 1
    return grades


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--samples", type=int, default=3)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--luna-only", action="store_true", help="No Decisions call (M123).")
    parser.add_argument("--set", default="cases.json", help="Labelled set in this folder.")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    rows = asyncio.run(run(args.output, args.samples, args.offline, args.luna_only, args.set))
    summary = summarize(rows)
    summary["all_samples_agree"] = agreement(rows)
    (args.output / "results.json").write_text(
        json.dumps({"summary": summary, "rows": rows}, indent=1, ensure_ascii=False, default=str),
        encoding="utf-8",
    )
    print(json.dumps({k: v for k, v in summary.items() if k != "choice_points"}, indent=1))


if __name__ == "__main__":
    main()

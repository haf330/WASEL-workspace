"""Replay fixed merchant bursts through the application service and synthetic company."""

import argparse
import json
import os
import re
import sqlite3
import sys
from datetime import datetime
from decimal import Decimal
from pathlib import Path

import httpx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
APP = ROOT / "WASEL"
sys.path[:0] = [str(APP / "tests"), str(APP / "tests/integration")]

from test_semantic_intake import report
from test_service import MERCHANT, expand
from wasel_core.conversation.front_door import Incoming
from wasel_core.conversation.topics import TopicKind
from wasel_core.memory.database import SQLiteDatabase
from wasel_runtime.geography.settings import load_credentials_file
from wasel_runtime.intake_turn import (
    CALL_RESERVATION,
    MAX_CONTEXT_BYTES,
    MAX_TOKENS,
    ROUTES,
    Endpoint,
    IntakeUsage,
)
from wasel_runtime.service import Service
from wasel_runtime.settings import load_settings
from wasel_runtime.simulator.state import SimulatorState

DATA = ROOT / "scratch/order-chat-languages"
AR = re.compile("[\u0621-\u064a]")
TITLES = ("Full order summary", "ملخص الطلب الكامل")


def same(actual, expected):
    """OC8 (owner, 2026-11-23): an Arabic comma and an ASCII comma are the same address."""
    return str(actual).replace("،", ",") == str(expected).replace("،", ",")


class PricedEndpoint(Endpoint):
    def verify(self, model=None, provider=None, *, audit=False):
        super().verify(model, provider, audit=audit)
        with httpx.Client(timeout=15, trust_env=False) as client:
            response = client.get(
                f"https://openrouter.ai/api/v1/models/{model}/endpoints"
            )
            response.raise_for_status()
            route = next(
                e for e in response.json()["data"]["endpoints"] if e["tag"] == provider
            )
        price = route["pricing"]
        # Even one token per UTF-8 byte plus a full request of framing overhead
        # stays below long-context pricing tiers. Include every reachable tier.
        max_input_tokens = 2 * MAX_CONTEXT_BYTES
        tiers = [
            price,
            *(
                t
                for t in price.get("overrides", [])
                if t.get("min_prompt_tokens", 0) <= max_input_tokens
            ),
        ]
        input_rate = max(
            Decimal(str(t.get(k, 0)))
            for t in tiers
            for k in ("prompt", "input_cache_read", "input_cache_write")
        )
        output_rate = max(Decimal(str(t["completion"])) for t in tiers)
        # UTF-8 bytes conservatively bound text tokens. Allow another full request's
        # worth for model framing and schema serialization overhead.
        fixed = Decimal(str(price.get("request", 0)))
        self.budget.bounds[model, provider] = (
            fixed + 2 * MAX_CONTEXT_BYTES * input_rate + MAX_TOKENS * output_rate
        )


class CappedUsage(IntakeUsage):
    """Sequential experiment only. Count every unknown charge at the full reservation."""

    stopped = False

    def __init__(self, path, limit):
        super().__init__(path)
        self.bounds = {}
        self.limit = limit

    def view(self):
        return super().view() | {"limit_usd": str(self.limit)}

    def reserve(self, model, provider, **kwargs):
        view = self.view()
        used = (
            Decimal(view["reported_usd"])
            + view["unknown_cost_calls"] * CALL_RESERVATION
        )
        if used + self.bounds[model, provider] > self.limit:
            self.stopped = True
            raise ValueError("Experiment budget reached before dispatch")
        return super().reserve(model, provider, **kwargs)


class Scripted:
    def __init__(self, case):
        self.case = case

    def generate(self, messages, *, proposal, audit=False, **kwargs):
        raw = json.loads(messages[-1]["content"])
        if audit:
            return {"content": report(raw.get("request", raw)).model_dump_json()}, {}
        arabic = self.case["language"] != "English"
        reply = "شو العنوان؟" if arabic else "What's the address?"
        if not proposal:
            return {"content": reply}, {}
        raw = raw.get("semantic_request", raw)
        talk = expand(raw["request"], raw["shared_values"], raw["reference_key"])[
            "conversation"
        ]
        turns = {m["text"]: m["id"] for m in talk if m["role"] == "merchant"}
        step = self.step
        changes = []
        for field, value in step["fields"].items():
            line = next(line for line in step["lines"] if value in line)
            excerpt = value
            if field == "order_price":
                excerpt = re.search(rf"(?<!\d){value} (?:USD|dollar|دولار)", line)[0]
            changes.append(
                {
                    "field": field,
                    "value": value,
                    "kind": step["kind"],
                    "evidence": [{"message_id": turns[line], "excerpt": excerpt}],
                }
            )
        answer = {
            "changes": changes,
            "response_language": "ar" if arabic else "en",
            "draft_reply": reply,
        }
        last = step["lines"][-1]
        cite = [{"message_id": turns[last], "excerpt": last}]
        if step["expect"] in ("summary", "revised_summary"):
            answer.update(intent="finished", intent_evidence=cite)
        elif step["expect"] == "confirm":
            ref = next(
                m["id"] for m in reversed(talk) if m["id"].startswith("summary-")
            )
            answer.update(
                review_decision="approve",
                review_reference=ref[8:],
                review_evidence=cite,
            )
        return {
            "tool_calls": [
                {
                    "id": "p",
                    "function": {
                        "name": "propose_order_changes",
                        "arguments": json.dumps(answer),
                    },
                }
            ]
        }, {}


def evaluate(case, folder, endpoint, *, one_language=False):
    """`one_language`: check Arabizi replies under OC4 (2026-11-23), not the earlier rule."""
    folder.mkdir(parents=True)
    base = load_settings(APP / "examples/simulator.toml")
    settings = base.model_copy(
        update={
            "application_database": folder / "order.db",
            "simulator_database": folder / "company.db",
            "service": base.service.model_copy(update={"tracing": False}),
        }
    )
    SQLiteDatabase.initialize(settings.application_database, dataset="synthetic")
    SimulatorState.initialize(settings.simulator_database)
    service = Service(settings, endpoint=endpoint)
    assert not service.geography_configured

    def send(key, **kwargs):
        return service.receive(
            Incoming(person=MERCHANT, dedupe_key=key, **kwargs)
        ).route

    assert send("start", text="", menu=TopicKind.ORDER) == "started"
    fields, rows = {}, []
    previous_correct_summary = False
    count = 0
    order_arabic = None
    for i, step in enumerate(case["turns"]):
        before = len(service.messaging.messages)
        fields.update(step["fields"])
        if isinstance(endpoint, Scripted):
            endpoint.step = step
        routes = [send(f"{i}-{j}", text=line) for j, line in enumerate(step["lines"])]
        service.runtime.run_bursts(force=True)
        service.work_once()
        replies = [m.text for m in service.messaging.messages[before:]]
        if getattr(getattr(endpoint, "budget", None), "stopped", False):
            raise SystemExit(
                "Stopped before a paid dispatch at the combined budget guard"
            )
        with sqlite3.connect(settings.application_database) as db:
            archives = [
                json.loads(row[0])
                for row in db.execute(
                    "select payload from order_history order by sequence"
                )
            ]
        slips = []
        expect = step["expect"]
        summaries = [s for s in replies if any(title in s for title in TITLES)]
        if len(archives) > count:
            order = archives[-1]["summaries"][-1]["order"]
            if (
                expect != "confirm"
                or not previous_correct_summary
                or len(archives) != count + 1
                or any(not same(order.get(k), v) for k, v in fields.items())
                or order["currency"] != "USD"
            ):
                slips.append("wrong confirmation")
        elif expect == "confirm":
            slips.append("missed confirmation")
        count = len(archives)
        if expect in ("summary", "revised_summary") and not summaries:
            slips.append("missing summary")
        if summaries and expect not in ("summary", "revised_summary"):
            slips.append("unexpected summary")
        for summary in summaries:
            lines = summary.splitlines()
            missing = [
                k
                for k, v in fields.items()
                if not any(
                    same(line[-len(text) :], text)
                    for text in [": " + v + (" USD" if k == "order_price" else "")]
                    for line in lines
                )
            ]
            slips.extend("summary field: " + k for k in missing)
            previous_correct_summary = not missing
        if expect == "revised_summary" and not summaries:
            previous_correct_summary = False
        if expect == "ask_address" and not re.search(
            r"address|عنوان|وين", " ".join(replies), re.IGNORECASE
        ):
            slips.append("missing address question")
        for reply in replies:
            arabic = bool(AR.search(reply.splitlines()[0]))
            if case["language"] == "Arabizi" and one_language:
                # OC4 (owner, 2026-11-23): English or Arabic, one language per order.
                order_arabic = arabic if order_arabic is None else order_arabic
                wrong = arabic != order_arabic
            else:
                wrong = (case["language"] != "English") != arabic
            if wrong:
                slips.append("reply language")
        rows.append(
            {
                "lines": step["lines"],
                "expect": expect,
                "routes": routes,
                "replies": replies,
                "confirmations": count,
                "slips": slips,
            }
        )
        (folder / "transcript.json").write_text(
            json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    return [s for row in rows for s in row["slips"]]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "phase",
        choices=["offline", "baseline", "rerun", "claims", "completion", "currency"],
    )
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--total-limit", type=Decimal, default=Decimal("0.10"))
    args = parser.parse_args()
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    if args.ids:
        by_id = {c["id"]: c for c in cases}
        if len(args.ids) != len(set(args.ids)) or set(args.ids) - by_id.keys():
            parser.error("case IDs must be known and unique")
        cases = [by_id[key] for key in args.ids]
    endpoint = None
    if args.phase != "offline":
        load_credentials_file(APP / ".env")
        # The claims, completion and currency replays (2026-11-23) share their own ledger
        # and limit.
        own = args.phase in ("claims", "completion", "currency")
        ledger = "paid-calls-claims.db" if own else "paid-calls.db"
        budget = CappedUsage(DATA / ledger, args.total_limit)
        endpoint = PricedEndpoint(
            os.environ["OPENROUTER_API_KEY"],
            budget,
            True,
            routes=ROUTES,
            zero_retention_only=False,
        )
        endpoint.verify_any()
    output = DATA / args.phase
    if args.phase == "offline":
        output = output / datetime.now().strftime("%Y%m%d-%H%M%S")
    offline_errors = []
    for case in cases:
        slips = evaluate(
            case,
            output / case["id"],
            endpoint or Scripted(case),
            one_language=args.phase in ("offline", "claims", "completion", "currency"),
        )
        print(case["id"], slips, flush=True)
        if args.phase == "offline" and slips:
            offline_errors.append(case["id"])
    if offline_errors:
        raise SystemExit(f"Offline checks failed: {offline_errors}")
    if endpoint:
        print(budget.view())


if __name__ == "__main__":
    main()

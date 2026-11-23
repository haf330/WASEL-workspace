"""Replay 15 fresh merchant chats, never used for tuning, through the order service.

Same approach as `experiments/order-chat-languages/run.py` (its budget guard and priced
endpoint are reused unchanged); these chats add Lebanese phone numbers, LBP prices, prices
with no currency, typos and corrections after the summary.
"""

import argparse
import importlib.util
import json
import os
import re
import sqlite3
from datetime import datetime
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location(
    "order_chat_languages_run", HERE.parent / "order-chat-languages/run.py"
)
_base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_base)

from test_semantic_intake import report  # noqa: E402  (path set by the base runner)
from test_service import MERCHANT, expand  # noqa: E402
from wasel_core.conversation.front_door import Incoming  # noqa: E402
from wasel_core.conversation.topics import TopicKind  # noqa: E402
from wasel_core.memory.database import SQLiteDatabase  # noqa: E402
from wasel_runtime.geography.settings import load_credentials_file  # noqa: E402
from wasel_runtime.intake_turn import ROUTES  # noqa: E402
from wasel_runtime.service import Service  # noqa: E402
from wasel_runtime.settings import load_settings  # noqa: E402
from wasel_runtime.simulator.state import SimulatorState  # noqa: E402

APP = _base.APP
DATA = _base.ROOT / "scratch/order-chat-fresh"
AR, TITLES, same = _base.AR, _base.TITLES, _base.same


class Scripted:
    """Offline stand-in: proposes exactly the expected fields, quoting the merchant."""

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
            excerpt = step.get("quotes", {}).get(field, value)
            line = next(line for line in step["lines"] if excerpt in line)
            proposed = excerpt if field == "customer_phone" else value
            changes.append(
                {
                    "field": field,
                    "value": proposed,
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


def evaluate(case, folder, endpoint):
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
    currency = case["currency"]
    fields, rows = {}, []
    previous_correct_summary = False
    count = 0
    order_arabic = None
    for i, step in enumerate(case["turns"]):
        before = len(service.messaging.messages)
        fields.update({k: v for k, v in step["fields"].items() if k != "currency"})
        if isinstance(endpoint, Scripted):
            endpoint.step = step
        routes = [send(f"{i}-{j}", text=line) for j, line in enumerate(step["lines"])]
        service.runtime.run_bursts(force=True)
        service.work_once()
        replies = [m.text for m in service.messaging.messages[before:]]
        if getattr(getattr(endpoint, "budget", None), "stopped", False):
            raise SystemExit("Stopped before a paid dispatch at the combined budget guard")
        with sqlite3.connect(settings.application_database) as db:
            archives = [
                json.loads(row[0])
                for row in db.execute("select payload from order_history order by sequence")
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
                or order["currency"] != currency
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
                    for text in [": " + v + (" " + currency if k == "order_price" else "")]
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
            if case["language"] == "Arabizi":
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
    # replay-lira: OC9 (az-f2); replay-currency: OC10 (the three f3 chats).
    parser.add_argument("phase", choices=["offline", "live", "replay-lira", "replay-currency"])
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
        budget = _base.CappedUsage(DATA / "paid-calls.db", args.total_limit)
        endpoint = _base.PricedEndpoint(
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
    failed = []
    for case in cases:
        slips = evaluate(case, output / case["id"], endpoint or Scripted(case))
        print(case["id"], slips, flush=True)
        if args.phase == "offline" and slips:
            failed.append(case["id"])
    if failed:
        raise SystemExit(f"Offline checks failed: {failed}")
    if endpoint:
        print(budget.view())


if __name__ == "__main__":
    main()

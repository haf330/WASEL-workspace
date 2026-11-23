"""Replay seven invented order-change chats through the service (order changes, step 6).

Each chat first creates an order in the simulated company, then the merchant picks "Change an
order", picks the order and writes the change; the background worker sends it. Reuses the
budget guard and priced endpoint of `experiments/order-chat-languages/run.py` unchanged.
"""

import argparse
import asyncio
import importlib.util
import json
import os
import re
import sqlite3
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path
from uuid import uuid4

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
from wasel_core.domain.accounts import AccountContextRequest  # noqa: E402
from wasel_core.domain.cases import OrderConfirmation  # noqa: E402
from wasel_core.domain.creation import CompanyOrderCreationRequest  # noqa: E402
from wasel_core.domain.logistics import ParcelHolder  # noqa: E402
from wasel_core.domain.models import CanonicalOrderDraft  # noqa: E402
from wasel_core.domain.order_change import OpenOrdersRequest  # noqa: E402
from wasel_core.memory.database import SQLiteDatabase  # noqa: E402
from wasel_runtime.geography.settings import load_credentials_file  # noqa: E402
from wasel_runtime.intake_turn import ROUTES  # noqa: E402
from wasel_runtime.service import Service  # noqa: E402
from wasel_runtime.settings import load_settings  # noqa: E402
from wasel_runtime.simulator.company import SimulatedCompany  # noqa: E402
from wasel_runtime.simulator.state import SimulatorState  # noqa: E402

APP = _base.APP
DATA = _base.ROOT / "scratch/order-changes"
AR, TITLES = _base.AR, _base.TITLES
CHANGES = ("Changes to ", "التعديلات على طلب")  # "the order for …" since the wording fix
DONE = ("Done. ", "تم تعديل طلب")
DRIVER = ParcelHolder(kind="person", reference="synthetic:driver", display_name="Driver")


class Scripted:
    """Offline stand-in: proposes exactly the expected fields, quoting the merchant."""

    def __init__(self, case):
        self.case = case
        self.step = None

    def generate(self, messages, *, proposal, audit=False, **kwargs):
        raw = json.loads(messages[-1]["content"])
        if audit:
            return {"content": report(raw.get("request", raw)).model_dump_json()}, {}
        arabic = self.case["language"] != "English"
        if not proposal:
            return {"content": "تمام." if arabic else "Noted."}, {}
        checked = "completion_check" in raw
        if checked:
            raw = json.loads(messages[1]["content"])
        talk = expand(raw["request"], raw["shared_values"], raw["reference_key"])["conversation"]
        turns = {m["text"]: m["id"] for m in talk if m["role"] == "merchant"}
        step = self.step
        last = step["lines"][-1]
        cite = [{"message_id": turns[last], "excerpt": last}]
        changes = []
        for field, value in step["fields"].items():
            excerpt = step.get("quotes", {}).get(field, value)
            line = next(line for line in step["lines"] if excerpt in line)
            changes.append(
                {
                    "field": field,
                    "value": excerpt if field == "customer_phone" else value,
                    "kind": step["kind"],
                    "evidence": [{"message_id": turns[line], "excerpt": excerpt}],
                }
            )
        answer = {"changes": changes, "response_language": "ar" if arabic else "en"}
        if step["expect"] == "summary" or checked:
            answer.update(intent="finished", intent_evidence=cite)
        elif step["expect"] == "confirm":
            ref = next(m["id"] for m in reversed(talk) if m["id"].startswith("summary-"))
            answer.update(review_decision="approve", review_reference=ref[8:], review_evidence=cite)
        call = {"name": "propose_order_changes", "arguments": json.dumps(answer)}
        return {"tool_calls": [{"id": "p", "function": call}]}, {}


def seed(company, case):
    """The order as WASEL sent it earlier (invented data)."""
    account = asyncio.run(
        company.resolve_account_context(
            AccountContextRequest(
                actor_reference=MERCHANT.recipient_reference, source_channel="whatsapp"
            )
        )
    ).context
    given = case["order"]
    draft = CanonicalOrderDraft(
        merchant_id=account.merchant_id,
        created_by=account.actor_id,
        entry_mode=account.entry_mode,
        source_channel="whatsapp",
        customer_name=given["customer_name"],
        customer_phone=given["customer_phone"],
        original_address=given["address"],
        order_price=Decimal(given["price"]),
        currency="USD",
    )
    now = datetime.now(UTC)
    request = CompanyOrderCreationRequest(
        order=draft,
        account_context=account,
        confirmation=OrderConfirmation(
            confirmed_by=account.actor_id,
            confirmed_at=now,
            order_fingerprint=OrderConfirmation.fingerprint_for(draft),
            evidence_reference="synthetic:earlier-order",
        ),
        submission_reference=uuid4(),
        country_context="LB",
    )
    number = asyncio.run(company.create_order(request)).company_order_number
    if case.get("picked_up"):
        company.coordination.add_step(number, "New Order", holder=DRIVER)
        company.coordination.add_step(number, "Picked Up", holder=DRIVER)
    return account, number


def language_slips(case, replies, state):
    slips = []
    for reply in replies:
        first = reply.splitlines()[0]
        if first.startswith("Here is ") or first.startswith("Order change"):
            continue  # the shown order and the topic label are bilingual by design
        arabic = bool(AR.search(first))
        if case["language"] == "Arabizi":
            state["arabic"] = arabic if state.get("arabic") is None else state["arabic"]
            wrong = arabic != state["arabic"]
        else:
            wrong = (case["language"] != "English") != arabic
        if wrong:
            slips.append("reply language")
    return slips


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
    company = SimulatedCompany(settings)
    account, number = seed(company, case)
    service = Service(settings, endpoint=endpoint, company=company)
    n = 0

    def send(**kwargs):
        nonlocal n
        n += 1
        route = service.receive(Incoming(person=MERCHANT, dedupe_key=f"in-{n}", **kwargs)).route
        service.runtime.run_bursts(force=True)
        service.work_once()
        return route

    rows, slips, state = [], [], {}

    def record(lines, expect, before, found):
        replies = [m.text for m in service.messaging.messages[before:]]
        found.extend(language_slips(case, replies, state))
        rows.append({"lines": lines, "expect": expect, "replies": replies, "slips": found})
        (folder / "transcript.json").write_text(
            json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        slips.extend(found)
        return replies

    before = len(service.messaging.messages)
    send(text="", menu=TopicKind.CHANGE)
    record(["[menu: change]"], "list", before, [])
    for line in case.get("before_pick", []):
        before = len(service.messaging.messages)
        send(text=line)
        record([line], "pick_first", before, [])
    before = len(service.messaging.messages)
    send(text="1")
    replies = record(["1"], "picked", before, [])
    if case.get("picked_up") and not any("passed your request" in r for r in replies):
        slips.append("no staff hand-off")
    for step in case["turns"]:
        if isinstance(endpoint, Scripted):
            endpoint.step = step
        before = len(service.messaging.messages)
        for line in step["lines"]:
            send(text=line)
        replies = service.messaging.messages[before:]
        texts = [m.text for m in replies]
        found = []
        changes = [t for t in texts if any(t.startswith(c) for c in CHANGES)]
        summaries = [t for t in texts if any(title in t for title in TITLES)]
        if step["expect"] == "summary":
            if not changes:
                found.append("missing change lines")
            if not summaries:
                found.append("missing summary")
            for field, value in step["fields"].items():
                shown = value + (" USD" if field == "order_price" else "")
                if changes and shown not in changes[-1]:
                    found.append("change lines: " + field)
        elif step["expect"] == "confirm":
            if not any(d in t for d in DONE for t in texts):  # after the topic label
                found.append("no done message")
            if summaries:
                found.append("unexpected summary")
        record(step["lines"], step["expect"], before, found)
    listed = asyncio.run(company.list_open_orders(OpenOrdersRequest(account_context=account)))
    order = next(o for o in listed.orders if o.company_order_number == number).details
    for field, value in case["final"].items():
        actual = getattr(order, field)
        if str(actual) != value and not (field == "order_price" and actual == Decimal(value)):
            slips.append(f"company {field}: {actual}")
    if case.get("staff"):
        with sqlite3.connect(settings.application_database) as db:
            rows_ = db.execute("select status, merchant_words from change_requests").fetchall()
        if not any(
            s == case["staff"] and case["before_pick"][0] in w for s, w in rows_
        ):
            slips.append("no staff request")
    (folder / "transcript.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return slips


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["offline", "live"])
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--total-limit", type=Decimal, default=Decimal("0.10"))
    args = parser.parse_args()
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    if args.ids:
        by_id = {c["id"]: c for c in cases}
        if set(args.ids) - by_id.keys():
            parser.error("unknown case IDs")
        cases = [by_id[key] for key in args.ids]
    endpoint = None
    if args.phase == "live":
        load_credentials_file(APP / ".env")
        budget = _base.CappedUsage(DATA / "paid-calls.db", args.total_limit)
        endpoint = _base.PricedEndpoint(
            os.environ["OPENROUTER_API_KEY"], budget, True, routes=ROUTES,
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

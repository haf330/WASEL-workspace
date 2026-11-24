"""Live check of changes kept while an order is being sent (step 4 of
`latest/order_amendments_in_flight_plan_2026-11-24.md`).

Each chat confirms a new order through the service with the free scripted model of the
application tests, so the order is still being sent. The merchant picks "Change an order",
types her change and picks the order: the change is kept. Only then does the real order model
take over, and the background worker sends the order. Created: the change chat starts with
her kept words. Not created: one added line, nothing read. Reuses the budget guard and priced
endpoint of `experiments/order-chat-languages/run.py` unchanged.
"""

import argparse
import importlib.util
import json
import os
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location(
    "order_chat_languages_run", HERE.parent / "order-chat-languages/run.py"
)
_base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_base)

from test_service import DETAILS, MERCHANT, Model  # noqa: E402  (path set by the base runner)
from wasel_core.conversation.front_door import Incoming  # noqa: E402
from wasel_core.conversation.topics import TopicKind  # noqa: E402
from wasel_core.domain.accounts import AccountContextRequest  # noqa: E402
from wasel_core.domain.order_change import OpenOrdersRequest  # noqa: E402
from wasel_core.memory.database import SQLiteDatabase  # noqa: E402
from wasel_core.memory.submissions import SQLiteSubmissions  # noqa: E402
from wasel_core.submission import OrderSubmitter  # noqa: E402
from wasel_runtime.change_task import BEING_SENT, KEPT, NOT_CREATED  # noqa: E402
from wasel_runtime.geography.settings import load_credentials_file  # noqa: E402
from wasel_runtime.intake_turn import ROUTES  # noqa: E402
from wasel_runtime.service import Service  # noqa: E402
from wasel_runtime.settings import load_settings  # noqa: E402
from wasel_runtime.simulator.company import SimulatedCompany  # noqa: E402
from wasel_runtime.simulator.state import SimulatorState  # noqa: E402
from wasel_runtime.simulator.submission import PreparedSimulatorCreation  # noqa: E402

import asyncio  # noqa: E402

APP, AR, TITLES = _base.APP, _base.AR, _base.TITLES
DATA = _base.ROOT / "scratch/order-being-sent"
NAME = "Rana Khoury"  # the scripted order chat's customer
SHOWN = ("Here is the order for", "هذا طلب")
CHANGES = ("Changes to ", "التعديلات على طلب")
DONE = ("Done. ", "تم تعديل طلب")


def first(text):
    return text.split("\n\n")[0]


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
    service = Service(settings, endpoint=Model(), company=company)
    if case.get("scenario"):
        creation = PreparedSimulatorCreation(company.for_scenario(case["scenario"]))
        service.jobs.submitter = OrderSubmitter(SQLiteSubmissions(service.database), creation)
    n = 0

    def say(*texts, **fields):
        nonlocal n
        for text in texts:
            n += 1
            service.receive(Incoming(person=MERCHANT, text=text, dedupe_key=f"in-{n}", **fields))
        service.runtime.run_bursts(force=True)

    rows, slips = [], []

    def record(step, before, found=()):
        replies = [m.text for m in service.messaging.messages[before:]]
        rows.append({"step": step, "replies": replies, "slips": list(found)})
        slips.extend(found)
        (folder / "transcript.json").write_text(
            json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        return replies

    # 1. A new order confirmed with the scripted chat; the worker has not run.
    before = len(service.messaging.messages)
    say("", menu=TopicKind.ORDER)
    say(*(text for _, _, text, _ in DETAILS))
    say("That is all.")
    say("Yes")
    record("[scripted] new order confirmed, not yet sent", before)

    # 2. Change an order: the order is listed as being sent; her words, then the pick.
    before = len(service.messaging.messages)
    say("", menu=TopicKind.CHANGE)
    listed = record("[menu: change]", before)
    found = [] if any(BEING_SENT in r for r in listed) else ["not listed as being sent"]
    rows[-1]["slips"] = found
    slips.extend(found)
    before = len(service.messaging.messages)
    say(case["change"])
    record(case["change"], before)
    before = len(service.messaging.messages)
    say("1")
    replies = record("1", before)
    if not any(first(KEPT).format(name=NAME) in r for r in replies):
        slips.append("change not kept")

    # 3. The real model takes over; the worker sends the order and reports the result.
    if endpoint is not None:
        service.endpoint = endpoint
    calls_before = endpoint.budget.view()["calls"] if endpoint is not None else 0
    before = len(service.messaging.messages)
    service.work_once()
    replies = record("[worker: order result]", before)
    found = []
    if case["expect"] == "created":
        if not replies or "Order number: " not in replies[0]:
            found.append("no created result first")
        if not any(r.startswith(SHOWN) for r in replies):
            found.append("change chat did not start")
        changes = [r for r in replies if r.startswith(CHANGES)]
        if not changes:
            found.append("missing change lines")
        elif case["value"] not in changes[-1]:
            found.append(f"change lines lack {case['value']}")
        if not any(title in r for title in TITLES for r in replies):
            found.append("missing summary")
    else:
        if len(replies) != 2 or first(NOT_CREATED).format(name=NAME) not in replies[-1]:
            found.append("no not-created line after the result")
        if endpoint is not None and endpoint.budget.view()["calls"] != calls_before:
            found.append("model called for a not-created order")
        if service.memory.active(MERCHANT) is not None:
            found.append("change not closed")
    rows[-1]["slips"] = found
    slips.extend(found)

    # 4. Her yes sends the change.
    if case["expect"] == "created" and endpoint is not None and not found:
        before = len(service.messaging.messages)
        say(case["yes"])
        service.work_once()
        replies = record(case["yes"], before)
        if not any(d in r for d in DONE for r in replies):
            slips.append("no done message")
        account = asyncio.run(
            company.resolve_account_context(
                AccountContextRequest(
                    actor_reference=MERCHANT.recipient_reference, source_channel="whatsapp"
                )
            )
        ).context
        orders = asyncio.run(company.list_open_orders(OpenOrdersRequest(account_context=account)))
        price = next(o for o in orders.orders if o.details is not None).details.order_price
        if price != Decimal(case["value"].split()[0]):
            slips.append(f"company price: {price}")
    (folder / "transcript.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return slips


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["offline", "live"])
    parser.add_argument("--total-limit", type=Decimal, default=Decimal("0.10"))
    args = parser.parse_args()
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    endpoint = None
    output = DATA / args.phase
    if args.phase == "live":
        if output.exists():
            raise SystemExit(f"{output} exists; move it before a new paid run")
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
    else:
        from datetime import datetime

        output = output / datetime.now().strftime("%Y%m%d-%H%M%S")
    for case in cases:
        slips = evaluate(case, output / case["id"], endpoint)
        print(case["id"], slips, flush=True)
    if endpoint is not None:
        print(endpoint.budget.view())


if __name__ == "__main__":
    main()

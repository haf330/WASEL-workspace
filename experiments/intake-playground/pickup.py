"""Playground pickup (S3-3): the "Request pickup" button stands in for the company menu.

Simulated company and recording messaging only; no real branch is contacted. Each
request lists whatever the simulated company still reports awaiting pickup, even
orders from an earlier request (playground behaviour, owner P19; the real
repeat-request policy is open). Unconfirmed requests live only in server memory.
"""

import asyncio
from decimal import Decimal
from uuid import uuid4

from wasel_core.adapters.recording_messaging import RecordingMessagingAdapter
from wasel_core.domain.accounts import AccountContextRequest
from wasel_core.domain.pickup import PickupReadRequest
from wasel_core.memory.pickups import SQLitePickupRequests
from wasel_core.pickup.coordinator import PickupCoordinator
from wasel_runtime.settings import FilePolicy

from core import ROOT

ACTOR = "synthetic:merchant"
SETTINGS = ROOT / "WASEL/examples/pickup-luna.toml"


def live_factory(settings=SETTINGS):
    """Pickup conversations on the live model with their own ledger and diagnostics."""
    from wasel_runtime.pickup_conversation import live_conversation

    def create(coordinator, diagnostics):
        return live_conversation(coordinator, settings, diagnostics=diagnostics)

    return create


def turn_cost(report):
    costs = [
        event.get("reported_cost_usd")
        for event in report.get("events", [])
        if event.get("kind") == "model"
    ]
    known = [Decimal(cost) for cost in costs if cost is not None]
    return {
        "model_calls": len(costs),
        "reported_cost_usd": str(sum(known, Decimal(0))),
        "unknown_cost_calls": len(costs) - len(known),
    }


class PlaygroundPickup:
    def __init__(self, synthetic, conversation_for, *, unavailable=None):
        database, self.company = synthetic
        self.messaging = RecordingMessagingAdapter()
        self.coordinator = PickupCoordinator(
            self.company,
            SQLitePickupRequests(database),
            self.messaging,
            FilePolicy(self.company.settings).get_policy(),
        )
        self.conversation_for = conversation_for
        self.unavailable = unavailable or (
            None if conversation_for else "Pickup needs the live model (--live)."
        )

    def context(self):
        result = asyncio.run(
            self.company.resolve_account_context(
                AccountContextRequest(actor_reference=ACTOR, source_channel="whatsapp")
            )
        )
        if result.context is None:
            raise ValueError("synthetic merchant account is unavailable")
        return result.context

    def _require(self):
        if self.unavailable:
            raise ValueError(self.unavailable)

    def start(self, session):
        """A new request each time (P19); an unconfirmed earlier one is dropped unsent."""
        self._require()
        turns = []

        def diagnostics(report):
            turns.append(
                {
                    "action": report.get("action"),
                    "outcome": report.get("outcome"),
                    "status": report.get("status"),
                    "model_attempts": report.get("model_attempts"),
                    "output_corrections": report.get("output_corrections"),
                    "reserved_campaign_usd": report.get("reserved_campaign_usd"),
                }
                | turn_cost(report)
            )

        conversation = self.conversation_for(self.coordinator, diagnostics)
        reply = asyncio.run(conversation.start(self.context(), uuid4()))
        session.pickup = {
            "conversation": conversation,
            "transcript": [{"role": "agent", "text": reply.text}],
            "turns": turns,
            "request": reply.request,
            "shown": True,
        }

    def receive(self, session, text):
        pickup = getattr(session, "pickup", None)
        if not pickup or pickup["conversation"].status != "awaiting_confirmation":
            raise ValueError("No pickup request is waiting for the merchant.")
        reply = asyncio.run(pickup["conversation"].receive(text))
        pickup["transcript"] += [
            {"role": "merchant", "text": text},
            {"role": "agent", "text": reply.text},
        ]
        if reply.request is not None:
            pickup["request"] = reply.request

    def leave(self, session):
        if getattr(session, "pickup", None):
            session.pickup["shown"] = False

    def awaiting(self):
        result = asyncio.run(
            self.company.list_orders_awaiting_pickup(
                PickupReadRequest(account_context=self.context())
            )
        )
        return [order.company_order_number for order in result.orders]

    def add_website_order(self):
        """Test control: an order entered outside WASEL (company website)."""
        return self.company.state.add_portal_order(self.context().merchant_id)

    def mark_collected(self, number):
        """Test control: the simulated company reports this order collected."""
        if number not in self.awaiting():
            raise ValueError("Order is not awaiting pickup for this merchant.")
        self.company.state.set_pickup_status(number, "collected")

    def view(self, session):
        pickup = getattr(session, "pickup", None)
        request = pickup and pickup["request"]
        conversation = pickup and pickup["conversation"]
        return {
            "available": self.unavailable is None,
            "reason": self.unavailable,
            "shown": bool(pickup and pickup["shown"]),
            "status": conversation.status if conversation else None,
            "transcript": pickup["transcript"] if pickup else [],
            "notes": [
                {"kind": note.kind, "text": note.text}
                for note in (request.notes if request else conversation.notes if pickup else ())
            ],
            "request": None
            if request is None
            else {
                "pickup_reference": str(request.pickup_reference),
                "state": request.state,
                "hold_reason": request.hold_reason,
                "detail": request.detail,
                "orders": [order.company_order_number for order in request.orders],
                "confirmation": request.confirmation,
                "recipient": request.recipient.recipient_reference if request.recipient else None,
                "notice": request.message.text if request.message else None,
                "send_status": request.send_result.status if request.send_result else None,
            },
            "turns": pickup["turns"] if pickup else [],
            "awaiting_orders": self.awaiting(),
        }


def unavailable_view(reason):
    return {"available": False, "reason": reason, "shown": False, "awaiting_orders": []}

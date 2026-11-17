"""Playground front door (CR-4a): one merchant chat routed by the application's `FrontDoor`.

Order entry runs this playground's real intake turn (`App.turn`) and pickup its real pickup
conversation, both live only with `--live`. Coordination is SIMULATED here: a test control
injects an invented question through the merchant outbox; the real coordinator is covered by
the application's offline tests (CR-2). The application order task saves active order state
and real drafts, so they survive a restart with the same front-door directory. Invented data only.
"""

import asyncio
from datetime import UTC, datetime, timedelta
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4

from wasel_core.conversation.front_door import FrontDoor, Incoming
from wasel_core.conversation.outbox import MerchantOutbox
from wasel_core.conversation.topics import NewerMessage, TaskReply, TopicKind
from wasel_core.domain.messaging import MessageRecipient, TextMessage
from wasel_core.memory.database import SQLiteDatabase
from wasel_core.memory.topics import SQLiteTopicMemory
from wasel_runtime.front_door import FrontDoorRuntime
from wasel_runtime.order_task import OrderTask

MERCHANT = MessageRecipient(channel="whatsapp", recipient_reference="simulated:merchant")


class Clock:
    """Real time plus a test offset, so the draft timings can be tried without waiting."""

    def __init__(self):
        self.offset = timedelta()

    def __call__(self):
        return datetime.now(UTC) + self.offset


class Log:
    """The channel as the page shows it: everything WASEL sent, with its channel id."""

    def __init__(self):
        self.entries = []

    async def send_text(self, request: TextMessage):
        from wasel_core.adapters.recording_messaging import RecordingMessagingAdapter

        result = await RecordingMessagingAdapter().send_text(request)
        self.entries.append(
            {
                "who": "wasel",
                "text": request.text,
                "choices": [{"id": c.choice_id, "title": c.title} for c in request.choices],
                "reference": result.provider_reference,
            }
        )
        return result


class PickupTask:
    """The playground's real pickup conversation behind the front door."""

    def __init__(self, pickup):
        self.pickup, self.sessions, self.door = pickup, {}, None

    async def start(self, topic):
        holder = SimpleNamespace()
        self.sessions[topic.topic_id] = holder
        await asyncio.to_thread(self.pickup.start, holder)
        return TaskReply(texts=(holder.pickup["transcript"][0]["text"],))

    async def receive(self, topic, text):
        holder = self.sessions[topic.topic_id]
        if self.door is not None:
            # MB1 (B6): do not send the pickup request when the merchant wrote again.
            holder.pickup["conversation"].newer_message = lambda: self.door.newer(topic.person)
        try:
            await asyncio.to_thread(self.pickup.receive, holder, text)
        except NewerMessage:
            return TaskReply(superseded=True)
        status = holder.pickup["conversation"].status
        return TaskReply(
            texts=(holder.pickup["transcript"][-1]["text"],),
            finished=status != "awaiting_confirmation",
        )

    async def save_draft(self, topic):
        return "{}"  # the front door closes pickups instead of keeping them (CR7)

    async def resume(self, topic, draft):
        return TaskReply(
            texts=("Please choose Request pickup again from the menu.",), finished=True
        )


class SimulatedCoordination:
    """SIMULATED coordination for this page: invented questions, replies recorded only."""

    def __init__(self):
        self.open, self.replies, self.sent, self.restarts = [], [], set(), 0

    def has_open_cases(self, person):
        return bool(self.open)

    def owns_message(self, person, provider_reference):
        return provider_reference in self.sent

    def restart_silence(self, person):
        self.restarts += 1
        return 1

    async def receive(self, person, text, *, dedupe_key, reply_to, choice):
        self.replies.append({"text": text, "reply_to": reply_to, "choice": choice})
        return "recorded (simulated coordination)"


class FrontDoorHost:
    def __init__(self, app, directory: Path, *, upgrade=False, bursts=None):
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / "front-door.sqlite3"
        if not path.exists():
            SQLiteDatabase.initialize(path, dataset="synthetic")
        elif upgrade:
            SQLiteDatabase.upgrade(path, dataset="synthetic")
        self.memory = SQLiteTopicMemory(SQLiteDatabase(path, dataset="synthetic"))
        self.clock, self.log = Clock(), Log()
        self.coordination = SimulatedCoordination()
        self.outbox = MerchantOutbox(
            self.log,
            self.memory,
            self.clock,
            count_cases=lambda person: len(self.coordination.open),
        )
        # The old playground format carried no account envelope; it only ever used this
        # invented account. The application task binds it explicitly and rewrites on resume.
        from core import simulated_account

        account = simulated_account()
        handlers = {
            TopicKind.ORDER: OrderTask(
                lambda topic: app,
                self.memory,
                legacy_account=(account.merchant_id, account.actor_id),
            )
        }
        if getattr(app, "pickup", None) is not None:
            handlers[TopicKind.PICKUP] = PickupTask(app.pickup)
        self.door = FrontDoor(
            self.memory,
            self.log,
            handlers,
            self.coordination,
            self.clock,
            outbox=self.outbox,
            bursts=bursts,  # MB1: hold text and handle each burst together
        )
        if TopicKind.PICKUP in handlers:
            handlers[TopicKind.PICKUP].door = self.door
        self.runtime = FrontDoorRuntime(self.door)
        self.lock = self.runtime.lock
        self.routes = []

    def attach_results(self, jobs, synthetic):
        """OL1: background results go out through this front door; an unknown result is
        followed by one saved simulator lookup. Simulated company only."""
        from wasel_core.domain.accounts import AccountContextRequest
        from wasel_core.memory.reconciliations import SQLiteReconciliations
        from wasel_core.reconciliation import OrderReconciler

        database, company = synthetic

        async def reconcile(key):
            return await OrderReconciler(
                SQLiteReconciliations(database), company, company
            ).reconcile(
                key,
                AccountContextRequest(
                    actor_reference="synthetic:merchant",
                    source_channel="whatsapp",
                    merchant_id=key.merchant_id,
                ),
            )

        jobs.results, jobs.reconcile = self.runtime, reconcile

    def _run(self, event):
        routed = self.runtime.receive(event)
        self.routes.append(routed.route)
        return self.view()

    def message(self, text, reply_to=None):
        self.log.entries.append({"who": "merchant", "text": text, "reply_to": reply_to})
        return self._run(
            Incoming(person=MERCHANT, text=text, dedupe_key=str(uuid4()), reply_to=reply_to)
        )

    def menu(self, kind):
        self.log.entries.append({"who": "merchant", "text": f"[menu: {kind}]"})
        return self._run(
            Incoming(person=MERCHANT, text="", dedupe_key=str(uuid4()), menu=TopicKind(kind))
        )

    def tap(self, choice, title=""):
        self.log.entries.append({"who": "merchant", "text": f"[tap: {title or choice}]"})
        return self._run(
            Incoming(person=MERCHANT, text=title, dedupe_key=str(uuid4()), choice=choice)
        )

    def coordination_asks(self):
        """Test control: an invented coordination question for this merchant (simulated)."""
        number = f"SIM-{4001 + len(self.coordination.open)}"
        self.coordination.open.append(number)
        text = (
            "SIMULATED - no real delivery\n"
            f"Order {number} · Invented Customer — delivery delay\n"
            f"Order {number}: what has the customer told you about the delivery?"
        )
        result = asyncio.run(
            self.outbox.send_text(
                TextMessage(message_reference=uuid4(), recipient=MERCHANT, text=text)
            )
        )
        self.coordination.sent.add(result.provider_reference)
        self.routes.append("coordination_asked")
        return self.view()

    def settle(self):
        """Test control: handle held messages now instead of waiting (MB1)."""
        handled = self.runtime.run_bursts(force=True)
        self.routes.append(f"handled {handled} held bursts")
        return self.view()

    def advance(self, hours):
        """Test control: move the front door's clock and run the draft timings."""
        self.clock.offset += timedelta(hours=float(hours))
        handled = self.runtime.run_due()
        self.routes.append(f"advanced {hours} h, {handled} timed actions")
        return self.view()

    def view(self):
        active = self.memory.active(MERCHANT)
        drafts = self.memory.saved_drafts(MERCHANT)
        return {
            "entries": self.log.entries,
            "current_topic": active.kind if active else None,
            "drafts": [
                {"id": str(d.topic_id), "started": d.started_at.isoformat()} for d in drafts
            ],
            "held": len(self.memory.held(MERCHANT)),
            "waiting_messages": len(self.memory.pending(MERCHANT)),
            "burst_error": type(self.door.burst_errors[MERCHANT]).__name__
            if MERCHANT in self.door.burst_errors
            else None,
            "coordination": {
                "simulated": True,
                "open": self.coordination.open,
                "replies": self.coordination.replies,
                "clock_restarts": self.coordination.restarts,
            },
            "clock_offset_hours": self.clock.offset.total_seconds() / 3600,
            "routes": self.routes[-10:],
            "pickup_available": TopicKind.PICKUP in self.door.handlers,
            "timer_error": type(self.runtime.timer_error).__name__
            if self.runtime.timer_error
            else None,
        }

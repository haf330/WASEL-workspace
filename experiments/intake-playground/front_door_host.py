"""Playground front door (CR-4a): one merchant chat routed by the application's `FrontDoor`.

Order entry runs this playground's real intake turn (`App.turn`) and pickup its real pickup
conversation, both live only with `--live`. Coordination is SIMULATED here: a test control
injects an invented question through the merchant outbox; the real coordinator is covered by
the application's offline tests (CR-2). Drafts hold a pointer to the in-memory intake session,
Drafts hold the order's saved state (CR-4b step 1), so they survive a restart of this server
when the same front-door directory is used. Invented data only.
"""

import asyncio
import json
import threading
from datetime import UTC, datetime, timedelta
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4

from wasel_core.conversation.front_door import FrontDoor, Incoming
from wasel_core.conversation.outbox import MerchantOutbox
from wasel_core.conversation.topics import TaskReply, TopicKind
from wasel_core.domain.messaging import MessageRecipient, TextMessage
from wasel_core.memory.database import SQLiteDatabase
from wasel_core.memory.topics import SQLiteTopicMemory

MERCHANT = MessageRecipient(channel="whatsapp", recipient_reference="simulated:merchant")
ORDER_PROMPT = "Please send the order details: customer, phone, address and price."
GONE = "This draft could not be reopened. Please start a new order."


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


class OrderTask:
    """The playground's real intake conversation behind the front door."""

    def __init__(self, app, finished=None, conversation_for=None):
        self.app, self.sessions, self.shown = app, {}, {}
        self.finished = finished or _order_finished
        self.conversation_for = conversation_for or _conversation

    async def start(self, topic):
        session = self.app.new_session()
        self.sessions[topic.topic_id] = session.id
        return TaskReply(texts=(ORDER_PROMPT,))

    async def receive(self, topic, text):
        session = self.app.sessions.get(self.sessions.get(topic.topic_id))
        if session is None:
            return TaskReply(texts=(GONE,), finished=True)
        shown = self.shown.setdefault(session.id, {e["id"] for e in session.transcript})
        try:
            # App.turn runs its own event loop; keep it off the front door's. Its returned
            # view also carries derived lines (the submission outcome), so read that.
            view = await asyncio.to_thread(self.app.turn, session, text)
        except ValueError as refusal:
            return TaskReply(texts=(str(refusal),))
        entries = (view or {}).get("transcript") or session.transcript
        new = [e for e in entries if e.get("role") in ("agent", "system") and e["id"] not in shown]
        shown.update(e["id"] for e in entries)
        replies = tuple(e["text"] for e in new)
        return TaskReply(texts=replies, finished=self.finished(session))

    async def save_draft(self, topic):
        """The real order state (CR-4b step 1), so a draft survives a server restart."""
        session = self.app.sessions.get(self.sessions.get(topic.topic_id))
        if session is None:
            return json.dumps({})
        return json.dumps({"conversation": self.conversation_for(session).save()})

    async def resume(self, topic, draft):
        saved = json.loads(draft or "{}").get("conversation")
        if saved is None:
            return TaskReply(texts=(GONE,), finished=True)
        session = self.app.new_session()
        temporary = session.id
        self.conversation_for(session).load(saved)
        # Loading restores the order's own id; file the session under it.
        self.app.sessions.pop(temporary, None)
        self.app.sessions[session.id] = session
        self.sessions[topic.topic_id] = session.id
        self.shown[session.id] = {e["id"] for e in session.transcript}
        last = next((e["text"] for e in reversed(session.transcript) if e["role"] == "agent"), None)
        return TaskReply(texts=("Here is where you left off:\n" + last if last else ORDER_PROMPT,))


def _conversation(session):
    from workflow import conversation

    return conversation(session)


def _order_finished(session):
    """Confirmed, submitted or cancelled: the order task is over."""
    from workflow import conversation

    flow = conversation(session)
    return bool(flow.submission_started or flow.confirmed_saved or session.cancelled)


class PickupTask:
    """The playground's real pickup conversation behind the front door."""

    def __init__(self, pickup):
        self.pickup, self.sessions = pickup, {}

    async def start(self, topic):
        holder = SimpleNamespace()
        self.sessions[topic.topic_id] = holder
        await asyncio.to_thread(self.pickup.start, holder)
        return TaskReply(texts=(holder.pickup["transcript"][0]["text"],))

    async def receive(self, topic, text):
        holder = self.sessions[topic.topic_id]
        await asyncio.to_thread(self.pickup.receive, holder, text)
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
    def __init__(self, app, directory: Path, order_finished=None, conversation_for=None):
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / "front-door.sqlite3"
        if not path.exists():
            SQLiteDatabase.initialize(path, dataset="synthetic")
        self.memory = SQLiteTopicMemory(SQLiteDatabase(path, dataset="synthetic"))
        self.clock, self.log = Clock(), Log()
        self.coordination = SimulatedCoordination()
        self.outbox = MerchantOutbox(
            self.log,
            self.memory,
            self.clock,
            count_cases=lambda person: len(self.coordination.open),
        )
        handlers = {TopicKind.ORDER: OrderTask(app, order_finished, conversation_for)}
        if getattr(app, "pickup", None) is not None:
            handlers[TopicKind.PICKUP] = PickupTask(app.pickup)
        self.door = FrontDoor(
            self.memory, self.log, handlers, self.coordination, self.clock, outbox=self.outbox
        )
        self.lock = threading.Lock()
        self.routes = []

    def _run(self, event):
        routed = asyncio.run(self.door.receive(event))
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

    def advance(self, hours):
        """Test control: move the front door's clock and run the draft timings."""
        self.clock.offset += timedelta(hours=float(hours))
        handled = asyncio.run(self.door.run_due())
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
            "coordination": {
                "simulated": True,
                "open": self.coordination.open,
                "replies": self.coordination.replies,
                "clock_restarts": self.coordination.restarts,
            },
            "clock_offset_hours": self.clock.offset.total_seconds() / 3600,
            "routes": self.routes[-10:],
            "pickup_available": TopicKind.PICKUP in self.door.handlers,
        }

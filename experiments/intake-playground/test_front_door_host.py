"""CR-4a playground front door with stand-in intake and pickup turns (no model calls)."""

from types import SimpleNamespace
from uuid import uuid4

import front_door_host as fd
import pytest
from core import simulated_account


class FakeApp:
    """Stands in for the playground App: each turn appends one agent reply."""

    def __init__(self):
        self.sessions, self.pickup = {}, FakePickup()

    def new_session(self):
        session = SimpleNamespace(
            id=str(uuid4()), transcript=[], done=False, account=simulated_account(), cancelled=False
        )
        self.sessions[session.id] = session
        return session

    def conversation(self, session):
        return FakeFlow(session)

    def turn(self, session, text):
        n = len(session.transcript)
        session.transcript.append({"id": f"m{n}", "role": "merchant", "text": text})
        session.transcript.append({"id": f"a{n}", "role": "agent", "text": f"Noted: {text}"})
        session.done = text == "confirm"
        derived = (
            [{"id": "submission-outcome", "role": "agent", "text": "SYNTHETIC COMPANY · Created."}]
            if session.done
            else []
        )
        return {"transcript": [*session.transcript, *derived]}


class FakePickup:
    def start(self, holder):
        holder.pickup = {
            "transcript": [{"role": "agent", "text": "Collect orders A1, A2 from your shop?"}],
            "conversation": SimpleNamespace(status="awaiting_confirmation"),
        }

    def receive(self, holder, text):
        holder.pickup["transcript"].append({"role": "agent", "text": "Pickup confirmed."})
        holder.pickup["conversation"].status = "confirmed"


class FakeFlow:
    """Stands in for the order conversation's save and load."""

    def __init__(self, session):
        self.session = session

    recipient = fd.MERCHANT
    confirmed_saved = False

    @property
    def submission_started(self):
        return self.session.done

    def save(self):
        return {"id": self.session.id, "transcript": self.session.transcript}

    def load(self, saved):
        # Like the real conversation, loading restores the order's original id.
        self.session.id = saved["id"]
        self.session.transcript = list(saved["transcript"])


@pytest.fixture
def host(tmp_path):
    return fd.FrontDoorHost(FakeApp(), tmp_path / "fd")


def wasel(view):
    return [e for e in view["entries"] if e["who"] == "wasel"]


def test_an_order_runs_the_intake_turn_behind_the_front_door(host):
    view = host.menu("order")
    assert view["current_topic"] == "order"
    assert wasel(view)[-1]["text"].startswith("New order / طلب جديد\nPlease send the order")
    view = host.message("Ahmad, Hamra, 03 111222, 20 USD")
    assert wasel(view)[-1]["text"].endswith("Noted: Ahmad, Hamra, 03 111222, 20 USD")
    view = host.message("confirm")
    assert view["current_topic"] is None
    # The outcome line exists only in the returned view; it must still reach the merchant.
    assert wasel(view)[-1]["text"].endswith("SYNTHETIC COMPANY · Created.")


def test_a_coordination_question_waits_and_answer_now_saves_a_draft(host):
    host.menu("order")
    host.message("Ahmad")
    view = host.coordination_asks()
    notice = wasel(view)[-1]
    assert notice["text"].startswith("An order needs your answer")
    assert view["held"] == 1
    answer = next(c for c in notice["choices"] if c["title"] == "Answer now")
    view = host.tap(answer["id"], answer["title"])
    assert view["held"] == 0 and len(view["drafts"]) == 1
    texts = [e["text"] for e in wasel(view)]
    assert any("what has the customer told you" in t for t in texts)
    assert view["coordination"]["clock_restarts"] == 1
    back = wasel(view)[-1]["choices"][0]
    view = host.tap(back["id"], back["title"])
    assert view["current_topic"] == "order"
    assert wasel(view)[-1]["text"].startswith("Draft order from")
    assert "Here is where you left off:\nNoted: Ahmad" in wasel(view)[-1]["text"]


def test_a_reply_to_the_coordination_message_is_recorded_as_simulated(host):
    view = host.coordination_asks()
    question = wasel(view)[-1]
    view = host.message("She is home after 5", reply_to=question["reference"])
    assert view["coordination"]["replies"][0]["text"] == "She is home after 5"


def test_pickup_runs_and_finishes(host):
    view = host.menu("pickup")
    assert wasel(view)[-1]["text"].startswith("Pickup request / طلب استلام\nCollect orders")
    view = host.message("yes")
    assert view["current_topic"] is None


def test_moving_the_clock_saves_an_idle_order(host):
    host.menu("order")
    host.message("Ahmad")
    view = host.advance(25)
    assert view["current_topic"] is None and len(view["drafts"]) == 1
    assert wasel(view)[-1]["text"].startswith("Your unfinished order was saved as a draft")


def test_the_server_actions_reach_the_host(tmp_path):
    from server import front_door_action

    server = SimpleNamespace(app=FakeApp(), front_door_directory=tmp_path / "fd")
    view = front_door_action(server, "/api/fd/menu", {"kind": "order"})
    assert view["current_topic"] == "order"
    with pytest.raises(ValueError):
        front_door_action(server, "/api/fd/nothing", {})


def test_a_draft_reopens_after_a_server_restart(tmp_path):
    app = FakeApp()
    first = fd.FrontDoorHost(app, tmp_path / "fd")
    first.menu("order")
    first.message("Ahmad, Hamra")
    first.advance(25)  # idle: saved as a draft
    restarted = fd.FrontDoorHost(FakeApp(), tmp_path / "fd")
    restarted.clock.offset = first.clock.offset
    draft = restarted.view()["drafts"][0]["id"]
    view = restarted.tap(f"topic:open:{draft}", "Open draft")
    assert view["current_topic"] == "order"
    assert "Here is where you left off:\nNoted: Ahmad, Hamra" in wasel(view)[-1]["text"]
    # The next message reaches the restored order, not a lost session.
    view = restarted.message("phone 03 111222")
    assert wasel(view)[-1]["text"].endswith("Noted: phone 03 111222")


def test_old_single_account_draft_is_bound_and_rewritten_on_resume(host):
    import json

    host.menu("order")
    host.message("Invented name")
    host.advance(25)
    topic = host.memory.saved_drafts(fd.MERCHANT)[0]
    row = host.memory.draft(topic.topic_id)
    old_format = {"conversation": json.loads(row["payload"])["conversation"]}
    host.memory.save_draft(topic.topic_id, json.dumps(old_format), host.clock())
    host.tap(f"topic:open:{topic.topic_id}")
    current = json.loads(host.memory.order_state(topic.topic_id))
    assert current["merchant_id"] == simulated_account().merchant_id
    assert "Here is where you left off" in wasel(host.view())[-1]["text"]


def test_burst_option_holds_text_and_handles_it_as_one_turn(tmp_path):
    """MB1: with bursts on, the page's messages wait and one turn takes them all."""
    from wasel_core.conversation.topics import BurstTimings

    class BurstApp(FakeApp):
        def turn(self, session, text, earlier=()):
            return super().turn(session, " + ".join((*earlier, text)))

    host = fd.FrontDoorHost(BurstApp(), tmp_path / "fd", bursts=BurstTimings())
    host.menu("order")
    host.message("Name is Rana")
    view = host.message("phone 03 111222")
    assert host.routes[-2:] == ["held", "held"] and view["waiting_messages"] == 2
    assert len(wasel(view)) == 1  # only the order prompt so far
    view = host.settle()
    assert view["waiting_messages"] == 0 and view["burst_error"] is None
    assert wasel(view)[-1]["text"].endswith("Noted: Name is Rana + phone 03 111222")
    assert len(wasel(view)) == 2
    host.runtime.close()

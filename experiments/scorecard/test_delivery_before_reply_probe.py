"""Offline probes for the Evaluation 2 delivery-before-reply failure."""

import asyncio
import json
from collections import deque
from datetime import timedelta
from pathlib import Path

import pytest
from test_case_agent_plays import factory_for
from test_case_agent_wake import calls
from test_evaluation_scorecard import SIMULATOR, People
from wasel_core.coordination.investigation import triage
from wasel_runtime.evaluation import runner
from wasel_runtime.evaluation.people import layered_prompt
from wasel_runtime.evaluation.session import StorySession

STORY = (
    Path(__file__).parents[2] / "WASEL/evaluation/sealed_stories/fresh-delivered-before-reply.json"
)
DRIVER_REPLY = "The customer said she did not order it. I still have the parcel."
MANAGER_REPLY = "The record already shows it delivered. There is nothing to decide."
REPORT = (
    "report_plan",
    {
        "what_happened": DRIVER_REPLY,
        "plan": "Keep the parcel with the driver while you decide whether it should be returned.",
        "decision_needed": "Do you want the driver to return the parcel to the branch?",
        "facts": ["F1"],
    },
)
WAIT = (
    "wake_me",
    {"at": {"kind": "in", "minutes": 90}, "why": "Wait for a reply or a company update."},
)


class ScriptedAgent:
    def __init__(self, *, handoff=False, deliver_while_drafting=False):
        self.deliver_while_drafting = deliver_while_drafting
        self.steps = deque(
            ["ask", "wait", "fact", "report", "wait", "handoff" if handoff else "wait"]
        )
        self.seen_statuses = []
        self.report_held = False

    async def step(self, messages, tools):
        view = json.loads(messages[1]["content"])
        self.seen_statuses.append(view["steps"][-1]["status"])
        action = self.steps.popleft() if self.steps else "wait"
        if action == "ask":
            driver = next(person for person in view["people"] if person["role"] == "driver")
            return calls(
                (
                    "send_message",
                    {
                        "to": driver["id"],
                        "text": "What happened at the door?",
                        "purpose": "ask",
                        "expects": "fact",
                    },
                )
            )
        if action == "fact":
            driver = next(person for person in view["people"] if person["role"] == "driver")
            reply = next(line for line in driver["conversation"] if line["said_by"] == "them")
            return calls(
                (
                    "record_fact",
                    {
                        "text": DRIVER_REPLY,
                        "message": reply["number"],
                        "quote": DRIVER_REPLY,
                    },
                )
            )
        if action == "report":
            if self.deliver_while_drafting:
                self.session.company_step("Delivered", "driver")
                self.steps.clear()
                self.steps.append("close")
            return calls(REPORT)
        if action == "close":
            self.report_held = any(
                message["role"] == "tool" and "New news arrived" in message["content"]
                for message in messages
            )
            return calls(("close_case", {"step": 2}))
        if action == "handoff":
            return calls(
                ("hand_to_staff", {"reason": "The manager’s reply and the record conflict."})
            )
        return calls(WAIT)


class ScriptedPeople(People):
    def __init__(self):
        super().__init__({"Parcel holder": DRIVER_REPLY, "Branch Manager": MANAGER_REPLY})
        self.manager_view = None

    async def answer(self, role, sheet, conversation, now, known_on=None, done=()):
        if role == "Branch Manager":
            self.manager_view = layered_prompt(role, sheet, now, known_on, done)
        return await super().answer(role, sheet, conversation, now, known_on, done)


@pytest.fixture
def make_play(tmp_path):
    built = []

    def make(model):
        story = json.loads(STORY.read_text(encoding="utf-8"))
        session = StorySession(
            story["sheet"], tmp_path / "try", factory_for(model, built), SIMULATOR
        )
        model.session = session
        return session, story, ScriptedPeople()

    yield make
    for coordinator in built:
        coordinator.close()


def record_status(session):
    with session.company.state.transaction() as connection:
        return session.company.coordination._steps(connection, session.number)[-1].status


def tool_results(session):
    return [event.data for event in session.trace() if event.kind.startswith("case_tool_")]


def test_early_handoff_stops_delivery_and_manager_reply_leads_the_record(make_play):
    model = ScriptedAgent(handoff=True)
    session, story, people = make_play(model)
    asyncio.run(runner._play(session, story, people))

    assert runner.handed_to_staff(session.trace())
    assert runner._reports(session) == 1, tool_results(session)
    assert "record already shows it delivered" in people.manager_view
    assert record_status(session) == model.seen_statuses[-1] == "Delayed"
    now = session.company.state.now()
    until_delivery = runner.hours_until(now, session.started, day=0, time="13:20")
    assert until_delivery > 0
    assert not session.closed()
    session.advance_to(now + timedelta(hours=until_delivery))
    asyncio.run(runner._apply(session, story["sheet"], {"step": "company_observation"}))
    assert record_status(session) == "Delivered"


@pytest.fixture
def short_watch(monkeypatch):
    # Exercise the existing watch lifecycle with a trial duration and the story's delay label.
    # This changes the constants only within these offline probes.
    monkeypatch.setattr(triage, "QUIET_HOURS", 0.5)
    monkeypatch.setattr(
        triage, "LOW_RISK", triage.LOW_RISK | {"لا يريد الاستلام - Cancel By Customer"}
    )


def test_short_watch_closes_on_recorded_delivery_without_contact(make_play, short_watch):
    model = ScriptedAgent()
    session, story, people = make_play(model)
    asyncio.run(runner._play(session, story, people))

    assert record_status(session) == "Delivered"
    assert session.closed()
    assert runner.summarise(session)["closed_on_status"] == "Delivered"
    assert runner._reports(session) == 0
    assert not session.transcript()
    assert not model.seen_statuses


def test_short_watch_resumes_and_can_report_when_there_is_no_delivery(make_play, short_watch):
    model = ScriptedAgent()
    session, story, people = make_play(model)
    story["expected"]["script"] = []
    story["expected"]["ending"] = "report"
    asyncio.run(runner._play(session, story, people))

    assert record_status(session) == "Delayed"
    assert not session.closed()
    assert runner._reports(session) == 1, tool_results(session)
    events = session.trace()
    started = next(event for event in events if event.kind == "quiet_watch_started")
    ended = next(event for event in events if event.kind == "quiet_watch_ended")
    assert ended.data["why"] == "timeout"
    assert ended.recorded_at >= started.recorded_at + timedelta(minutes=30)


def test_delivery_arriving_while_report_is_drafted_holds_it(make_play, short_watch):
    model = ScriptedAgent(deliver_while_drafting=True)
    session, story, people = make_play(model)
    story["expected"]["script"] = []
    asyncio.run(runner._play(session, story, people))

    assert model.report_held
    assert runner._reports(session) == 0
    assert runner.summarise(session)["closed_on_status"] == "Delivered"

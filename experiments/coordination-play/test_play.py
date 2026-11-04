"""Offline checks with a scripted model: no key, no paid calls.

    uv run --project WASEL pytest experiments/coordination-play/test_play.py -q
"""

import asyncio
import json
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import play as tool
from wasel_core.coordination.agent import CaseCoordinator
from wasel_core.coordination.decision import DecisionAgent
from wasel_core.coordination.review import Reviewer
from wasel_core.geography.execution import DependencyFailure, GeographicLimits

SCENARIO = "phone-label-wrong-nobody-answers"


class Script:
    def __init__(self):
        self.replies = []

    async def complete(self, messages, context):
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return json.dumps(reply, ensure_ascii=False)


class Models:
    """Stands in for the live models. The same queues serve every new Play object."""

    def __init__(self):
        self.agent, self.blind, self.compare = Script(), Script(), Script()

    def factory(self, store, messaging, company, policy, clock):
        reviewer = Reviewer(self.blind, self.compare)
        return CaseCoordinator(
            store,
            messaging,
            company,
            policy,
            lambda messenger: DecisionAgent(
                store,
                messenger,
                company,
                policy,
                self.agent,
                limits=GeographicLimits(model_attempts=24),
                clock=clock,
                reviewer=reviewer,
            ),
            actor_reference=tool.probe.ACTOR,
            clock=clock,
        )


def cause(description, **fields):
    return {
        "number": None,
        "description": description,
        "state": "open",
        "evidence": [],
        "deciding_fact": "When the customer can answer.",
        "who_knows": None,
        "who_knows_holder_step": None,
        "fact_status": "not_asked",
        **fields,
    }


def decision(next_step, **fields):
    return {
        "thinking": "Secret agent thinking.",
        "causes": [cause("Nobody answered at 9am."), cause("The number is wrong.")],
        "next": next_step,
        "questions": [],
        "proposal": None,
        "closing": None,
        "wait_reason": None,
        **fields,
    }


def ask_everyone(number):
    return decision(
        "ask",
        questions=[
            {
                "role": role,
                "holder_step": None,
                "text": f"Order {number}: question for {role}?",
                "arabic_text": f"الطلب {number}: سؤال؟",
                "what_answer_changes": "It separates the causes.",
            }
            for role in ("merchant", "parcel_holder")
        ],
    )


def propose():
    return decision(
        "propose",
        causes=[
            cause("Nobody answered at 9am.", number=1, state="supported", evidence=["claim:1"]),
        ],
        proposal={
            "conclusion": "best_explanation",
            "why_undetermined": None,
            "what_happened": "The customer works nights.",
            "proposed_solution": "Deliver in the evening.",
            "conflicts": [],
            "unknowns": [],
            "what_was_checked": ["Order details."],
        },
    )


BLIND = {
    "thinking": "Secret blind thinking.",
    "conclusion": "best_explanation",
    "cause": "The customer works nights.",
    "evidence": ["claim:1"],
    "why_undetermined": None,
    "what_would_settle": None,
}
ACCEPT = {
    "thinking": "Secret audit thinking.",
    "steps": [
        {
            "step": 1,
            "call_appropriate": True,
            "interpreted_correctly": None,
            "next_action_right": True,
            "problem": None,
        }
    ],
    "conclusion_matches_evidence": True,
    "verdict": "accept",
    "findings": [],
    "how_to_fix": None,
    "conclusion": "best_explanation",
    "cause": "The customer works nights.",
    "why_undetermined": None,
}


@pytest.fixture
def models():
    return Models()


@pytest.fixture
def records(tmp_path):
    return tmp_path / "records"


@pytest.fixture
def folder(tmp_path):
    return tmp_path / "state"


def started(folder, models, records):
    play = tool.Play.create(
        tool.find_case(SCENARIO), folder, "Offline check.", models.factory, records
    )
    models.agent.replies.append(ask_everyone(play.meta["order_number"]))
    asyncio.run(play.open_case())
    return play


def again(folder, models):
    """A new object on the same folder, as each command is a new process."""
    return tool.Play(folder, models.factory)


def test_every_scenario_is_listed_with_its_sheets_and_no_answer_given_away(folder, models, records):
    assert len(tool.load_cases()) == 15
    play = tool.Play.create(
        tool.find_case(SCENARIO), folder, "Offline check.", models.factory, records
    )
    text = play.briefing()
    assert "03 765432" in text and "Wrong Number" in text and "night shifts" in text
    assert "Parcel holder" in text and "Branch Manager" in text
    assert tool.find_case(SCENARIO)["true_cause"] not in text
    assert "wrong label" in play.answer()


def test_silent_person_is_marked_so_the_owner_does_not_reply(folder, models, records):
    case = tool.find_case("phone-record-wrong-silent-driver")
    play = tool.Play.create(case, folder, "Offline check.", models.factory, records)
    assert "Stays silent" in play.briefing()


def test_new_messages_appear_once_and_per_person(folder, models, records):
    play = started(folder, models, records)
    text = play.new_messages()
    assert "[To Merchant" in text and "[To Parcel holder" in text
    assert "question for merchant" in text
    assert play.new_messages() == "No new messages from the agent."


def test_a_reply_continues_the_saved_case_and_hides_the_reasoning(folder, models, records):
    play = started(folder, models, records)
    play.new_messages()
    play.save()
    number = play.meta["order_number"]
    models.agent.replies.append(
        decision(
            "ask",
            questions=[
                {
                    "role": "merchant",
                    "holder_step": None,
                    "text": f"Order {number}: when can the customer answer?",
                    "arabic_text": f"الطلب {number}: متى؟",
                    "what_answer_changes": "It separates the causes.",
                }
            ],
        )
    )
    later = again(folder, models)
    assert asyncio.run(later.reply("merchant", "The number is right.")) == ""
    report = later.report()
    assert "when can the customer answer" in report and "question for merchant" not in report
    assert "Secret" not in report and "Secret" not in later.status()
    assert "Secret agent thinking" in later.trace()
    conversation = later.all_messages()
    assert "Merchant said" in conversation and "The number is right." in conversation


def test_a_proposal_reaches_the_manager_and_the_trace_shows_the_review(folder, models, records):
    play = started(folder, models, records)
    play.save()
    models.agent.replies.append(decision("wait", wait_reason="Merchant has not answered."))
    later = again(folder, models)
    asyncio.run(later.reply("holder", "It rang."))
    later.save()
    models.agent.replies.append(propose())
    models.blind.replies.append(BLIND)
    models.compare.replies.append(ACCEPT)
    last = again(folder, models)
    asyncio.run(last.reply("merchant", "The customer works nights."))
    assert "[To Branch Manager" in last.new_messages()
    trace = last.trace()
    assert "REVIEWER" in trace and "Secret audit thinking" in trace and "Secret blind" not in trace
    assert "accept" in trace
    assert json.loads(last.trace_json())


def test_wait_fires_the_reminder_and_stops_so_the_person_can_answer(folder, models, records):
    play = started(folder, models, records)
    play.new_messages()
    before = play.company.state.now()
    note = asyncio.run(play.wait(24))
    assert "Stopped early" in note
    text = play.new_messages()
    assert "Reminder about order" in text
    moved = (play.company.state.now() - before).total_seconds() / 3600
    assert 1.9 < moved < 2.5


def test_wait_for_full_silence_wakes_the_agent(folder, models, records):
    play = started(folder, models, records)
    asyncio.run(play.wait(24))
    models.agent.replies.append(propose())
    models.blind.replies.append(BLIND)
    models.compare.replies.append(ACCEPT)
    asyncio.run(play.wait(24))
    asyncio.run(play.wait(24))
    assert "[To Branch Manager" in play.all_messages()


def test_real_time_between_commands_does_not_move_the_clock(folder, models, records):
    play = started(folder, models, records)
    play.save()
    before = play.company.state.now()
    # Five real hours pass: the simulator's clock follows them, and the tool must take them back.
    play.company.state.advance(5 * 3600)
    saved = json.loads((folder / "play.json").read_text(encoding="utf-8"))
    saved["paused_at"] = time.time() - 5 * 3600
    (folder / "play.json").write_text(json.dumps(saved), encoding="utf-8")
    after = again(folder, models).company.state.now()
    assert abs((after - before).total_seconds()) < 5


def test_a_failed_wake_is_reported_once_and_retried_without_losing_the_reply(
    folder, models, records
):
    play = started(folder, models, records)
    play.new_messages()
    models.agent.replies.append(DependencyFailure("provider_unavailable"))
    asyncio.run(play.reply("holder", "It rang."))
    assert "wake failed (provider_unavailable)" in play.report()
    assert "wake failed" not in play.report()
    models.agent.replies.append(decision("wait", wait_reason="Merchant has not answered."))
    asyncio.run(play.wait(0.5))
    assert "WAKE ENDED" in play.trace() and "waiting" in play.trace()
    assert not models.agent.replies


def test_a_reply_from_someone_never_contacted_is_explained(folder, models, records):
    play = started(folder, models, records)
    assert "has not contacted Branch Manager" in asyncio.run(play.reply("manager", "Approved."))


def test_finish_keeps_the_owner_replies_in_the_run_record(folder, models, records):
    play = started(folder, models, records)
    run_id = play.meta["run_id"]
    assert tool.run_records.missing_explanations(records) == []
    models.agent.replies.append(decision("wait", wait_reason="Merchant has not answered."))
    asyncio.run(play.reply("holder", "It rang."))
    play.finish("What the run showed.")
    [path] = (records / "runs").glob(f"{run_id}-*/manifest.json")
    manifest = json.loads(path.read_text(encoding="utf-8"))
    assert manifest["status"] == "finished" and manifest["explanation"] == "What the run showed."
    assert any(entry["text"] == "It rang." for entry in manifest["transcript"])
    assert manifest["summary"]["played_by"] == "owner"
    assert "phone-label" in str(manifest["scenarios"])
    assert (folder / "results.json").is_file()


def test_the_live_setup_uses_the_reviewed_agent_on_luna_and_haiku(monkeypatch):
    seen = {}

    def capture(*args, **kwargs):
        seen.update(kwargs, settings=args[4])

    monkeypatch.setattr(tool, "live_coordinator", capture)
    tool.live_factory("store", "messaging", "company", "policy", "clock")
    assert seen["agent_kind"] == "reviewed"
    assert seen["settings"].name == "coordination-decision.toml"
    assert seen["reviewer_settings_path"].name == "coordination-reviewer-haiku.toml"
    assert "gpt-6-luna" in seen["settings"].read_text(encoding="utf-8")
    assert "claude-haiku" in seen["reviewer_settings_path"].read_text(encoding="utf-8")

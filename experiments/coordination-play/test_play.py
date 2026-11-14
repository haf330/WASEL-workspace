"""Offline checks of the play tool with the application's case investigator on scripted models.

    uv run --project WASEL pytest experiments/coordination-play/test_play.py -q
"""

import asyncio
import json
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "WASEL/tests/integration"))
import play as tool
from test_investigation_agent import REPORT, Models, ask, step
from wasel_core.geography.execution import DependencyFailure

SCENARIO = "phone-label-wrong-nobody-answers"


class Failing:
    """Fails once, then answers from the scripted model."""

    def __init__(self, then):
        self.then, self.failed, self.seen, self.replies = then, False, then.seen, then.replies

    async def complete(self, messages, context):
        if not self.failed:
            self.failed = True
            raise DependencyFailure("provider_unavailable")
        return await self.then.complete(messages, context)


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
    play = tool.Play.create(tool.find_case(SCENARIO), folder, "Offline check.", models.factory, records)
    models.queue("decide", step("ask", ask=[ask("parcel_holder", "What happened when you called?")]),
                 step("ask", ask=[ask("merchant", "What did the customer tell you?")]), step("wait"))
    asyncio.run(play.open_case())
    return play


def again(folder, models):
    """A new object on the same folder, as each command is a new process."""
    return tool.Play(folder, models.factory)


def test_every_scenario_is_listed_with_its_sheets_and_no_answer_given_away(folder, models, records):
    assert len(tool.load_cases()) == 15
    play = tool.Play.create(tool.find_case(SCENARIO), folder, "Offline check.", models.factory, records)
    text = play.briefing()
    assert "03 765432" in text and "Wrong Number" in text and "night shifts" in text
    assert "Parcel holder" in text and "Branch Manager" in text
    assert tool.find_case(SCENARIO)["true_cause"] not in text
    assert "wrong label" in play.answer()


def test_silent_person_is_marked_so_the_owner_does_not_reply(folder, models, records):
    play = tool.Play.create(tool.find_case("phone-record-wrong-silent-driver"), folder, "Offline check.",
                            models.factory, records)
    assert "Stays silent" in play.briefing()


def test_new_messages_appear_once_and_per_person(folder, models, records):
    play = started(folder, models, records)
    text = play.new_messages()
    assert "[To Merchant" in text and "[To Parcel holder" in text
    assert "What did the customer tell you?" in text
    assert play.new_messages() == "No new messages from the agent."


def test_a_reply_continues_the_saved_case_and_hides_the_reasoning(folder, models, records):
    play = started(folder, models, records)
    play.new_messages()
    play.save()
    models.queue("decide", step("wait"))
    later = again(folder, models)
    assert asyncio.run(later.reply("merchant", "The number is right.")) == ""
    report = later.report()
    assert "Scripted thinking" not in report and "Scripted thinking" not in later.status()
    assert "Scripted thinking" in later.trace()
    conversation = later.all_messages()
    assert "Merchant said" in conversation and "The number is right." in conversation


def test_a_report_reaches_the_manager_and_shows_in_the_trace(folder, models, records):
    play = started(folder, models, records)
    play.save()
    models.queue("decide", step("wait"))
    later = again(folder, models)
    asyncio.run(later.reply("holder", "It rang, nobody answered."))
    later.save()
    models.queue("decide", step("report"))
    models.queue("write_report", REPORT)
    last = again(folder, models)
    asyncio.run(last.reply("merchant", "The customer works nights."))
    assert "[To Branch Manager" in last.new_messages()
    assert json.loads(last.trace_json())


def test_wait_fires_the_reminder_and_stops_so_the_person_can_answer(folder, models, records):
    play = started(folder, models, records)
    play.new_messages()
    before = play.company.state.now()
    models.queue("write_message", {"text": "Just checking on our question.", "arabic_text": None},
                 {"text": "Just checking on our question.", "arabic_text": None})
    note = asyncio.run(play.wait(24))
    assert "Stopped early" in note
    assert "Just checking on our question." in play.new_messages()
    moved = (play.company.state.now() - before).total_seconds() / 3600
    assert 1.9 < moved < 2.5


def test_wait_for_full_silence_wakes_the_agent(folder, models, records):
    play = started(folder, models, records)
    models.queue("write_message", {"text": "Reminder.", "arabic_text": None},
                 {"text": "Reminder.", "arabic_text": None})
    asyncio.run(play.wait(24))
    models.queue("decide", step("report"))
    models.queue("write_report", {**REPORT, "driver_account": "Unknown: the driver did not reply."})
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


def test_a_failed_wake_is_reported_once_and_retried_without_losing_the_reply(folder, models, records):
    play = started(folder, models, records)
    play.new_messages()
    models.m["decide"] = Failing(models.m["decide"])
    asyncio.run(play.reply("holder", "It rang."))
    assert "wake failed (provider_unavailable)" in play.report()
    assert "wake failed" not in play.report()
    models.queue("decide", step("wait"))
    asyncio.run(play.wait(0.5))
    assert "WAKE ENDED" in play.trace() and "waiting" in play.trace()
    assert not models.m["decide"].replies


def test_a_reply_from_someone_never_contacted_is_explained(folder, models, records):
    play = started(folder, models, records)
    assert "has not contacted Branch Manager" in asyncio.run(play.reply("manager", "Approved."))


def test_finish_keeps_the_owner_replies_in_the_run_record(folder, models, records):
    play = started(folder, models, records)
    run_id = play.meta["run_id"]
    assert tool.run_records.missing_explanations(records) == []
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("holder", "It rang."))
    play.finish("What the run showed.")
    [path] = (records / "runs").glob(f"{run_id}-*/manifest.json")
    manifest = json.loads(path.read_text(encoding="utf-8"))
    assert manifest["status"] == "finished" and manifest["explanation"] == "What the run showed."
    assert any(entry["text"] == "It rang." for entry in manifest["transcript"])
    assert manifest["summary"]["played_by"] == "owner"
    assert manifest["runtime"]["agent"] == "investigation"
    assert (folder / "results.json").is_file()


def test_the_live_setup_uses_the_applications_investigator_on_luna(monkeypatch):
    seen = {}

    def capture(*args, **kwargs):
        seen.update(kwargs, settings=args[4])

    monkeypatch.setattr(tool, "live_coordinator", capture)
    tool.live_factory("store", "messaging", "company", "policy", "clock")
    assert seen["settings"].name == "coordination-decision.toml"
    assert "gpt-6-luna" in seen["settings"].read_text(encoding="utf-8")
    assert "agent_kind" not in seen and tool.FACTORIES["open"] is tool.live_factory

"""Offline checks of the play tool with the application's case investigator on scripted models.

uv run --project WASEL pytest experiments/coordination-play/test_play.py -q
"""

import asyncio
import json
import sys
import time
from datetime import datetime
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "WASEL/tests/integration"))
import play as tool
from test_investigation_agent import REPORT, Models, Script, ask, step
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
    play = tool.Play.create(
        tool.find_case(SCENARIO), folder, "Offline check.", models.factory, records
    )
    models.queue(
        "decide",
        step("ask", ask=[ask("parcel_holder", "What happened when you called?")]),
        step("ask", ask=[ask("merchant", "What did the customer tell you?")]),
        step("wait"),
    )
    asyncio.run(play.open_case())
    return play


def again(folder, models):
    """A new object on the same folder, as each command is a new process."""
    return tool.Play(folder, models.factory)


def test_every_scenario_is_listed_with_its_sheets_and_no_answer_given_away(folder, models, records):
    assert len(tool.load_cases()) == 23
    assert len(tool.d5.cases()) == 8
    play = tool.Play.create(
        tool.find_case(SCENARIO), folder, "Offline check.", models.factory, records
    )
    text = play.briefing()
    assert "03 765432" in text and "Wrong Number" in text and "night shifts" in text
    assert "Parcel holder" in text and "Branch Manager" in text
    assert tool.find_case(SCENARIO)["true_cause"] not in text
    assert "wrong label" in play.answer()


def test_silent_person_is_marked_so_the_owner_does_not_reply(folder, models, records):
    play = tool.Play.create(
        tool.find_case("phone-record-wrong-silent-driver"),
        folder,
        "Offline check.",
        models.factory,
        records,
    )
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
    models.queue(
        "write_message",
        {"text": "Just checking on our question.", "arabic_text": None},
        {"text": "Just checking on our question.", "arabic_text": None},
    )
    note = asyncio.run(play.wait(24))
    assert "Stopped early" in note
    assert "Just checking on our question." in play.new_messages()
    moved = (play.company.state.now() - before).total_seconds() / 3600
    assert 1.9 < moved < 2.5


def test_wait_for_full_silence_wakes_the_agent(folder, models, records):
    play = started(folder, models, records)
    models.queue(
        "write_message",
        {"text": "Reminder.", "arabic_text": None},
        {"text": "Reminder.", "arabic_text": None},
    )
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


def test_a_failed_wake_is_reported_once_and_retried_without_losing_the_reply(
    folder, models, records
):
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


def test_the_live_setup_uses_the_applications_investigator_on_luna(monkeypatch, tmp_path):
    seen = {}

    def capture(*args, **kwargs):
        seen.update(kwargs, settings=args[4])

    monkeypatch.setattr(tool, "live_coordinator", capture)
    from types import SimpleNamespace

    company = SimpleNamespace(
        settings=SimpleNamespace(application_database=tmp_path / "application.sqlite3")
    )
    tool.live_factory("store", "messaging", company, "policy", "clock")
    assert seen["settings"].name == "coordination-decision.toml"
    assert "gpt-6-luna" in seen["settings"].read_text(encoding="utf-8")
    assert "agent_kind" not in seen and tool.FACTORIES["open"] is tool.live_factory


@pytest.mark.parametrize(
    "scenario,kind,target",
    [
        ("d5-first-delay-driver-resolves", "delay", "Parcel holder"),
        ("d5-clock-branch-handover", "clock", "Branch staff"),
        ("d5-delay-number-needs-change", "delay", "Parcel holder"),
        # M94: staff get no opening message on a rejected cancellation; the previous
        # driver still gets the details check.
        ("d5-cancellation-branch-holder", "rejection", "Parcel holder"),
    ],
)
def test_d5_starts_from_the_actual_trigger_and_current_holder(
    folder, models, records, scenario, kind, target
):
    play = tool.Play.create(
        tool.find_case(scenario), folder, "Offline D5 check.", models.factory, records
    )
    models.queue("decide", step("ask", ask=[ask("parcel_holder", "What happened?")]))
    models.m["decide"].default = step("wait")
    asyncio.run(play.open_case())
    assert len(play.case_ids) == 1
    triggers = play.store.case_triggers(tool.probe.MERCHANT, play.case_id)
    assert {t.trigger for t in triggers} == (
        {"late_limit", "no_action_limit"}
        if kind == "clock"
        else {"rejected_cancellation"}
        if kind == "rejection"
        else {"delay"}
    )
    messages = play.new_messages()
    assert f"[To {target}" in messages
    if kind == "rejection":
        assert "[To Branch staff" not in messages
    assert bool(play.store.case_claims(tool.probe.MERCHANT, play.case_id)) == (kind == "rejection")
    seen = models.m["decide"].seen[0]
    assert seen.get("rules_card", "cancellation") == (
        "cancellation" if kind == "rejection" else "delay"
    )
    assert "True cause:" not in play.briefing()
    assert "true_cause" not in seen
    assert play.case["true_cause"] not in json.dumps(seen)
    manifest_path = next((records / "runs").glob("*/manifest.json"))
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["scenario_sheets"]["primary"] == play.case
    assert manifest["entry"] == kind
    assert manifest["runtime"]["rules_cards"] == tool.investigation.CARDS
    assert "branch_staff" in manifest["simulation"]


def test_d5_case_and_settings_snapshots_survive_catalog_changes(
    folder, models, records, monkeypatch
):
    case = tool.find_case("d5-first-delay-driver-resolves")
    tool.Play.create(case, folder, "Offline D5 check.", models.factory, records)
    settings = tool.agent_settings_in(folder)
    before = settings.read_text()
    monkeypatch.setattr(
        tool, "find_case", lambda _: (_ for _ in ()).throw(AssertionError("Catalog was read"))
    )
    monkeypatch.setattr(tool, "AGENT_SETTINGS", folder / "missing-source.toml")
    assert again(folder, models).case == case
    # Reading saved model settings does not overwrite them from a changed source.
    assert tool.agent_settings_in(folder).read_text() == before


def test_d5_staff_reply_is_persisted_and_shown_verbatim(folder, models, records):
    play = tool.Play.create(
        tool.find_case("d5-clock-branch-handover"),
        folder,
        "Offline D5 check.",
        models.factory,
        records,
    )
    models.queue("decide", step("ask", ask=[ask("branch_staff", "Where is the parcel?")]))
    models.m["decide"].default = step("wait")
    asyncio.run(play.open_case())
    play.save()
    resumed = again(folder, models)
    assert asyncio.run(resumed.reply("staff", "The parcel is on the shelf.")) == ""
    assert "Branch staff said" in resumed.all_messages()
    assert "The parcel is on the shelf." in resumed.all_messages()
    assert any(
        c.role == "branch_staff"
        for c in resumed.store.case_claims(tool.probe.MERCHANT, resumed.case_id)
    )


def test_d5_owner_observation_is_not_automatic_and_quiet_close_is_recorded(folder, models, records):
    play = tool.Play.create(
        tool.find_case("d5-first-delay-driver-resolves"),
        folder,
        "Offline D5 check.",
        models.factory,
        records,
    )
    models.queue("decide", step("ask", ask=[ask("parcel_holder", "What happened?")]))
    models.m["decide"].default = step("wait")
    asyncio.run(play.open_case())
    quote = "The customer called back. We agreed I will deliver on this trip."

    def agree(_):
        number = next(
            m["number"] for m in models.m["decide"].seen[-1]["messages"] if m.get("text") == quote
        )
        return step(
            "quiet_wait",
            agreement={
                "next_step": "Delivery on this trip",
                "sources": [{"message": number, "quote": quote}],
            },
        )

    models.m["decide"].default = agree
    asyncio.run(play.reply("holder", quote))
    models.m["decide"].default = step("wait")
    assert "watching agreed next step" in play.status()
    calls = sum(len(m.seen) for m in models.m.values())
    # M142: the quiet watch is silent until its first check (20:30 here: no time was agreed).
    watch = play.store.load_case(play.meta["merchant"], play.case_id).delay_watch
    hours = (watch.check_at - play.company.state.now()).total_seconds() / 3600
    asyncio.run(play.wait(hours - 0.1))
    assert sum(len(m.seen) for m in models.m.values()) == calls
    note = play.company_step("Delivered", "driver", detail="Explicit owner observation.")
    assert "No agent wake" in note and sum(len(m.seen) for m in models.m.values()) == calls
    play.save()
    resumed = again(folder, models)
    assert resumed.meta["company_updates"][0]["status"] == "Delivered"
    models.queue(
        "decide",
        step(
            "close", closing={"step_sequence": 2, "reason": "Delivered shows the agreed delivery."}
        ),
    )
    asyncio.run(resumed.wait(24))
    assert "closed" in resumed.status()
    resumed.finish("Offline mechanics only.")
    manifest_path = next((records / "runs").glob("*/manifest.json"))
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["summary"]["handling_outcome"] == "closed_without_report"
    assert "conclusion_as_expected" not in manifest["summary"]
    assert manifest["company_updates"][0]["detail"] == "Explicit owner observation."


def test_d5_poll_records_new_delay_in_same_case(folder, models, records):
    play = tool.Play.create(
        tool.find_case("d5-first-delay-driver-resolves"),
        folder,
        "Offline D5 check.",
        models.factory,
        records,
    )
    models.queue("decide", step("ask", ask=[ask("parcel_holder", "What happened?")]))
    models.m["decide"].default = step("wait")
    asyncio.run(play.open_case())
    play.company_step("Delayed", "driver", reason="No Answer")
    before = play.case_ids
    asyncio.run(play.poll())
    assert play.case_ids == before
    assert len(play.store.case_triggers(tool.probe.MERCHANT, play.case_id)) == 2


def test_play_settings_keep_usage_in_ignored_play_folder_and_model_unchanged(folder):
    import tomllib

    folder.mkdir()
    source = tomllib.loads(tool.AGENT_SETTINGS.read_text())
    generated = tomllib.loads(tool.agent_settings_in(folder).read_text())
    for key in ("usage_ledger", "diagnostics_file"):
        assert Path(generated[key]).parent == folder
        source.pop(key)
        generated.pop(key)
    assert source == generated
    assert not (folder / "coordination-usage.sqlite3").exists()


def test_d5_single_order_limit_does_not_create_run_record(folder, models, records):
    with pytest.raises(ValueError, match="single-order"):
        tool.Play.create(
            tool.find_case("d5-first-delay-driver-resolves"),
            folder,
            "Offline D5 check.",
            models.factory,
            records,
            second=tool.find_case(SCENARIO),
        )
    assert not folder.exists() and not records.exists()


def test_cli_list_and_company_step_never_load_credentials(
    folder, models, records, monkeypatch, capsys
):
    play = tool.Play.create(
        tool.find_case("d5-first-delay-driver-resolves"),
        folder,
        "Offline CLI check.",
        models.factory,
        records,
    )

    def forbidden(*args):
        raise AssertionError("A data-only command loaded credentials")

    monkeypatch.setattr(tool, "prepare_live", forbidden)
    monkeypatch.setattr(tool, "current_folder", lambda: folder)
    monkeypatch.setattr(sys, "argv", ["play.py", "list"])
    tool.main()
    assert "d5-clock-branch-handover" in capsys.readouterr().out
    monkeypatch.setattr(sys, "argv", ["play.py", "step", "Delivered", "--holder", "driver"])
    tool.main()
    assert "No agent wake" in capsys.readouterr().out
    assert not any(m.seen for m in models.m.values())
    assert not play.case_ids


def test_a_pickup_by_another_driver_is_recorded_under_that_driver(
    folder, models, records, monkeypatch, capsys
):
    """M148 replay: the branch hands the parcel to another driver, not back to driver-7."""
    play = tool.Play.create(
        tool.find_case("d5-delay-holder-cannot-act-manager-decides"),
        folder,
        "Offline other-driver check.",
        models.factory,
        records,
    )
    first = tool.d5.holders(tool.probe)["driver"]
    play.company_step("In Warehouse", "branch", detail="Branch staff collected the parcel.")
    monkeypatch.setattr(tool, "prepare_live", lambda *args: pytest.fail("loaded credentials"))
    monkeypatch.setattr(tool, "current_folder", lambda: folder)
    monkeypatch.setattr(
        sys,
        "argv",
        ["play.py", "step", "Picked Up", "--holder", "other-driver", "--detail", "Next driver."],
    )
    tool.main()
    assert "No agent wake" in capsys.readouterr().out
    resumed = again(folder, models)
    with resumed.company.state.transaction() as con:
        steps = resumed.company.coordination._steps(con, resumed.meta["order_number"])
    assert [s.status for s in steps[-2:]] == ["In Warehouse", "Picked Up"]
    holder = steps[-1].holder
    assert holder.kind == "person" and holder.reference == "driver-9"
    assert holder.reference != first.reference and holder.display_name != first.display_name
    assert resumed.meta["company_updates"][-1]["holder"] == "other-driver"
    assert not any(m.seen for m in models.m.values())
    # The simulator reaches a person holder at "synthetic:<reference>"; the runner shows it.
    assert tool.person("other_driver").recipient_reference == f"synthetic:{holder.reference}"
    now = resumed.company.state.now()
    thread = resumed.store.thread_for(tool.person("other_driver"), at=now)
    resumed.store.record_inbound(thread.thread_id, "I have it now.", dedupe_key="o1", at=now)
    assert any(
        e["who"] == "Another driver said" and e["text"] == "I have it now."
        for e in resumed.transcript()
    )


def test_codex_role_play_is_attributed_without_claiming_owner_replies(folder, models, records):
    play = tool.Play.create(
        tool.find_case("d5-first-delay-driver-resolves"),
        folder,
        "Offline actor attribution.",
        models.factory,
        records,
        played_by="codex-from-approved-sheets",
    )
    play.finish("Offline metadata check; no live run.")
    manifest_path = next((records / "runs").glob("*/manifest.json"))
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["played_by"] == "codex-from-approved-sheets"
    assert manifest["summary"]["played_by"] == "codex-from-approved-sheets"


def test_sheet_company_steps_use_simulator_statuses():
    """M115: R156's approved observation named a status the simulator lacks."""
    from wasel_runtime.simulator.coordination import STEP_STATUSES

    sheets = json.loads((Path(tool.__file__).parent / "d5_scenarios.json").read_text())["cases"]
    for sheet in sheets:
        observed = [sheet["company_observation"]] if sheet.get("company_observation") else []
        for item in [*sheet["steps"], *observed]:
            assert item["status"] in STEP_STATUSES, (sheet["id"], item["status"])


def test_a_sheet_with_an_unsupported_status_is_refused_before_any_record(folder, models, records):
    """M134: R156's sheet named "Out For Delivery", which the simulator lacks."""
    case = json.loads(json.dumps(tool.find_case("d5-clock-branch-handover")))
    case["company_observation"]["status"] = "Out For Delivery"
    with pytest.raises(ValueError, match="Out For Delivery"):
        tool.Play.create(case, folder, "Offline check.", models.factory, records)
    assert not folder.exists()
    assert not any(records.glob("R*"))


def test_a_refused_step_prints_a_refusal_and_exits_non_zero(
    folder, models, records, monkeypatch, capsys
):
    tool.Play.create(tool.find_case(SCENARIO), folder, "Offline check.", models.factory, records)
    monkeypatch.setattr(tool, "current_folder", lambda: folder)
    monkeypatch.setattr(sys, "argv", ["play.py", "step", "Out For Delivery", "--holder", "driver"])
    with pytest.raises(SystemExit) as stopped:
        tool.main()
    assert stopped.value.code == 2
    assert "Refused:" in capsys.readouterr().err


class StandInPeople:
    """M145 offline: answers like a model-played person, without a model call."""

    def __init__(self, replies):
        self.replies_left, self.seen, self.replies, self.cost = list(replies), [], 0, 0

    def can_reply(self):
        return self.replies < tool.played.MAX_REPLIES

    async def answer(self, role, sheet, conversation, now, known_on=None):
        self.seen.append(
            {
                "role": role,
                "sheet": sheet,
                "conversation": conversation,
                "now": now,
                "known_on": known_on,
            }
        )
        self.replies += 1
        return self.replies_left.pop(0)


def test_auto_answers_from_each_sheet_and_records_who_answered(folder, models, records):
    started(folder, models, records)
    models.queue("decide", step("wait"))
    people = StandInPeople(["Nobody answered when I called.", None])
    said = asyncio.run(again(folder, models).auto(people))
    assert said[0].startswith("[Parcel holder (model) said]")
    first = people.seen[0]
    sheet = tool.find_case(SCENARIO)["people"]["driver"]
    assert first["role"] == "Parcel holder" and first["sheet"] == sheet
    assert "true_cause" not in json.dumps(first) and first["now"]
    # The facts' own day goes with them, so "tomorrow" on the sheet is read from the start.
    begun = datetime.fromisoformat(again(folder, models).meta["started_clock"])
    assert first["known_on"] == tool.local_now(begun)
    assert "What happened when you called?" in first["conversation"][-1]["wasel_said"]
    assert any(e["who"] == "Parcel holder said" for e in again(folder, models).transcript())
    # The merchant's message needed no answer (None): it is handled, not asked again.
    assert said[-1] == "[Merchant (model) did not reply]"
    assert asyncio.run(again(folder, models).auto(StandInPeople([]))) == []
    status = again(folder, models).status()
    assert "Model-played people: 2 replies" in status


def test_auto_stops_at_the_reply_limit(folder, models, records, monkeypatch):
    play = started(folder, models, records)
    monkeypatch.setattr(tool.played, "MAX_REPLIES", 0)
    assert asyncio.run(play.auto(StandInPeople(["unused"]))) == []


def test_auto_stops_once_its_until_check_is_true(folder, models, records):
    """The scorecard stops people answering at a story's stopping point (2026-11-21 baseline:
    the model-played manager answered the report in the same pass)."""
    started(folder, models, records)
    models.queue("decide", step("wait"))
    people = StandInPeople(["Nobody answered when I called.", "unused"])
    said = asyncio.run(again(folder, models).auto(people, until=lambda: people.replies >= 1))
    assert len(people.seen) == 1 and said[0].startswith("[Parcel holder (model) said]")
    nobody = StandInPeople(["unused"])
    assert asyncio.run(again(folder, models).auto(nobody, until=lambda: True)) == []
    assert nobody.seen == []


def test_played_people_give_every_relevant_fact_and_never_repeat_a_decision():
    """2026-11-21 baseline: people withheld or denied facts their sheet gives."""
    prompt = tool.played.PROMPT
    assert "give every fact in what you know that bears on that matter" in prompt
    assert "Say you do not know only for things what you know does not cover" in prompt
    assert "answer only what you know covers" not in prompt
    assert "never give it again" in prompt and "Never make up a fact" in prompt
    # 2026-11-21 runs: merchants said "I can't ask them", which no sheet says.
    assert "Never invent that you cannot do something" in prompt
    # 2026-11-21 rerun: sheets rarely cover the details check, and "I can't confirm" replies
    # sent the agent chasing details nobody disputed.
    assert "say they\n  match what you have" in prompt and "Do not say you cannot confirm" in prompt


def test_played_people_read_sheet_times_from_the_day_the_facts_describe():
    """2026-11-21: a driver told "tomorrow at 10:00" denied it the next day, reading
    "tomorrow" from now."""
    people = tool.played.ModelPeople.__new__(tool.played.ModelPeople)  # no settings, no calls
    people.replies = 0
    prompts = []

    async def call(system, user):
        prompts.append(system)
        return {"reply": "ok"}

    people._call = call
    sheet = {"language": "English", "facts": "Tomorrow at 10:00 you call.", "behaviour": "Short."}
    begun = "Thursday 2026-11-26 10:15"
    asyncio.run(people.answer("Driver", sheet, [], "Friday 2026-11-27 10:30", known_on=begun))
    asyncio.run(people.answer("Driver", sheet, [], "Friday 2026-11-27 10:30"))
    assert "true at Thursday 2026-11-26 10:15" in prompts[0] and "not from now" in prompts[0]
    assert "has happened once that time is" in prompts[0]
    assert "situation when the conversation starts" in prompts[1]


def test_saved_model_inputs_reach_the_run_record_on_finish(folder, models, records, monkeypatch):
    """Owner, 2026-11-20: R197 lost its model inputs; `--save-inputs` keeps every one."""
    play = tool.Play.create(
        tool.find_case(SCENARIO),
        folder,
        "Offline check.",
        models.factory,
        records,
        save_inputs=True,
    )
    assert play.meta["save_inputs"] is True
    # Scripted models stand in for the live model class; restored after the test.
    monkeypatch.setattr(Script, "complete", Script.complete)
    tool.save_model_inputs(folder, "reply holder", model_class=Script)
    tool.save_model_inputs(folder, "reply holder", model_class=Script)  # patched once only
    models.queue(
        "decide",
        step("ask", ask=[ask("parcel_holder", "What happened when you called?")]),
        step("ask", ask=[ask("merchant", "What did the customer tell you?")]),
        step("wait"),
    )
    asyncio.run(play.open_case())
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("holder", "It rang."))
    saved = json.loads((folder / tool.MODEL_INPUTS).read_text(encoding="utf-8"))
    calls = sum(len(script.seen) for script in models.m.values())
    assert len(saved) == calls > 0
    assert all(entry["command"] == "reply holder" for entry in saved)
    assert all(m["role"] != "system" for entry in saved for m in entry["messages"])
    assert "It rang." in json.dumps(saved, ensure_ascii=False)

    play.finish("What the run showed.")
    [path] = (records / "runs").glob(f"{play.meta['run_id']}-*/manifest.json")
    assert json.loads((path.parent / tool.MODEL_INPUTS).read_text(encoding="utf-8")) == saved
    manifest = json.loads(path.read_text(encoding="utf-8"))
    assert manifest["model_inputs_saved"] is True
    evidence = json.loads((path.parent / "evidence.json").read_text(encoding="utf-8"))
    assert evidence["case_state"] == play._case_state()
    assert evidence["company_record"]["orders"][0]["number"] == play.meta["order_number"]


def test_a_play_without_saved_inputs_says_so_in_the_record(folder, models, records):
    play = started(folder, models, records)
    play.finish("What the run showed.")
    [path] = (records / "runs").glob(f"{play.meta['run_id']}-*/manifest.json")
    assert json.loads(path.read_text(encoding="utf-8"))["model_inputs_saved"] is False
    assert not (path.parent / tool.MODEL_INPUTS).exists()
    assert (path.parent / "evidence.json").is_file()


def test_every_paid_command_of_a_saving_play_saves_its_inputs(
    folder, models, records, monkeypatch, capsys
):
    started(folder, models, records)
    play = tool.Play(folder, models.factory)
    play.meta["save_inputs"] = True
    play.save()
    labels = []
    monkeypatch.setattr(tool, "prepare_live", lambda *args: None)
    monkeypatch.setattr(tool, "log_model_errors", lambda *args: None)
    monkeypatch.setattr(tool, "save_model_inputs", lambda where, label: labels.append(label))
    monkeypatch.setattr(tool, "current_folder", lambda: folder)
    monkeypatch.setitem(tool.FACTORIES, "investigation", models.factory)
    models.queue("decide", step("wait"), step("wait"))
    for argv in (["reply", "holder", "It rang."], ["wait", "--hours", "1"]):
        monkeypatch.setattr(sys, "argv", ["play.py", *argv])
        tool.main()
    assert labels == ["reply holder", "wait --hours 1.0"]

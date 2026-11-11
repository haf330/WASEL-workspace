"""Offline checks of the split design, with every model call scripted: no key, no paid calls.

    uv run --project WASEL pytest experiments/coordination-chain/split/test_split.py -q
"""

import asyncio
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "experiments/coordination-play"))
import play as tool
import split
from wasel_core.geography.execution import DependencyFailure, GeographicLimits

SCENARIO = "phone-label-wrong-nobody-answers"


class Script:
    def __init__(self, default=None):
        self.replies, self.seen, self.default = [], [], default

    async def complete(self, messages, context):
        self.seen.append(json.loads(messages[-1]["content"]))
        if self.replies:
            reply = self.replies.pop(0)
        elif self.default is not None:
            reply = self.default
        else:
            raise AssertionError("No scripted reply left")
        if isinstance(reply, Exception):
            raise reply
        return json.dumps(reply, ensure_ascii=False)


class Models:
    def __init__(self):
        self.m = {name: Script() for name in split.SCHEMAS}
        self.m["read_confirmation"].default = {"status": "confirmed", "corrections": []}
        self.m["read_reply"].default = {"said": [], "replaces": [], "points": [], "asks_us": None}

    def factory(self, store, messaging, company, policy, clock):
        return split.split_coordinator(
            store, messaging, company, policy, clock,
            actor_reference=tool.probe.ACTOR,
            calls=split.Calls(self.m),
            limits=GeographicLimits(model_attempts=500, total_seconds=600),
            allowance=None,
        )

    def queue(self, name, *replies):
        self.m[name].replies.extend(replies)


def step(next_step, **fields):
    return {"thinking": "Scripted reasoning.", "cause": {"state": "open", "text": None}, "next": next_step,
            "why": "Because.", "check": None, "message": None, "closing": None, **fields}


def ask(role, need="What happened on the call?", kind="question", share=None):
    return step("ask", message={"role": role, "kind": kind, "need": need, "share": share,
                                "points": [{"text": need[:60], "purpose": "cause"}]})


def tell(role, need, kind="answer"):
    return step("tell", message={"role": role, "kind": kind, "need": need})


def text(words, arabic=None):
    return {"text": words, "arabic_text": arabic}


REPORT = {
    "problem_clear": True, "where_it_stands": "The customer works nights.", "record_errors": ["Wrong Number does not fit."],
    "suggestion": "Deliver in the evening.", "why": "They sleep mornings.", "if_no_response": None,
}


@pytest.fixture
def models():
    return Models()


REAL_CHECKLISTS = split.CHECKLISTS


@pytest.fixture(autouse=True)
def no_checklist(monkeypatch):
    """Checks written before stage three run without checklists; `checklists` puts the real ones back."""
    monkeypatch.setattr(split, "CHECKLISTS", {"general": [], "way_forward": [], "reasons": {}})


@pytest.fixture
def checklists(monkeypatch):
    monkeypatch.setattr(split, "CHECKLISTS", REAL_CHECKLISTS)


@pytest.fixture
def folder(tmp_path):
    return tmp_path / "state"


def started(folder, models, tmp_path, second=None):
    play = tool.Play.create(tool.find_case(SCENARIO), folder, "Offline check.", models.factory,
                            tmp_path / "records", agent="split", second=second)
    models.queue("decide", ask("parcel_holder"))
    models.queue("write_message", text("What happened on the call?", "ماذا حدث؟"))
    asyncio.run(play.open_case())
    return play


def again(folder, models):
    return tool.Play(folder, models.factory)


def sent_to(play, label):
    return [entry["text"] for entry in play.transcript() if entry["who"] == f"To {label}"]


def test_the_start_confirms_details_with_everyone_and_asks_one_person(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    [holder] = sent_to(play, "Parcel holder")
    [merchant] = sent_to(play, "Merchant")
    for message in (holder, merchant):
        assert "please check these details" in message and "03 765432" in message
        assert "يرجى التحقق" in message
    assert "What happened on the call?" in holder and "What happened" not in merchant
    for message in (holder, merchant):
        assert message.startswith("SIMULATED - no real delivery\nOrder ")
    view = models.m["decide"].seen[0]
    assert view["stage"] == "investigating" and view["now_local"]
    assert "usually_means" not in view["holder_on_record"]  # removed 2026-11-09: it pushed the parcel question
    assert "recorded_at_local" in view["case"]["current_order"]["steps"][0]


def test_the_writer_gets_only_what_the_deciding_step_shares(folder, models, tmp_path):
    started(folder, models, tmp_path)
    brief = models.m["write_message"].seen[0]
    assert brief["share"] is None and brief["kind"] == "question" and "case" not in brief
    assert brief["points"] == ["What happened on the call?"]
    assert "ask exactly what `points` lists, each once, and nothing else" in split.PROMPT["write_message"]


def test_a_question_to_someone_who_has_not_answered_is_held(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    play.save()
    models.queue("decide", ask("merchant", "When can the customer be reached?"), step("wait"))
    later = again(folder, models)
    asyncio.run(later.reply("holder", "It rang, nobody answered."))
    assert "HELD" in later.trace()
    assert len(sent_to(later, "Merchant")) == 1
    later.save()
    models.queue("decide", ask("merchant", "When can the customer be reached?"))
    models.queue("write_message", text("When can the customer be reached?"))
    last = again(folder, models)
    asyncio.run(last.reply("merchant", "Details are right."))
    assert models.m["decide"].seen[-1]["held_for_you"][0]["to"] == "merchant"
    assert "When can the customer be reached?" in sent_to(last, "Merchant")[-1]


def confirmed(play, models):
    """Code refuses a report while anyone still owes a reply, so the merchant confirms first."""
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("merchant", "Details are right."))


def test_a_report_waits_for_replies_still_owed(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    models.queue("decide", step("report"), step("wait"))
    asyncio.run(play.reply("holder", "It rang, nobody answered."))
    assert "Still waiting for a reply from merchant" in models.m["decide"].seen[-1]["not_done"][0]


def test_the_report_reaches_the_manager(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    confirmed(play, models)
    models.queue("decide", step("report"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "It rang, nobody answered."))
    [report] = sent_to(play, "Branch Manager")
    assert "Where it stands:" in report and "Reply with what should happen." in report
    assert "Errors on the record:" in report
    # Exact words stay in the case record for the writer, not repeated in the report (judged plan, 2026-11-08).
    assert "Who said what:" not in report and "What happened:" not in report
    said = [entry["words"] for entry in models.m["write_report"].seen[-1]["everything_said"]]
    assert "It rang, nobody answered." in said


def read(*said, replaces=(), points=(), asks_us=None):
    return {"said": [{"text": words, "of": of} for words, of in said], "replaces": list(replaces),
            "points": [{"id": i, "answered": a} for i, a in points], "asks_us": asks_us}


def test_what_people_said_is_kept_by_code_and_reaches_the_report(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    confirmed(play, models)
    models.queue("read_reply", read(("The phone rang and nobody answered", "self"), points=[("Q1", True)]))
    models.queue("decide", step("report"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "It rang, nobody answered."))
    [report] = sent_to(play, "Branch Manager")
    assert "What each person said:\n- Parcel holder: The phone rang and nobody answered." in report
    assert "Where each person stands:" not in report
    seen = models.m["write_report"].seen[-1]
    assert seen["facts"][-1]["said"] == "The phone rang and nobody answered" and "people_states" not in seen
    assert "Keep it. The number is correct." in [entry["words"] for entry in seen["everything_said"]]


def test_the_next_step_sees_the_facts_and_what_was_asked(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    models.queue("read_reply", read(("The customer told the merchant they were at work", "customer")))
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("merchant", "Details are right. The customer says they were at work."))
    seen = models.m["decide"].seen[-1]
    assert seen["facts"][-1] == {"id": seen["facts"][-1]["id"], "from": "merchant",
                               "about": "what the customer said or did, as this person passed it on",
                               "said": "The customer told the merchant they were at work"}
    [point] = seen["asked"]
    assert point["to"] == "parcel_holder" and point["state"] == "waiting" and point["id"] == "Q1"
    read_input = models.m["read_reply"].seen[-1]
    assert read_input["from"] == "merchant" and read_input["asked_points"] == []
    models.queue("read_reply", read(("It rang", "self"), points=[("Q1", True), ("Q9", True)]))
    models.queue("decide", ask("merchant", "When can the customer be reached?"))
    models.queue("write_message", text("When can the customer be reached?"))
    asyncio.run(play.reply("holder", "It rang."))
    assert models.m["read_reply"].seen[-1]["asked_points"][0]["id"] == "Q1"
    assert [p["state"] for p in models.m["decide"].seen[-1]["asked"]] == ["answered"]


def test_a_correction_replaces_only_the_same_persons_entry(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    models.queue("read_reply", read(("The merchant spoke to the customer today", "self")))
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("merchant", "I spoke to the customer today."))
    first = models.m["decide"].seen[-1]["facts"][-1]["id"]
    models.queue("read_reply", read(("It rang twice", "self"), replaces=[first]))
    models.queue("decide", ask("merchant", "When can the customer be reached?"))
    models.queue("write_message", text("When can the customer be reached?"))
    asyncio.run(play.reply("holder", "It rang twice."))
    kept = [fact["said"] for fact in models.m["decide"].seen[-1]["facts"]]
    assert "The merchant spoke to the customer today" in kept  # another person's entry cannot be replaced
    models.queue("read_reply", read(("The merchant has not spoken to the customer", "self"), replaces=[first],
                                    asks_us="When will it be delivered?"))
    models.queue("decide", ask("parcel_holder", "Which number did you call?"))
    models.queue("write_message", text("Which number did you call?"))
    asyncio.run(play.reply("merchant", "Sorry, I have not spoken to them. When will it be delivered?"))
    seen = models.m["decide"].seen[-1]
    kept = [fact["said"] for fact in seen["facts"]]
    assert "The merchant spoke to the customer today" not in kept
    assert "The merchant has not spoken to the customer" in kept
    assert seen["questions_to_you"] == [{"from": "merchant", "question": "When will it be delivered?"}]


def test_a_question_names_its_points_and_never_more_than_two(folder, models, tmp_path):
    from pydantic import ValidationError
    play = started(folder, models, tmp_path)
    bare = ask("merchant", "When can the customer be reached?")
    bare["message"]["points"] = []
    models.queue("decide", bare, step("wait"))
    asyncio.run(play.reply("holder", "It rang."))
    assert len(sent_to(play, "Merchant")) == 1  # only the confirmation: the question was refused
    refused = models.m["decide"].seen[-1]["not_done"]
    assert refused == ["Give the one or two things you ask in message.points, a few words each."]
    three = ask("merchant")
    three["message"]["points"] = [{"text": x, "purpose": "cause"} for x in "abc"]
    with pytest.raises(ValidationError):
        split.DecideStep.model_validate(three)


def reported(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    confirmed(play, models)
    models.queue("decide", step("report"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "It rang, nobody answered."))
    return play


def test_while_the_report_is_with_the_manager_questions_are_answered_and_asking_is_refused(folder, models, tmp_path):
    play = reported(folder, models, tmp_path)
    models.queue("decide", ask("merchant", "Anything else?"), tell("merchant", "It is with the branch."), step("wait"))
    models.queue("write_message", text("It is with the branch now."))
    asyncio.run(play.reply("merchant", "Any news?"))
    assert models.m["decide"].seen[-2]["not_done"] == ["At stage report_with_manager only tell and wait are allowed."]
    assert "It is with the branch now." in sent_to(play, "Merchant")[-1]


def test_an_approval_closes_for_some_and_asks_whoever_must_act(folder, models, tmp_path):
    play = reported(folder, models, tmp_path)
    models.queue("read_decision", {"kind": "approve", "quote": "Approve, deliver at 7pm",
                                   "what_happens": "Deliver at 7pm.", "who_must_act": ["parcel_holder"]})
    models.queue("write_message", text("The branch decided to deliver at 7pm. The case is closed on our side."),
                 text("The branch decided you deliver at 7pm.", "قرر الفرع التسليم الساعة 7."))
    asyncio.run(play.reply("manager", "Approve, deliver at 7pm"))
    assert "closed on our side" in sent_to(play, "Merchant")[-1]
    assert "Will you do this?" in sent_to(play, "Parcel holder")[-1]
    assert play.status().startswith("Scenario") and "open" in play.status()
    models.queue("read_follow_through", {"answer": "will_apply", "quote": "yes I will"})
    asyncio.run(play.reply("holder", "yes I will"))
    assert "closed" in play.status().splitlines()[1]


def test_a_decline_sends_closings_and_closes(folder, models, tmp_path):
    play = reported(folder, models, tmp_path)
    models.queue("read_decision", {"kind": "decline", "quote": "Decline, I will handle it",
                                   "what_happens": "The branch handles it.", "who_must_act": []})
    models.queue("write_message", text("The case is closed on our side."), text("The case is closed on our side.", "أُغلقت."))
    asyncio.run(play.reply("manager", "Decline, I will handle it"))
    assert "closed" in play.status().splitlines()[1]
    assert sent_to(play, "Merchant")[-1].endswith("The case is closed on our side.")


def test_a_manager_task_sends_the_agent_back_to_work(folder, models, tmp_path):
    play = reported(folder, models, tmp_path)
    models.queue("read_decision", {"kind": "task", "quote": "Ask the merchant for the exact hours first",
                                   "task": "Ask the merchant for the exact hours."})
    models.queue("decide", ask("merchant", "What hours is the customer home?"))
    models.queue("write_message", text("What hours is the customer home?"))
    asyncio.run(play.reply("manager", "Ask the merchant for the exact hours first"))
    view = models.m["decide"].seen[-1]
    assert view["manager_instruction"] == "Ask the merchant for the exact hours." and view["stage"] == "investigating"
    assert "What hours" in sent_to(play, "Merchant")[-1]


def test_an_unclear_manager_reply_gets_one_question(folder, models, tmp_path):
    play = reported(folder, models, tmp_path)
    models.queue("read_decision", {"kind": "unclear", "question_to_manager": "Deliver or return?"})
    models.queue("write_message", text("Should it be delivered in the evening, or returned?"))
    asyncio.run(play.reply("manager", "hmm"))
    assert "delivered in the evening" in sent_to(play, "Branch Manager")[-1]


def test_a_corrected_detail_reaches_the_case_file(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    models.queue("read_confirmation", {"status": "corrected",
                                       "corrections": [{"field": "customer_phone", "their_value": "03 111222"}]})
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("merchant", "The number is wrong, it is 03 111222"))
    [merchant] = [c for c in models.m["decide"].seen[-1]["confirmations"] if c["role"] == "merchant"]
    assert merchant["status"] == "corrected" and merchant["corrections"][0]["their_value"] == "03 111222"
    assert merchant["phones_they_wrote_match_record"] == [False]


def test_reminders_are_written_by_the_model(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    models.queue("write_message", text("Just checking on this: what happened on the call?", "فقط للتذكير."),
                 text("Just checking: are these details right?"))
    asyncio.run(play.wait(3))
    assert any("Just checking on this" in m for m in sent_to(play, "Parcel holder"))
    assert models.m["write_message"].seen[-1]["kind"] == "reminder"


def test_a_reminder_falls_back_to_fixed_text_if_the_model_fails(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    models.queue("write_message", DependencyFailure("provider_unavailable"),
                 DependencyFailure("provider_unavailable"))
    asyncio.run(play.wait(3))
    assert any(m.startswith("SIMULATED - no real delivery\nReminder about order") or "Reminder about order" in m
               for m in sent_to(play, "Parcel holder"))


def test_two_cases_for_one_merchant_both_open(folder, models, tmp_path):
    models.queue("decide", ask("parcel_holder"), ask("parcel_holder", "What did the customer say?"))
    models.queue("write_message", text("What happened on the call?", "ماذا حدث؟"),
                 text("What did the customer say?", "ماذا قال الزبون؟"))
    play = tool.Play.create(tool.find_case(SCENARIO), folder, "Offline check.", models.factory,
                            tmp_path / "records", agent="split", second=tool.find_case("refused-really-postponed"))
    asyncio.run(play.open_case())
    assert len(play.case_ids) == 2 and play.meta["second_order_number"]
    assert "Second order, same merchant and driver" in play.briefing()
    # Each order gets its own confirmation, so the merchant receives two.
    assert sum("please check these details" in m for m in sent_to(play, "Merchant")) == 2


def test_a_question_waits_while_another_question_is_unanswered(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    models.queue("decide", ask("merchant", "When can the customer be reached?"), step("wait"))
    asyncio.run(play.reply("merchant", "Details are right."))
    refusal = models.m["decide"].seen[-1]["not_done"][0]
    assert refusal.startswith("Your question to parcel_holder is still unanswered")
    assert len(sent_to(play, "Merchant")) == 1


def test_a_confirmation_alone_does_not_hold_a_question(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    models.queue("decide", ask("parcel_holder", "Which number did you call?"))
    models.queue("write_message", text("Which number did you call?", "أي رقم اتصلت؟"))
    asyncio.run(play.reply("holder", "It rang."))
    assert "Which number did you call?" in sent_to(play, "Parcel holder")[-1]


def test_the_prompts_treat_a_recorded_reason_as_a_label_and_never_ask_for_proof():
    assert "it may be right, incomplete or wrong, so it is a starting point, not evidence" in split.PROMPT["decide"]
    assert "Never ask someone to prove, back up or repeat" in split.PROMPT["decide"]


def test_an_answer_needs_something_they_wrote(folder, models, tmp_path):
    play = tool.Play.create(tool.find_case(SCENARIO), folder, "Offline check.", models.factory,
                            tmp_path / "records", agent="split")
    models.queue("decide", tell("parcel_holder", "The reason is only a label."), ask("parcel_holder"))
    models.queue("write_message", text("What happened on the call?", "ماذا حدث؟"))
    asyncio.run(play.open_case())
    assert models.m["decide"].seen[-1]["not_done"] == [
        "parcel_holder has not written anything to answer. Tell them nothing."
    ]


def test_thinking_is_the_first_and_only_scratchpad_with_no_limit():
    schema = split.DecideStep.model_json_schema()
    assert next(iter(schema["properties"])) == "thinking" and "situation" not in schema["properties"]
    assert "maxLength" not in schema["properties"]["thinking"]
    decide = split.PROMPT["decide"]
    assert "`thinking` is your scratchpad" in decide and "`so_far`" not in decide
    assert "You do not retell the case or keep these lists: reason from them." in decide


def test_closing_messages_go_out_as_written_and_the_case_closes(folder, models, tmp_path):
    play = reported(folder, models, tmp_path)
    models.queue("read_decision", {"kind": "decline", "quote": "Decline, I will handle it",
                                   "what_happens": "The branch handles it.", "who_must_act": []})
    models.queue("write_message", text("Closed A."), text("Closed B.", "مغلق."))
    asyncio.run(play.reply("manager", "Decline, I will handle it"))
    assert "flagged" not in play.status() and "closed" in play.status().splitlines()[1]
    assert sent_to(play, "Merchant")[-1].endswith("Closed A.")


def test_someone_who_has_not_confirmed_is_asked_again(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    models.queue("read_confirmation", {"status": "not_addressed", "corrections": []})
    confirmed(play, models)
    models.queue("read_confirmation", {"status": "not_addressed", "corrections": []})
    models.queue("decide", ask("parcel_holder", "When did you call?"))
    models.queue("write_message", text("When did you call? Please also confirm the details we sent.", "متى اتصلت؟"))
    asyncio.run(play.reply("holder", "It rang, nobody answered."))
    assert models.m["write_message"].seen[-1]["also_ask_to_confirm"] is True


def test_someone_asked_to_act_is_not_told_the_case_is_closed():
    assert split._without_closed("The branch decided you deliver at 7pm. The case is closed on our side.") == (
        "The branch decided you deliver at 7pm."
    )
    assert "Routine work that follows anyway" in split.PROMPT["read_decision"]




def test_the_live_setup_uses_luna_for_every_call_and_has_no_reviewer():
    coordinator = tool.split_factory(None, None, None, None, None)
    models = coordinator.calls.models
    assert not any(name.startswith("review") for name in models)
    assert not any(name.startswith("review") for name in split.PROMPT)
    assert all("luna" in model.endpoint.model for model in models.values())


def test_the_deciding_step_weighs_whole_scenarios_and_retries_only_on_a_change():
    prompt = split.PROMPT["decide"]
    assert "several truly different stories of what really happened, each covering the whole situation, explaining what your thinking leaves unexplained" in prompt
    assert "a story may suppose an error in an account or the record" in prompt
    assert "first a story in which everyone's account is true as they meant it" in prompt
    assert "write a story in which that claim is false" not in prompt
    assert "Each `would_show` that someone you can reach could answer goes into `open_questions`; a guess does not answer it." in prompt
    assert "Do not settle on a story here: the scenarios do that." in prompt
    assert "Two stories that would give the same answer to every question you could ask are one story" in prompt
    assert "Your private guesses stay in scenarios." in prompt
    assert "A failed attempt is not explained until you know why it failed" in prompt
    assert "Ask each person for their full first-hand account: what exactly they saw, heard, did, or were told." in prompt
    assert "People usually tell you the truth as they know it." in prompt
    fields = list(split.DecideStep.model_json_schema()["properties"])
    assert fields[:3] == ["thinking", "scenarios", "most_plausible"] and "situation" not in fields


SCENARIO_A = {"story": "The parcel never left.", "fits": "No call.", "does_not_fit": "The record.",
              "would_show": "Asking where the parcel is.", "plausibility": "high"}


def test_the_next_step_sees_the_last_scenarios(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    models.queue("decide", step("wait", scenarios=[SCENARIO_A], most_plausible="The parcel never left."))
    asyncio.run(play.reply("merchant", "Details are right."))
    models.queue("decide", ask("merchant", "When can the customer be reached?"))
    models.queue("write_message", text("When can the customer be reached?"))
    asyncio.run(play.reply("holder", "It rang."))
    last = models.m["decide"].seen[-1]["your_last_scenarios"]
    assert last["scenarios"][0]["story"] == "The parcel never left."
    assert last["most_plausible"] == "The parcel never left."


def test_the_deciding_step_builds_on_corrections_and_asks_what_each_answer_leaves_unknown():
    prompt = split.PROMPT["decide"]
    assert "A correction replaces only what it changes" in prompt
    assert "ask what it now leaves unknown, and who could tell" not in prompt  # folded into the situation (2026-11-09)
    assert "have what it physically depends on, such as someone able to act and a customer who can receive" in prompt


def test_no_rule_or_message_casts_doubt():
    decide, writer = split.PROMPT["decide"], split.PROMPT["write_message"]
    assert "Doubt only when" not in decide
    assert "put the other account to them" not in decide
    assert "never put one person's account to another" in decide
    assert "Doubt only when" not in split.PROMPT["write_report"]
    assert "never say or imply, in a message, that an account or the record is untrue, unreliable or unverified" in decide
    assert "never ask whether what someone said is true" in writer


def test_the_deciding_step_keeps_open_questions_and_ways_forward_but_no_states():
    way = split.WayForward.model_json_schema()["properties"]
    assert set(way) == {"outcome", "has", "needs", "missing", "blocked_by"}
    fields = list(split.DecideStep.model_json_schema()["properties"])
    assert fields.index("open_questions") < fields.index("ways_forward") < fields.index("next")
    assert not {"parcel", "states", "differences", "learned", "means", "still_need"} & set(fields)
    assert not hasattr(split, "PersonState") and not hasattr(split, "Situation")
    assert "**What code keeps for you.**" in split.PROMPT["decide"]
    assert "`states`:" not in split.PROMPT["decide"] and "`differences`:" not in split.PROMPT["decide"]
    assert set(split.ReplyRead.model_json_schema()["properties"]) == {"said", "replaces", "points", "asks_us", "parcel_with_them"}
    reader = split.PROMPT["read_reply"]
    assert "add nothing, interpret nothing, and judge nothing" in reader
    assert "Something added to an earlier entry replaces nothing, and so does a later attempt or event" in reader


QUESTION = {"id": "Q1", "question": "What happened to the parcel after the attempt?",
            "ask": {"role": "parcel_holder", "holder_step": None}, "why": "Shows where it can leave from."}
DIFFERENCE = {"first": {"source": "parcel_holder", "text": "Probably at the warehouse"},
              "second": {"source": "record", "text": "With the driver"}}
WAY = {"outcome": "Deliver tomorrow.", "has": ["The customer wants it."], "needs": [], "missing": ["Q1"]}


def test_the_parcel_and_ways_forward_carry_to_the_next_step_and_the_report(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    models.queue("decide", step("wait", open_questions=[QUESTION], ways_forward=[WAY]))
    asyncio.run(play.reply("merchant", "Details are right."))
    models.queue("decide", step("report", open_questions=[QUESTION], ways_forward=[WAY]))
    models.queue("write_report", {**REPORT, "differences": [DIFFERENCE]})
    asyncio.run(play.reply("holder", "It is still at the warehouse."))
    seen = models.m["decide"].seen[-1]
    assert "parcel_state" not in seen and "differences" not in seen and "people_states" not in seen
    assert seen["ways_forward"][0]["missing"] == ["Q1"] and seen["open_questions"][0]["id"] == "Q1"
    [report] = sent_to(play, "Branch Manager")
    assert "Where the parcel is:" not in report
    assert "Where accounts differ:\n- Parcel holder: Probably at the warehouse. Record: With the driver." in report
    assert "Still open:\n- What happened to the parcel after the attempt?" in report


def test_role_limits_reach_every_call_that_assigns_or_asks(folder, models, tmp_path):
    play = reported(folder, models, tmp_path)
    assert models.m["decide"].seen[-1]["role_limits"]["parcel_holder"]["cannot"]
    assert models.m["write_message"].seen[-1]["role_limits"] == split.ROLES
    assert models.m["write_report"].seen[-1]["role_limits"] == split.ROLES
    models.queue("read_decision", {"kind": "decline", "quote": "Decline", "what_happens": "Branch handles it.",
                                   "who_must_act": []})
    models.queue("write_message", text("Closed A."), text("Closed B.", "مغلق."))
    asyncio.run(play.reply("manager", "Decline"))
    assert models.m["read_decision"].seen[-1]["role_limits"] == split.ROLES
    assert "arrange, schedule or assign a delivery, a route, a driver or a return" in split.ROLES["parcel_holder"]["cannot"]


def test_the_case_file_says_who_owes_only_the_confirmation(folder, models, tmp_path):
    play = tool.Play.create(tool.find_case(SCENARIO), folder, "Offline check.", models.factory,
                            tmp_path / "records", agent="split")
    models.queue("decide", ask("merchant", "When can the customer receive?"))
    models.queue("write_message", text("When can the customer receive?"))
    asyncio.run(play.open_case())
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("merchant", "Details are right. I do not know yet."))
    waiting = {w["role"]: w["owes"] for w in models.m["decide"].seen[-1]["waiting_for"]}
    assert waiting["parcel_holder"].startswith("only the order-details confirmation")


def test_the_goal_and_order_of_questions_put_understanding_first():
    decide = split.PROMPT["decide"]
    assert "Your goal is to find out what happened and what each person can do" in decide
    assert "**Choosing your next action.** Use your judgment: this is the usual shape, not a fixed order." in decide
    assert "or that matters whichever is true" not in decide and "**When accounts differ.**" not in decide
    assert "unless a story you are weighing depends on it" in decide
    assert "Nobody promises or asks for a delivery time" in decide
    assert "Never write or imply that an account is untrue, unproven or unconfirmed." in split.PROMPT["write_report"]
    assert "so do not ask it yourself" in split.PROMPT["write_message"]


def test_whoever_gave_the_reason_is_heard_first_and_accounts_are_written_plainly():
    decide, report = split.PROMPT["decide"], split.PROMPT["write_report"]
    assert "hear their full first-hand account before going to others" in decide
    assert "in plain English, as they meant it" in split.PROMPT["read_reply"]
    assert "is their account: write it as theirs" in report and "is fact" not in report
    assert "say where the parcel is, as far as they know" in split.ROLES["parcel_holder"]["can"]  # restored in the 2026-11-09 review


def test_rescheduling_stays_with_the_manager_and_answers_keep_their_plain_meaning():
    decide = split.PROMPT["decide"]
    assert "including whether, when and by whom the parcel is delivered again: you may ask whether someone can do something within the same outing" in decide
    assert "never ask for a preferred time" in decide and "pass it on as given" in decide
    assert "Do not ask a parcel holder whether or when they could deliver" not in decide  # removed 2026-11-09: more room
    assert "Read each answer for what it plainly means" in decide
    assert "A correction replaces only what it changes: keep everything else they told you" in decide
    holder = split.ROLES["parcel_holder"]
    assert not any("could deliver at a given time" in item for item in holder["can"])
    assert not any("whether or when they could deliver" in item for item in split.ROLES["wasel"]["cannot"])
    assert any(item.startswith("say whether they could deliver within the same outing") for item in holder["can"])
    assert "say what the customer or anyone else told them" in holder["can"]
    assert "arranging and rescheduling are the Branch Manager's" in split.PROMPT["write_report"]
    assert "still do not fit after looking for how both can be true" in split.PROMPT["write_report"]
    assert "A new delivery or its time is arranged by the manager" in split.PROMPT["read_decision"]


def test_the_writer_adds_nothing_and_conditions_stay_with_whoever_arranges():
    assert "Add no question or request of your own." in split.PROMPT["write_message"]
    decide = split.PROMPT["decide"]
    assert "A condition someone sets for how a way forward happens goes into that way forward's `needs`" in decide
    assert "you may ask whether someone can do something within the same outing" in decide


def test_states_are_case_specific_and_limits_stay_consistent():
    decide = split.PROMPT["decide"]
    assert "anything it changes in the record" not in decide and "and where the parcel is now" not in decide
    assert "such as deliver at a time" not in split.PROMPT["write_message"]
    assert "Null unless the suggestion waits on a reply" in split.PROMPT["write_report"]
    assert split.ContactRef.model_json_schema()["properties"]["role"]["enum"] == ["merchant", "parcel_holder"]
    assert "not by who has authority over the solution" in decide
    assert any("learns only what people and its tools tell it" in item for item in split.ROLES["wasel"]["cannot"])
    assert split.ROLES["branch_manager"]["can"][2] == "ask WASEL to ask the merchant or a parcel holder something first"


def test_way_forward_missing_must_name_an_open_question():
    import pytest
    from pydantic import ValidationError
    with pytest.raises(ValidationError):
        split.DecideStep.model_validate(step("wait", ways_forward=[WAY]))
    split.DecideStep.model_validate(step("wait", open_questions=[QUESTION], ways_forward=[WAY]))


def test_person_lines_end_with_one_full_stop(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("merchant", "Details are right."))
    models.queue("read_reply", read(("Says they called; no answer.", "self"), ("The customer was asleep", "customer")))
    models.queue("decide", step("report"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "It is still at the warehouse."))
    [report] = sent_to(play, "Branch Manager")
    assert "- Parcel holder: Says they called; no answer. From the customer: The customer was asleep." in report
    assert ".." not in report


def test_the_parts_of_the_case_are_linked_and_implied_events_stay_open():
    decide = split.PROMPT["decide"]
    assert "**Think first.**" in decide and "**Link what you know.**" not in decide
    assert decide.index("**Think first.**") < decide.index("**Weigh scenarios.**")
    fields = list(split.DecideStep.model_json_schema()["properties"])
    assert fields.index("thinking") < fields.index("scenarios")
    assert "a guess does not answer it" in decide
    assert "Asking for it is never re-asking or settling who is right" in decide


def test_the_last_thinking_reaches_the_next_step(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    models.queue("decide", step("wait", thinking="Nobody has said how it ended."))
    asyncio.run(play.reply("merchant", "Details are right."))
    models.queue("decide", ask("merchant", "When can the customer receive it?"))
    models.queue("write_message", text("When can the customer receive it?"))
    asyncio.run(play.reply("holder", "It rang."))
    seen = models.m["decide"].seen[-1]
    assert seen["your_last_thinking"] == "Nobody has said how it ended." and "your_last_situation" not in seen


def test_the_writer_phrases_the_need_instead_of_copying_it():
    writer = split.PROMPT["write_message"]
    assert "`need` is what the agent wants to find out or tell, not the words to send" in writer
    assert "Use `why` to see what is missing" in writer
    assert "When the question builds on something this person told you, you may first recall it, quoting their exact words." in writer
    assert "Never combine, reword or add to what they said." in writer
    assert "Do not do this in every message." in writer
    assert "Add no question or request of your own." in writer
    assert "Write `need` as what is missing and why it matters, in plain words." in split.PROMPT["decide"]


def test_the_case_file_says_each_thing_once(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("merchant", "Details are right."))
    seen = models.m["decide"].seen[-1]
    assert "now" not in seen and "not_yet_answered_by" not in seen and "now_local" in seen
    assert "current_holder" not in seen["people"]
    assert all("questions_left" not in (seen["people"].get(role) or {}) for role in ("merchant", "branch_manager"))
    assert not any(m["text"].startswith("SIMULATED") for m in seen["messages"])
    assert "waiting_for" in seen and "held_for_you" in seen


def test_the_cleanup_removed_case_examples_and_leftovers():
    decide = split.PROMPT["decide"]
    assert "the attempt, and why each person said" not in decide
    assert "such as where the parcel is now" not in decide and "such as \"probably\"" not in decide
    assert "Ask the Branch Manager for decisions, never for facts of the case." in decide
    assert "the parcel's place is the parcel's" not in split.PROMPT["write_message"]
    assert "returning the parcel to the branch is their normal job" not in split.PROMPT["read_decision"]
    assert "quotes in their original language" not in split.PROMPT["write_report"]
    assert "ask the Branch Manager for a decision" in split.ROLES["wasel"]["can"]


def test_differences_are_listed_once_by_the_report_writer_and_a_summary_stays_open():
    assert "each point where two accounts, or an account and the record, still do not fit" in split.PROMPT["write_report"]
    assert "including a full first-hand account where only a summary was given" in split.PROMPT["decide"]


def test_the_thinking_starts_from_the_last_thinking_and_the_new_facts():
    decide = split.PROMPT["decide"]
    assert "Start from `your_last_thinking`." in decide
    assert "say which open question they answer, what they explain or leave unfitting, and which way forward they move" in decide


def test_each_principle_is_said_once_near_the_top():
    decide = split.PROMPT["decide"]
    assert decide.index("**How you work.**") < decide.index("**Think first.**")
    for name in ("**Good faith.**", "**First-hand accounts.**", "**No doubt voiced.**", "**Roles.**", "**Build on what you had.**"):
        assert decide.count(name) == 1
    assert decide.count("first-hand account") <= 4
    assert decide.count("Start from `your_last_scenarios`") == 0 and "Each of these builds on its last value" not in decide


def test_a_full_stop_inside_a_closing_quote_ends_the_sentence():
    assert split._sentence('Step 2 reason: “Customer refused.”') == 'Step 2 reason: “Customer refused.”'
    assert split._sentence('They said "no".') == 'They said "no".'
    assert split._sentence("Nobody called") == "Nobody called."
    assert split._who({"role": "customer"}) == "Customer"
    assert "Leave out anything you list as a record error." in split.PROMPT["write_report"]


def test_times_are_never_asked_and_a_managers_if_then_is_a_decision():
    decide, report = split.PROMPT["decide"], split.PROMPT["write_report"]
    assert "Nobody promises or asks for a delivery time" in decide
    assert "that is their decision: start nothing new on what they said they will handle" in decide
    assert "aim to reach a report in a few messages" in decide
    assert "Never suggest or ask for a preferred delivery time" in report and "Give the customer's times" not in report
    assert "Add no contingency or extra step the case does not need." in report


def test_questions_are_plain_few_and_never_ask_how_someone_learned_something():
    decide, writer = split.PROMPT["decide"], split.PROMPT["write_message"]
    assert "Never ask when or how they learned something." in decide and "Never ask when or how they learned something." in writer
    assert "Once they have given what matters for the case, do not ask for more detail, or the same thing again." in decide
    assert "including what someone wants when their words or actions show it" in decide
    assert "at most two closely related things in one message" in decide
    assert split.Message.model_json_schema()["properties"]["points"]["maxItems"] == 2  # the writer asks only these
    assert "only what they need in order to answer, never more" in decide
    assert 'Never use words from the agent\'s instructions, such as "first-hand account"' in writer
    assert "Pass on what someone else said only when this person needs it to answer" in writer
    assert "The merchant does not need delivery facts, such as where the parcel is or who holds it" in decide
    assert "take it that the customer still wants it unless someone says otherwise, and do not ask" in decide


def test_later_deliveries_are_the_managers_and_no_immediate_fix_means_report():
    decide = split.PROMPT["decide"]
    assert "never plan it, or ask anyone which later day or time could work" in decide
    assert "when a fix cannot happen within the same outing, what remains is the Branch Manager's to arrange" in decide
    assert "the trip the parcel is already on before it goes back" in decide


def test_the_report_leads_with_the_cause():
    assert "Start with the cause, in plain words, as the accounts show it." in split.PROMPT["write_report"]


def test_a_record_error_is_explained_only_with_its_source():
    prompt = split.PROMPT["decide"]
    assert "A record error is explained only once you know where it came from." in prompt
    assert "look first at what your tools show, and ask a person only what no tool shows" in prompt


def test_the_report_writes_one_persons_statements_as_one_account():
    prompt = split.PROMPT["write_report"]
    assert "When one person's statements seem to differ, first look for how both can be true" in prompt
    assert "Set them side by side only if they still do not fit." in prompt


def test_a_recorded_reason_says_what_happened_not_why():
    prompt = split.PROMPT["decide"]
    assert "A recorded reason, even when an account repeats it, says what happened, not why" in prompt
    assert "Anything that failed has a cause even when nothing conflicts" in prompt


def test_a_same_outing_try_needs_a_change():
    assert "once something has changed that could make it work, but never arrange it" in split.PROMPT["decide"]


def test_the_situation_is_understood_only_with_why_things_failed():
    decide = split.PROMPT["decide"]
    assert "once the accounts explain what happened and why anything that failed did fail" in decide
    assert "3. Once the cause is stated, ask what a way forward still needs: first whether whoever would have to act can" in decide


def test_what_limits_someone_is_a_fact_to_ask():
    assert "What stopped something from working, or what limits someone, is still a fact of the case" in split.PROMPT["decide"]


def test_stories_give_a_cause_for_each_failure():
    assert "Stories that give no cause for a failure are not yet different enough." in split.PROMPT["decide"]


def test_a_way_forward_is_checked_for_what_could_rule_it_out_first():
    assert "a `condition` point before whoever would have to act has answered an `ability` point" in split.PROMPT["decide"]


def test_only_questions_that_could_change_something_are_asked():
    assert "when every likely story leads to the same next step, do not ask to tell them apart" in split.PROMPT["decide"]


def test_open_questions_hold_only_what_the_roles_allow():
    assert "Hold no question the roles do not let you ask, such as whether or when a delivery after this outing could work." in split.PROMPT["decide"]


def test_the_report_never_suggests_asking_about_a_later_delivery():
    assert "Never suggest asking anyone about a later delivery or which day or time could work" in split.PROMPT["write_report"]


def test_a_blocked_need_is_checked_for_other_ways():
    prompt = split.PROMPT["decide"]
    assert "For each need that is not met or is blocked, think about other ways it could be met, on each side of what blocks it" in prompt
    assert "Never offer, promise or arrange one, and do not suppose the company allows it." in prompt
    assert "ask them at most one such question" in prompt


def test_reporting_waits_for_the_other_ways_question():
    assert "you have asked about any other way to meet what blocked it" in split.PROMPT["decide"]
    assert "other than whoever already said they cannot" in split.PROMPT["decide"]


def test_a_point_answered_twice_is_taken_as_the_answer():
    assert "When someone answers the same point again in other words, that is what they know" in split.PROMPT["decide"]


def test_the_failing_side_is_whoever_did_not_answer_receive_or_act():
    assert "usually someone on the side of whoever did not answer, receive or act" in split.PROMPT["decide"]


# Stage two: rules held by code (owner, 2026-11-10)

FOUND = {"state": "found", "text": "The driver called an old number."}


def asking(role, *points, kind="question", cause=None):
    made = step("ask", message={"role": role, "kind": kind, "need": "Need.", "share": None, "points": [
        {"text": text, "purpose": purpose, "step": stage, "repeats": repeats} for text, purpose, stage, repeats in points
    ]})
    if cause:
        made["cause"] = cause
    return made


def answered_by_holder(play, models, *points):
    """The holder replies; the read call marks the given points answered or not."""
    models.queue("read_reply", read(("It rang", "self"), points=points))


def test_a_way_forward_waits_for_the_cause(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    answered_by_holder(play, models, ("Q1", True))
    models.queue("decide", asking("merchant", ("Can the customer receive now", "way_forward", "condition", None)),
                 step("wait"))
    asyncio.run(play.reply("holder", "It rang."))
    [problem] = models.m["decide"].seen[-1]["not_done"]
    assert "State the cause first" in problem
    assert "RULE_REFUSED" in play.trace() and len(sent_to(play, "Merchant")) == 1


def test_whoever_would_act_is_asked_before_anyone_prepares(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    confirmed(play, models)  # a merchant who owes the confirmation would be held
    answered_by_holder(play, models, ("Q1", True))
    models.queue("decide",
                 asking("merchant", ("Can the customer receive now", "way_forward", "condition", None), cause=FOUND),
                 asking("parcel_holder", ("Can you deliver on this outing", "way_forward", "ability", None), cause=FOUND))
    models.queue("write_message", text("Could you still deliver it on this trip?"))
    asyncio.run(play.reply("holder", "It rang."))
    assert "First ask whoever would have to act whether they can" in models.m["decide"].seen[-1]["not_done"][0]
    assert "Could you still deliver it on this trip?" in sent_to(play, "Parcel holder")[-1]
    models.queue("read_reply", read(("I can deliver until 6pm", "self"), points=[("Q2", True)]))
    models.queue("decide",
                 asking("merchant", ("Can the customer receive now", "way_forward", "condition", None), cause=FOUND))
    models.queue("write_message", text("Can the customer receive it before 6pm?"))
    asyncio.run(play.reply("holder", "Yes, until 6pm."))
    assert "Can the customer receive it before 6pm?" in sent_to(play, "Merchant")[-1]
    assert [p["purpose"] for p in models.m["decide"].seen[-1]["asked"]] == ["cause", "way_forward"]


def test_an_answered_point_is_not_asked_again_of_that_person(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    confirmed(play, models)  # a merchant who owes the confirmation would be held
    answered_by_holder(play, models, ("Q1", True))
    models.queue("decide", asking("parcel_holder", ("What happened on the call", "cause", None, "Q1")),
                 asking("merchant", ("What happened on the call", "cause", None, "Q1")))
    models.queue("write_message", text("Do you know what happened on the call?"))
    asyncio.run(play.reply("holder", "It rang."))
    assert "They already answered 'What happened on the call?'" in models.m["decide"].seen[-1]["not_done"][0]
    assert "Do you know what happened on the call?" in sent_to(play, "Merchant")[-1]  # someone else may be asked


def test_a_skipped_point_may_be_asked_once_more(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    answered_by_holder(play, models, ("Q1", False))
    models.queue("decide", asking("parcel_holder", ("Which number was called", "cause", None, "Q1")))
    models.queue("write_message", text("Which number did you call?"))
    asyncio.run(play.reply("holder", "I tried."))
    answered_by_holder(play, models, ("Q2", False))
    models.queue("decide", asking("parcel_holder", ("Which number was called", "cause", None, "Q2")), step("wait"))
    asyncio.run(play.reply("holder", "I tried, I said."))
    assert "was already asked of them twice" in models.m["decide"].seen[-1]["not_done"][0]
    assert models.m["decide"].seen[-1]["messages_to_people_before_report"] == 2


def test_one_request_to_act_now_with_one_follow_up(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    answered_by_holder(play, models, ("Q1", True))
    models.queue("decide", asking("parcel_holder", ("Call the number now", "way_forward", "ability", None),
                                  kind="request", cause=FOUND))
    models.queue("write_message", text("Could you call 03 123456 now and tell us what happens?"))
    asyncio.run(play.reply("holder", "It rang."))
    answered_by_holder(play, models, ("Q2", False))
    models.queue("decide",
                 asking("parcel_holder", ("Call again later", "way_forward", "ability", None), kind="request",
                        cause=FOUND),
                 asking("parcel_holder", ("Call the number now", "way_forward", "ability", "Q2"), kind="request",
                        cause=FOUND))
    models.queue("write_message", text("Did the call go through?"))
    asyncio.run(play.reply("holder", "Will try."))
    assert "Only one request to do something now per case" in models.m["decide"].seen[-1]["not_done"][0]
    assert "Did the call go through?" in sent_to(play, "Parcel holder")[-1]
    answered_by_holder(play, models, ("Q4", False))
    models.queue("decide", asking("parcel_holder", ("Call the number now", "way_forward", "ability", "Q4"),
                                  kind="request", cause=FOUND), step("wait"))
    asyncio.run(play.reply("holder", "Not yet."))
    assert models.m["decide"].seen[-1]["not_done"]


def test_a_way_forward_point_needs_a_step_and_the_cause_has_a_state():
    from pydantic import ValidationError
    with pytest.raises(ValidationError):
        split.Point.model_validate({"text": "Deliver now", "purpose": "way_forward"})
    assert split.Cause.model_json_schema()["properties"]["state"]["enum"] == ["open", "found", "cannot_be_found"]
    assert "**What code refuses.**" in split.PROMPT["decide"]


def test_a_request_to_find_the_cause_does_not_use_up_the_one_request(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    confirmed(play, models)
    answered_by_holder(play, models, ("Q1", True))
    models.queue("decide", asking("merchant", ("Call the customer now to ask what happened", "cause", None, None),
                                  kind="request"))
    models.queue("write_message", text("Could you call the customer now and ask what happened?"))
    asyncio.run(play.reply("holder", "It rang."))
    models.queue("read_reply", read(("The customer answered", "self"), points=[("Q2", True)]))
    models.queue("decide", asking("parcel_holder", ("Try delivering now", "way_forward", "ability", None),
                                  kind="request", cause=FOUND))
    models.queue("write_message", text("Could you try delivering it now and tell us how it goes?"))
    asyncio.run(play.reply("merchant", "They answered."))
    assert "Could you try delivering it now" in sent_to(play, "Parcel holder")[-1]


def test_labels_are_not_answers_and_a_problem_without_a_value_is_no_correction():
    assert "a short label or verdict given in place of what happened does not give it: leave it false" in split.PROMPT["read_reply"]
    reader = split.PROMPT["read_confirmation"]
    assert "or reported a problem with a detail without giving a different value for it" in reader
    assert "or null if they gave none" not in reader


# Stage three: checklists per recorded reason (owner, 2026-11-10)


def skipping(*items, **fields):
    return step("wait", skip=[{"item": item, "because": "Already said."} for item in items], **fields)


def test_the_case_file_shows_the_checklist_for_the_recorded_reason(folder, models, tmp_path, checklists):
    started(folder, models, tmp_path)
    seen = models.m["decide"].seen[0]["checklist"]
    assert seen["reason"] == "Wrong Number"
    ids = [item["id"] for item in seen["items"]]
    assert ids[:4] == ["E1", "E2", "E3", "E4"] and "P1" in ids and "N1" not in ids and ids[-4:] == ["F1", "F2", "F3", "F4"]
    assert all(item["status"] == "open" for item in seen["items"])


def test_a_way_forward_and_the_report_wait_for_the_cause_items(folder, models, tmp_path, checklists):
    play = started(folder, models, tmp_path)
    confirmed(play, models)
    answered_by_holder(play, models, ("Q1", True))
    models.queue("decide",
                 asking("parcel_holder", ("Can you deliver on this outing", "way_forward", "ability", None), cause=FOUND),
                 step("report"), asking("merchant", ("What number do you have", "cause", None, None)))
    models.queue("write_message", text("What number do you have for the customer?"))
    asyncio.run(play.reply("holder", "It rang."))
    seen = models.m["decide"].seen
    assert "First cover the checklist's required items: E1" in seen[-2]["not_done"][0]
    assert "Before the report, cover the checklist's required items: E1" in seen[-1]["not_done"][0]
    assert "E5" not in seen[-1]["not_done"][0]  # guidance items are not held
    assert not sent_to(play, "Branch Manager")


def test_items_are_covered_by_a_tool_an_answer_or_a_reasoned_skip_and_never_items_stay(folder, models, tmp_path,
                                                                                    checklists):
    play = started(folder, models, tmp_path)
    confirmed(play, models)
    answered_by_holder(play, models, ("Q1", True))
    to_merchant = asking("merchant", ("What number do you have", "cause", None, None))
    to_merchant["message"]["points"][0]["item"] = "P4"
    to_merchant["skip"] = [{"item": item, "because": "Already said."} for item in ("E3", "E4", "P2", "E5", "F3")]
    models.queue("decide", step("check", check="order_details"), step("check", check="earlier_cases"), to_merchant)
    models.queue("write_message", text("What number do you have for the customer?"))
    asyncio.run(play.reply("holder", "It rang."))
    items = {item["id"]: item for item in models.m["decide"].seen[-1]["checklist"]["items"]}
    assert items["E1"]["status"] == items["E2"]["status"] == "checked"
    assert items["P1"]["status"] == "open" and items["P4"]["status"] == "open"
    assert items["P1"]["required"] and not items["P3"]["required"]
    models.queue("read_reply", read(("The number is 03 765432", "self"), points=[("Q2", True)]))
    to_holder = asking("parcel_holder", ("Which number did you call", "cause", None, None))
    to_holder["message"]["points"][0]["item"] = "P1"
    models.queue("decide", to_holder)
    models.queue("write_message", text("Which number did you call?"))
    asyncio.run(play.reply("merchant", "03 765432."))
    items = {item["id"]: item for item in models.m["decide"].seen[-1]["checklist"]["items"]}
    assert items["P4"]["status"] == "answered"
    assert items["E3"]["status"] == "not needed" and items["E3"]["because"] == "Already said."
    models.queue("read_reply", read(("I called the number on my list", "self"), points=[("Q3", True)]))
    models.queue("decide", step("report"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "The one on my list."))
    [report] = sent_to(play, "Branch Manager")
    assert "Not asked, as not needed:\n- When an attempt or call did not happen: why not" in report
    assert "another way exists" not in report  # way-forward items stay out of this list


def test_an_unknown_item_is_refused(folder, models, tmp_path, checklists):
    play = started(folder, models, tmp_path)
    answered_by_holder(play, models, ("Q1", True))
    bad = asking("merchant", ("What number do you have", "cause", None, None))
    bad["message"]["points"][0]["item"] = "Z9"
    models.queue("decide", bad, step("wait"))
    asyncio.run(play.reply("holder", "It rang."))
    assert "item Z9 is not in your checklist." in models.m["decide"].seen[-1]["not_done"]


def test_checklists_are_drafts_and_cover_the_five_reasons():
    data = split.CHECKLISTS if split.CHECKLISTS["reasons"] else REAL_CHECKLISTS
    assert "T009" in data["status"]
    assert set(data["reasons"]) == {"No Answer", "Wrong Number", "Customer refused", "Address not found",
                                    "Customer not at address"}
    assert "**Checklist.**" in split.PROMPT["decide"]
    assert "each point one thing only" in split.PROMPT["decide"]
    assert "and so does a later attempt or event: it is new" in split.PROMPT["read_reply"]
    assert "or says they do not know or have nothing (more) to add about it" in split.PROMPT["read_reply"]


def test_the_checklist_has_a_small_required_core_of_single_facts_and_the_list_may_not_fit():
    data = REAL_CHECKLISTS
    general = {item["id"]: item for item in data["general"]}
    assert general["E3"]["required"] and general["E3"]["fact"].startswith("When an attempt or call did not happen")
    assert general["E4"]["required"] and "physically with him" in general["E4"]["fact"]
    for items in data["reasons"].values():
        assert 1 <= sum(item["required"] for item in items) <= 2
    assert not any(item["required"] for item in data["way_forward"])
    decide = split.PROMPT["decide"]
    assert "The list is chosen by the recorded reason, which may be wrong" in decide
    assert "Ask any other item only when its answer would change what should happen next." in decide


# Fixes after R103 (owner, 2026-11-11)


def test_a_point_holding_several_things_is_refused(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    confirmed(play, models)
    answered_by_holder(play, models, ("Q1", True))
    models.queue("decide", asking("merchant", ("Whether you spoke to the customer and what they said", "cause", None, None)),
                 asking("merchant", ("Whether you spoke to the customer", "cause", None, None)))
    models.queue("write_message", text("Have you spoken to the customer?"))
    asyncio.run(play.reply("holder", "It rang."))
    assert "holds several things" in models.m["decide"].seen[-1]["not_done"][0]
    assert "Have you spoken to the customer?" in sent_to(play, "Merchant")[-1]


def test_no_way_forward_is_asked_while_the_holder_says_the_parcel_is_not_with_them(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    confirmed(play, models)
    held = read(("The parcel is not with me", "self"), points=[("Q1", True)])
    held["parcel_with_them"] = "no"
    models.queue("read_reply", held)
    models.queue("decide",
                 asking("parcel_holder", ("Can you deliver on this outing", "way_forward", "ability", None), cause=FOUND),
                 asking("merchant", ("Which number you have", "cause", None, None)))
    models.queue("write_message", text("Which number do you have for the customer?"))
    asyncio.run(play.reply("holder", "I don't have it."))
    assert "Report now" in models.m["decide"].seen[-1]["not_done"][0]  # the stop rule answers first, R104


def test_skip_ids_are_read_from_a_leading_id_or_a_range_and_others_are_refused(folder, models, tmp_path, checklists):
    play = started(folder, models, tmp_path)
    confirmed(play, models)
    answered_by_holder(play, models, ("Q1", True))
    loose = asking("merchant", ("Which number you have", "cause", None, None))
    loose["skip"] = [{"item": "P3: what happened", "because": "Already said."}, {"item": "E6-E7", "because": "No."}]
    bad = asking("merchant", ("Which number you have", "cause", None, None))
    bad["skip"] = [{"item": "the call items", "because": "No call."}]
    models.queue("decide", bad, loose)
    models.queue("write_message", text("Which number do you have for the customer?"))
    asyncio.run(play.reply("holder", "It rang."))
    seen = models.m["decide"].seen[-1]
    assert "skip names the call items, which match no checklist id" in seen["not_done"][0]
    models.queue("read_reply", read(("03 765432", "self"), points=[("Q2", True)]))
    models.queue("decide", asking("parcel_holder", ("Which number you called", "cause", None, None)))
    models.queue("write_message", text("Which number did you call?"))
    asyncio.run(play.reply("merchant", "03 765432."))
    items = {item["id"]: item["status"] for item in models.m["decide"].seen[-1]["checklist"]["items"]}
    assert items["P3"] == items["E6"] == items["E7"] == "not needed"


def test_partial_answers_count_and_checklist_wording_stays_out():
    assert "or any part of it" in split.PROMPT["read_reply"] and "`parcel_with_them`" in split.PROMPT["read_reply"]
    assert "never in the checklist's wording" in split.PROMPT["decide"]
    assert "or a checklist's wording" in split.PROMPT["write_message"]
    assert "When no way forward is left within the same outing, report." in split.PROMPT["decide"]


# Fixes after R104 (owner, 2026-11-11)


def test_once_the_cause_is_stated_and_the_outing_is_ruled_out_only_the_report_is_allowed(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    confirmed(play, models)
    answered_by_holder(play, models, ("Q1", True))
    late = asking("merchant", ("Where the parcel is now", "cause", None, None), cause=FOUND)
    late["outing"] = "ruled_out"
    models.queue("decide", late, step("report", cause=FOUND))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "It rang."))
    assert "Report now" in models.m["decide"].seen[-1]["not_done"][0]
    assert sent_to(play, "Branch Manager") and len(sent_to(play, "Merchant")) == 1


def test_the_stop_rule_also_holds_when_the_holder_says_the_parcel_is_not_with_them(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    confirmed(play, models)
    held = read(("The parcel is not with me", "self"), points=[("Q1", True)])
    held["parcel_with_them"] = "no"
    models.queue("read_reply", held)
    models.queue("decide", asking("parcel_holder", ("Where the parcel is now", "cause", None, None), cause=FOUND),
                 asking("parcel_holder", ("Where the parcel is now", "cause", None, None)))
    models.queue("write_message", text("Where is the parcel now?"))
    asyncio.run(play.reply("holder", "I don't have it."))
    assert "Report now" in models.m["decide"].seen[-1]["not_done"][0]
    assert "Where is the parcel now?" in sent_to(play, "Parcel holder")[-1]  # while the cause is open, asking goes on


def test_a_best_guess_is_an_answer():
    assert "A best guess or a hedged answer is their answer too" in split.PROMPT["decide"]
    assert split.DecideStep.model_json_schema()["properties"]["outing"]["default"] == "unknown"


# Fixes after R106 (owner, 2026-11-11)


def test_a_skip_covers_an_item_that_was_asked_once_and_left_unanswered(folder, models, tmp_path, checklists):
    play = started(folder, models, tmp_path)
    confirmed(play, models)
    first = asking("parcel_holder", ("Why no call was made", "cause", None, None))
    first["message"]["points"][0]["item"] = "E3"
    answered_by_holder(play, models, ("Q1", True))
    models.queue("decide", first)
    models.queue("write_message", text("Why was no call made?"))
    asyncio.run(play.reply("holder", "It rang."))
    models.queue("read_reply", read(("I did call", "self"), points=[("Q2", False)]))
    later = asking("merchant", ("Which number you have", "cause", None, None))
    later["skip"] = [{"item": "E3", "because": "He called."}]
    models.queue("decide", later)
    models.queue("write_message", text("Which number do you have?"))
    asyncio.run(play.reply("holder", "I did call."))
    models.queue("read_reply", read(("03 765432", "self")))
    models.queue("decide", asking("parcel_holder", ("Which number you called", "cause", None, None)))
    models.queue("write_message", text("Which number did you call?"))
    asyncio.run(play.reply("merchant", "03 765432."))
    items = {item["id"]: item["status"] for item in models.m["decide"].seen[-1]["checklist"]["items"]}
    assert items["E3"] == "not needed"


def test_conditional_items_wait_for_their_condition_and_the_customer_can_rule_out_the_outing():
    decide = split.PROMPT["decide"]
    assert "An item that starts with \"When\" applies only once that has happened" in decide
    assert "anyone a fix depends on, the customer included, saying they cannot" in decide


# Narrowed stop rule after R107 (owner, 2026-11-11)


def test_after_the_stop_one_handover_message_is_allowed_then_only_the_report(folder, models, tmp_path):
    play = started(folder, models, tmp_path)
    confirmed(play, models)
    answered_by_holder(play, models, ("Q1", True))
    early = asking("merchant", ("What the customer said about when they can receive", "handover", None, None))
    handover = asking("merchant", ("What the customer said about when they can receive", "handover", None, None),
                      cause=FOUND)
    handover["outing"] = "ruled_out"
    models.queue("decide", early, handover)
    models.queue("write_message", text("What did the customer tell you about when they can receive it?"))
    asyncio.run(play.reply("holder", "It rang."))
    assert "A handover point waits until the cause is stated." in models.m["decide"].seen[-1]["not_done"]
    assert "when they can receive it?" in sent_to(play, "Merchant")[-1]
    models.queue("read_reply", read(("The customer asked for next week", "customer"), points=[("Q2", True)]))
    again = asking("merchant", ("What the customer said about the address", "handover", None, None), cause=FOUND)
    again["outing"] = "ruled_out"
    models.queue("decide", again, step("report", cause=FOUND, outing="ruled_out"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("merchant", "Next week."))
    assert "Report now" in models.m["decide"].seen[-1]["not_done"][0]
    assert sent_to(play, "Branch Manager")
    assert "never as a time or a preference" in split.PROMPT["decide"]

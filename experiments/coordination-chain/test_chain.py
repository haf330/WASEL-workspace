"""Offline checks with a scripted model: no key, no paid calls.

    uv run --project WASEL pytest experiments/coordination-chain/test_chain.py -q
"""

import asyncio
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments/coordination-play"))
import chain
import play as tool
from wasel_core.coordination import tools as tool_rules
from wasel_core.coordination.agent import CaseCoordinator
from wasel_core.geography.execution import GeographicLimits

SCENARIO = "phone-label-wrong-nobody-answers"


class Script:
    def __init__(self):
        self.replies = []
        self.seen = []

    async def complete(self, messages, context):
        self.seen.append(messages)
        return json.dumps(self.replies.pop(0), ensure_ascii=False)

    def view(self, index=-1):
        return json.loads(self.seen[index][-1]["content"])


class Models:
    def __init__(self):
        self.model = Script()

    def factory(self, store, messaging, company, policy, clock):
        return CaseCoordinator(
            store,
            messaging,
            company,
            policy,
            lambda messenger: chain.ChainAgent(
                store,
                messenger,
                company,
                policy,
                self.model,
                limits=GeographicLimits(model_attempts=24),
                clock=clock,
            ),
            actor_reference=tool.probe.ACTOR,
            clock=clock,
        )


def step(next_step, **fields):
    return {
        "learned": "Learned this.",
        "means": f"Meaning before {next_step}.",
        "still_need": None,
        "next": next_step,
        "why": "Because of that.",
        "check": None,
        "ask": None,
        "report": None,
        "closing": None,
        **fields,
    }


def ask(role, text, **fields):
    arabic = {"arabic_text": "سؤال؟"} if role == "parcel_holder" else {}
    return step("ask", ask={"role": role, "text": text, **arabic}, **fields)


def report(**fields):
    return step(
        "report",
        report={
            "problem_clear": True,
            "problem": "The customer does not answer in the morning.",
            "record_error": "Wrong Number does not fit an unanswered call.",
            "suggestion": "Try again in the evening.",
            "why": "The customer works nights.",
            "if_no_response": "Hold the parcel.",
            "what_happened": "The merchant says the customer works nights.",
            "unknowns": ["When the holder called."],
            **fields,
        },
    )


@pytest.fixture
def models():
    return Models()


@pytest.fixture
def folder(tmp_path):
    return tmp_path / "state"


def started(folder, models, tmp_path, *steps):
    play = tool.Play.create(
        tool.find_case(SCENARIO),
        folder,
        "Offline check.",
        models.factory,
        tmp_path / "records",
        agent="chain",
    )
    models.model.replies.extend(steps)
    asyncio.run(play.open_case())
    return play


def test_it_starts_with_both_messages_and_contacts_one_person(folder, models, tmp_path):
    play = started(folder, models, tmp_path, ask("parcel_holder", "What happened on the call?"))
    opening = models.model.view()["opening_messages"]
    assert "Wrong Number" in opening["from_whoever_asked_to_cancel"]
    assert "The number is correct" in opening["from_the_merchant"]
    text = play.new_messages()
    assert "[To Parcel holder" in text and "[To Merchant" not in text
    assert not models.model.replies


def test_a_tool_result_comes_back_as_part_of_the_chain(folder, models, tmp_path):
    started(
        folder,
        models,
        tmp_path,
        step("check", check={"tool": "order_details"}),
        ask("parcel_holder", "What happened on the call?"),
    )
    chain_seen = models.model.view()["your_chain"]
    assert chain_seen[0]["next"] == "check"
    assert chain_seen[0]["result"]["current"]["customer_phone"] == "03 765432"


def test_each_wake_sees_the_whole_chain_and_can_ask_someone_else(folder, models, tmp_path):
    play = started(folder, models, tmp_path, ask("parcel_holder", "What happened on the call?"))
    models.model.replies.append(ask("merchant", "When can the customer be reached?"))
    asyncio.run(play.reply("holder", "It rang, nobody answered."))
    seen = models.model.view()
    assert seen["your_chain"][0]["asked"]["who"] == "parcel_holder"
    assert any(m.get("text") == "It rang, nobody answered." for m in seen["messages"])
    assert "[To Merchant" in play.all_messages()


def test_silence_gets_a_reminder_then_the_agent_weighs_other_options(folder, models, tmp_path):
    play = started(folder, models, tmp_path, ask("parcel_holder", "What happened on the call?"))
    assert "Stopped early" in asyncio.run(play.wait(24))
    assert "Reminder about order" in play.all_messages()
    assert not models.model.replies
    models.model.replies.append(ask("merchant", "When can the customer be reached?"))
    asyncio.run(play.wait(24))
    assert models.model.view()["wake"]["reason"] == "no_answer"
    assert "When can the customer be reached" in play.all_messages()


def test_a_refused_action_goes_back_to_the_model(folder, models, tmp_path):
    started(
        folder,
        models,
        tmp_path,
        step("ask"),
        ask("parcel_holder", "What happened on the call?"),
    )
    assert models.model.view()["not_done"] == ["next is ask, but ask is empty."]


def test_the_report_reaches_the_manager_with_the_chain(folder, models, tmp_path):
    play = started(folder, models, tmp_path, ask("merchant", "When can the customer be reached?"))
    models.model.replies.append(report())
    asyncio.run(play.reply("merchant", "They work nights."))
    text = play.all_messages()
    assert "[To Branch Manager" in text
    assert "The customer does not answer in the morning." in text
    assert "Try again in the evening." in text and "Hold the parcel." in text
    assert "How WASEL got here:" in text and "Meaning before ask." in text
    assert "They work nights." in text and "When the holder called." in text
    assert "Most likely cause" not in text and "found no problem" not in text
    assert "not verified" not in text and "not a verified fact" not in text


def test_telling_the_merchant_expects_no_reply_and_the_report_can_follow(
    folder, models, tmp_path
):
    play = started(folder, models, tmp_path, ask("parcel_holder", "What happened on the call?"))
    tell = step("tell", ask={"role": "merchant", "text": "The holder reached the customer."})
    models.model.replies.extend([tell, report()])
    asyncio.run(play.reply("holder", "They answered."))
    text = play.all_messages()
    assert "The holder reached the customer." in text and "[To Branch Manager" in text
    assert "No answer from the merchant" not in text and "Where it stands:" in text
    waiting = next(line for line in play.status().splitlines() if "waiting on" in line)
    assert "Merchant" not in waiting and "Branch Manager" in waiting


def test_the_report_shows_only_the_key_steps_when_given(folder, models, tmp_path):
    play = started(folder, models, tmp_path, ask("merchant", "When can the customer be reached?"))
    models.model.replies.append(report(key_steps=["The customer works nights."]))
    asyncio.run(play.reply("merchant", "They work nights."))
    text = play.all_messages()
    assert "1. The customer works nights." in text and "Meaning before ask." not in text


def test_an_unclear_problem_says_so(folder, models, tmp_path):
    play = started(folder, models, tmp_path, ask("merchant", "When can the customer be reached?"))
    models.model.replies.append(report(problem_clear=False, problem="The accounts conflict."))
    asyncio.run(play.reply("merchant", "They work nights."))
    assert "Could not determine the cause:" in play.all_messages()


def test_the_trace_shows_the_chain_only_on_request(folder, models, tmp_path):
    play = started(folder, models, tmp_path, ask("parcel_holder", "What happened on the call?"))
    assert "Meaning before ask." not in play.report()
    trace = play.trace()
    assert "Means: Meaning before ask." in trace and "Asks parcel_holder" in trace


def test_the_two_rules_return_after_the_wake(folder, models, tmp_path):
    started(folder, models, tmp_path, ask("parcel_holder", "What happened on the call?"))
    assert tool_rules.ASK_EVERYONE_FIRST is True and tool_rules.MIN_CAUSES_TO_ASK == 2


def test_the_prompt_says_what_each_tool_can_return_and_the_schema_covers_them():
    for name in chain.CHECK_TOOLS:
        assert f"`{name}`" in chain.CHAIN_INSTRUCTIONS
    assert "Tools cannot tell you" in chain.CHAIN_INSTRUCTIONS
    assert chain.ChainStep.model_json_schema()["properties"]["next"]


def test_the_prompt_trusts_people_unless_something_conflicts():
    assert "take it as fact" in chain.CHAIN_INSTRUCTIONS
    assert "That is a conflict" in chain.CHAIN_INSTRUCTIONS
    assert "stays their statement" not in chain.CHAIN_INSTRUCTIONS


def test_the_prompt_starts_from_who_gave_the_reason_and_allows_small_tries():
    assert "Start from who gave the reason" in chain.CHAIN_INSTRUCTIONS
    assert "does not establish" in chain.CHAIN_INSTRUCTIONS
    assert "If the issue was solved, say so first" in chain.CHAIN_INSTRUCTIONS
    assert "something small could fill a gap" in chain.CHAIN_INSTRUCTIONS
    assert "Hear each person's own account first" in chain.CHAIN_INSTRUCTIONS
    assert "two accounts cannot both be true, first check" in chain.CHAIN_INSTRUCTIONS
    assert "do not arrange another time with them" in chain.CHAIN_INSTRUCTIONS
    assert "If no answer to the question could change that suggestion" in chain.CHAIN_INSTRUCTIONS
    assert "never by an internal reference" in chain.CHAIN_INSTRUCTIONS
    assert "one specific point that could separate the two accounts" in chain.CHAIN_INSTRUCTIONS
    assert "Do not question how someone knew" in chain.CHAIN_INSTRUCTIONS
    assert "do not ask the same thing again in other words" in chain.CHAIN_INSTRUCTIONS
    assert "if their own account does not already answer it" in chain.CHAIN_INSTRUCTIONS
    assert "While someone you can reach can move the order forward" in chain.CHAIN_INSTRUCTIONS
    assert "something the company record already holds" in chain.CHAIN_INSTRUCTIONS
    assert "made a mistake or changed their story" in chain.CHAIN_INSTRUCTIONS
    assert "first ask them whether their position has changed" in chain.CHAIN_INSTRUCTIONS
    assert "what would get the order moving anyway" in chain.CHAIN_INSTRUCTIONS
    assert "do not put the answer in the question" in chain.CHAIN_INSTRUCTIONS
    assert "Ask the holder to write the number" not in chain.CHAIN_INSTRUCTIONS
    assert "put the other account to them" in chain.CHAIN_INSTRUCTIONS
    assert "do not pick a side or guess" in chain.CHAIN_INSTRUCTIONS
    assert "Do not tell anyone to deliver, cancel or return" in chain.CHAIN_INSTRUCTIONS


def test_live_setup_is_on_luna_with_no_reviewer():
    text = tool.AGENT_SETTINGS.read_text(encoding="utf-8")
    assert "gpt-6-luna" in text and tool.FACTORIES["chain"] is tool.chain_factory

"""Offline checks of the open design, with every model call scripted: no key, no paid calls.

    uv run --project WASEL pytest experiments/coordination-chain/open/test_open.py -q
"""

import asyncio
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "experiments/coordination-play"))
import open_design
import play as tool
import pytest
from wasel_core.geography.execution import GeographicLimits

SCENARIO = "no-answer-bad-hour"


class Script:
    def __init__(self, default=None):
        self.replies, self.seen, self.default = [], [], default

    async def complete(self, messages, context):
        self.seen.append(json.loads(messages[-1]["content"]))
        if self.replies:
            reply = self.replies.pop(0)
        elif self.default is not None:
            reply = self.default(len(self.seen)) if callable(self.default) else self.default
        else:
            raise AssertionError("No scripted reply left")
        return json.dumps(reply, ensure_ascii=False)


class Models:
    def __init__(self):
        self.m = {name: Script() for name in open_design.SCHEMAS}
        self.m["read_confirmation"].default = {"status": "confirmed", "corrections": []}
        self.m["write_message"].default = lambda n: {"text": f"A message {n}.", "arabic_text": f"رسالة {n}."}

    def factory(self, store, messaging, company, policy, clock):
        return open_design.open_coordinator(
            store, messaging, company, policy, clock, actor_reference=tool.probe.ACTOR,
            calls=open_design.OpenCalls(self.m), limits=GeographicLimits(model_attempts=500, total_seconds=600),
            allowance=None)

    def queue(self, name, *replies):
        self.m[name].replies.extend(replies)


def step(next_step, record="Record so far.", **fields):
    return {"record": record, "thinking": "Scripted thinking.", "next": next_step, **fields}


def ask(to, *words, kind="question", why="Because."):
    return {"to": to, "kind": kind, "words": list(words), "why": why}


REPORT = {"problem_clear": True, "where_it_stands": "Calls at 10am; the customer works until 5pm.",
          "record_errors": [], "suggestion": "Arrange a try after 5pm.", "why": "The customer cannot answer before.",
          "if_no_response": None}


@pytest.fixture
def models():
    return Models()


def started(tmp_path, models, *steps):
    play = tool.Play.create(tool.find_case(SCENARIO), tmp_path / "state", "Offline check.", models.factory,
                            tmp_path / "records", agent="open")
    models.queue("decide", *steps)
    asyncio.run(play.open_case())
    return play


def sent_to(play, label):
    return [entry["text"] for entry in play.transcript() if entry["who"] == f"To {label}"]


def test_the_decider_uses_its_tools_and_the_checklist_then_asks_both_people(tmp_path, models):
    play = started(tmp_path, models, step("check", check="order_details"), step("check", check="checklist"),
                   step("ask", ask=[ask("parcel_holder", "what happened with this delivery"),
                                    ask("merchant", "what the customer told you about it")]),
                   step("wait"))
    seen = models.m["decide"].seen
    assert "order_details" in seen[1]["tool_results"]
    checklist = seen[2]["tool_results"]["checklist"]
    assert checklist["recorded_reason"] == "No Answer" and checklist["note"].startswith("Help, not a script")
    assert "The customer can receive it on this trip" in checklist["a_delivery_on_this_trip_needs"]
    # No waiting rule: both people get a question in the same step, each with the details to confirm.
    [holder], [merchant] = sent_to(play, "Parcel holder"), sent_to(play, "Merchant")
    assert "please check these details" in holder and "A message" in holder
    assert "please check these details" in merchant and "A message" in merchant
    assert models.m["write_message"].seen[0]["points"] == ["what happened with this delivery"]
    # The decider sees its own record and thinking from the last step, and no menu or checklist gates.
    assert seen[-1]["your_record"] == "Record so far." and "checklist" not in seen[-1] and "menu" not in seen[-1]
    assert seen[0]["record_shows"]["note"].startswith("What the company system shows: true unless")


def test_replies_are_read_by_the_decider_and_kept_word_for_word(tmp_path, models):
    play = started(tmp_path, models, step("ask", ask=[ask("parcel_holder", "what happened")]), step("wait"))
    models.queue("decide", step("wait", record="He called twice at 10am."))
    asyncio.run(play.reply("holder", "I called twice around 10am, no answer."))
    seen = models.m["decide"].seen[-1]
    assert any(m.get("text") == "I called twice around 10am, no answer." for m in seen["messages"])
    assert "read_reply" not in models.m and "facts" not in seen


def test_code_refuses_only_what_is_unsafe_and_says_why(tmp_path, models):
    play = started(tmp_path, models, step("ask", ask=[ask("parcel_holder", "what happened")]),
                   # A second question to someone who has not answered yet is held, and the decider is told.
                   step("ask", ask=[ask("parcel_holder", "which number")]), step("wait"))
    seen = models.m["decide"].seen[-1]
    assert "not answered yet" in seen["not_done"][0]
    assert len(sent_to(play, "Parcel holder")) == 1


def test_a_report_needs_no_checklist_and_shows_what_each_person_said(tmp_path, models):
    play = started(tmp_path, models, step("ask", ask=[ask("parcel_holder", "what happened")]), step("wait"))
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("merchant", "Details are right. The customer works until 5pm."))
    models.queue("decide", step("report", record="Calls at 10am; customer until 5pm."))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "I called twice around 10am, no answer."))
    [report] = sent_to(play, "Branch Manager")
    assert "Calls at 10am; the customer works until 5pm." in report
    assert ('- Merchant: Rejected the cancellation: "Please try again, the customer wants the order." '
            'Details are right. The customer works until 5pm.') in report
    assert "- Parcel holder: I called twice around 10am, no answer." in report
    written = models.m["write_report"].seen[-1]
    assert written["your_record"] == "Calls at 10am; customer until 5pm." and "everything_said" in written
    # After the report only tell and wait.
    models.queue("decide", step("ask", ask=[ask("merchant", "anything else")]), step("wait"))
    asyncio.run(play.reply("merchant", "Any news?"))
    assert "only tell or wait" in models.m["decide"].seen[-1]["not_done"][0]


def test_the_prompt_states_goals_limits_and_alternatives():
    prompt = open_design.PROMPT["decide"]
    for words in ("Resolve the problem on the spot", "What you cannot do", "other ways around it",
                  "`record` is your case record", "the checklist is help, not a script"):
        assert words in prompt
    assert open_design.OpenStep.model_json_schema()["required"][:2] == ["record", "thinking"]
    for schema in open_design.SCHEMAS.values():
        schema.model_json_schema()

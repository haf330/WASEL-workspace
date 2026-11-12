"""Offline checks of the menu design, with every model call scripted: no key, no paid calls.

    uv run --project WASEL pytest experiments/coordination-chain/menu/test_menu.py -q
"""

import asyncio
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "experiments/coordination-play"))
import menu
import play as tool
from wasel_core.geography.execution import GeographicLimits

NO_ANSWER = "parcel-never-with-driver"
REFUSED = "refused-really-postponed"


class Script:
    def __init__(self, default=None):
        self.replies, self.seen, self.default = [], [], default

    async def complete(self, messages, context):
        self.seen.append(json.loads(messages[-1]["content"]))
        if self.replies:
            reply = self.replies.pop(0)
        elif self.default is not None:
            # A callable default gives each call its own words: code refuses to send the same text twice.
            reply = self.default(len(self.seen)) if callable(self.default) else self.default
        else:
            raise AssertionError("No scripted reply left")
        return json.dumps(reply, ensure_ascii=False)


class Models:
    def __init__(self):
        self.m = {name: Script() for name in menu.SCHEMAS}
        self.m["read_confirmation"].default = {"status": "confirmed", "corrections": []}
        self.m["read_reply"].default = {"meaning": "Nothing new.", "answers": [], "also_settles": [], "takes_back": False,
                                       "asks_us": None}
        self.m["write_message"].default = lambda n: {"text": f"A question {n}.", "arabic_text": f"سؤال {n}."}

    def factory(self, store, messaging, company, policy, clock):
        return menu.menu_coordinator(
            store, messaging, company, policy, clock,
            actor_reference=tool.probe.ACTOR,
            calls=menu.MenuCalls(self.m),
            limits=GeographicLimits(model_attempts=500, total_seconds=600),
            allowance=None,
        )

    def queue(self, name, *replies):
        self.m[name].replies.extend(replies)

    def menus(self):
        """What code allowed at each choice: every checklist entry and other move with can_ask_now."""
        return [[entry["id"] for entry in seen.get("checklist", []) + seen["other_moves"] if entry["can_ask_now"]]
                for seen in self.m["pick"].seen]


def pick(*moves, **fields):
    return {"thinking": "Scripted thinking.", "why": "Because.", "moves": list(moves), **fields}


def read(*said, points=(), items=(), takes_back=False, asks_us=None):
    """A scripted reader result. points: (question id, answered) or (question id, answered, yes/no value);
    items: yes/no questions we did not ask that the reply settles."""
    return {"meaning": " ".join(said) or "Nothing new.",
            "answers": [{"id": p[0], "answered": p[1], "value": p[2] if len(p) > 2 else None} for p in points],
            "also_settles": [{"id": i, "value": v} for i, v in items],
            "takes_back": takes_back, "asks_us": asks_us}


REPORT = {
    "problem_clear": True, "where_it_stands": "The parcel was never loaded.", "record_errors": [],
    "suggestion": "Check the warehouse.", "why": "The driver does not have it.", "if_no_response": None,
}


@pytest.fixture
def models():
    return Models()


def started(tmp_path, models, scenario=NO_ANSWER, rejection_covers_customer=True):
    """Opens the case. By default the merchant's rejection note already gives the customer's side (C1), as in most
    scenarios, so checks about other things are not held by it."""
    play = tool.Play.create(tool.find_case(scenario), tmp_path / "state", "Offline check.", models.factory,
                            tmp_path / "records", agent="menu")
    if rejection_covers_customer:
        models.queue("read_reply", read("The customer says what happened", items=[("C1", None)]))
    asyncio.run(play.open_case())
    return play


def sent_to(play, label):
    return [entry["text"] for entry in play.transcript() if entry["who"] == f"To {label}"]


def steps(play):
    return [event.data for event in play._trace() if event.kind == "menu_step"]


def test_a_condition_holds_only_on_recorded_answers():
    when = {"any": {"E5": "no", "E8": "no"}, "none": {"E5": "yes", "E8": "yes"}}
    assert not menu.holds(when, {})
    assert menu.holds(when, {"E8": "no"})
    assert not menu.holds(when, {"E5": "no", "E8": "yes"})  # a real call: the no-attempt items stay out
    assert menu.holds({"all": {"E8": "yes"}}, {"E8": "yes"}) and not menu.holds({"all": {"E8": "yes"}}, {"E8": None})
    assert menu.holds(None, {})


def test_every_condition_names_a_yes_no_item_of_its_own_list():
    for reason in [None, *menu.CHECKLISTS["reasons"]]:
        items = {item["id"]: item for item in menu.items_for(reason)}
        assert len(items) == len(menu.items_for(reason))
        for item in items.values():
            assert item.get("tool") or item["ask"]
            for group in (item.get("when") or {}).values():
                for other in group:
                    assert items[other].get("answer") == "yes_no", (item["id"], other)
    assert {i["id"] for i in menu.items_for("No Answer") if i["required"]} == {"E1", "E2", "E0", "E3", "E4", "E8", "K1", "C1"}


def test_the_cleaned_checklist_has_one_fact_per_item_and_no_word_only_conditions():
    for reason in [None, *menu.CHECKLISTS["reasons"]]:
        for item in menu.items_for(reason):
            text = item["fact"].lower()
            assert not text.startswith("if "), item["id"]
            assert " and what " not in text and " or it could " not in text, item["id"]
    # The call questions are written once and used by both phone reasons; other reasons do not see them.
    assert {"K1", "K2", "K3"} <= {i["id"] for i in menu.items_for("No Answer")}
    assert {"K1", "K2", "K3"} <= {i["id"] for i in menu.items_for("Wrong Number")}
    assert not {"K1", "K2", "K3"} & {i["id"] for i in menu.items_for("Customer refused")}
    # One customer-side item for every reason, through the merchant.
    assert all("C1" in {i["id"] for i in menu.items_for(r)} for r in [None, *menu.CHECKLISTS["reasons"]])


def test_every_cause_is_tested_by_items_of_its_own_list():
    for reason in [None, *menu.CHECKLISTS["reasons"]]:
        ids = {item["id"] for item in menu.items_for(reason)}
        causes = menu.causes_for(reason)
        assert len({cause["id"] for cause in causes}) == len(causes) >= 2
        for cause in causes:
            assert cause["tested_by"] and set(cause["tested_by"]) <= ids, (reason, cause["id"])
    assert [c["id"] for c in menu.causes_for(None)] == ["C_NO_ATTEMPT", "C_NO_PARCEL"]


def test_the_agent_thinks_and_sees_the_whole_checklist(tmp_path, models):
    play = started(tmp_path, models)
    models.queue("read_reply", read("No answer", points=[("Q1", False)]))
    models.queue("pick", pick("E5", thinking="He gave only a label. Whether he went there tests a real attempt."))
    asyncio.run(play.reply("holder", "No answer."))
    seen = models.m["pick"].seen[-1]
    entries = {entry["id"]: entry for entry in seen["checklist"]}
    # Every item, asked or not, allowed or not, with why not.
    assert set(entries) == {item["id"] for item in menu.items_for("No Answer")}
    assert entries["E1"] == {**entries["E1"], "can_ask_now": False, "not_now": "code checks this with its tool"}
    assert entries["K1"]["not_now"] == "does not apply here: its condition is not met"
    assert entries["K1"]["applies_when"] == "only when E8 is yes"
    assert entries["F1"]["not_now"].startswith("first the required items:")
    assert entries["E5"]["can_ask_now"] and "No real attempt" in entries["E5"]["tests"][0]
    assert {e["id"]: e for e in seen["other_moves"]}["REPORT"]["can_ask_now"] is False
    # Required first is no longer forced: E5 alone is accepted, and the thinking is kept with the choice.
    assert seen.get("not_done") is None
    assert steps(play)[-1]["thinking"] == "He gave only a label. Whether he went there tests a real attempt."
    assert menu.Pick.model_json_schema()["required"][0] == "thinking"


def test_the_picker_sees_the_causes_what_tests_them_and_the_record_as_a_record(tmp_path, models):
    play = started(tmp_path, models, "no-answer-bad-hour")
    asyncio.run(play.reply("merchant", "Details are right."))
    models.queue("read_reply", read("I called twice, no answer", points=[("Q1", True)], items=[("E0", None), ("E8", "yes")]))
    models.queue("pick", pick("K1"))
    asyncio.run(play.reply("holder", "I called twice, no answer."))
    seen = models.m["pick"].seen[-1]
    causes = {c["cause"]: c for c in seen["possible_causes"]}
    hour = causes["The calls came at a time the customer could not answer"]
    assert [(t["id"], t["status"]) for t in hour["tested_by"]] == [("N5", "open"), ("C1", "answered"), ("C2", "open")]
    assert {"id": "E8", "fact": "Whether the driver called or spoke to the customer", "status": "answered",
            "answer": "yes"} in causes["No real attempt was made: the driver did not go or did not call"]["tested_by"]
    moves = {move["id"]: move for move in seen["checklist"] + seen["other_moves"]}
    assert moves["C1"]["tests"] == ["The calls came at a time the customer could not answer",
                                    "The customer's phone was off, busy or out of service"]
    assert "tests" not in moves["FREE:merchant"]
    assert "holder_on_record" not in seen and seen["record_shows"]["note"].startswith("What the company system shows: true unless")
    models.queue("read_reply", read("I called 03 222333", points=[("Q2", True)], items=[("K1", None)]))
    models.queue("pick", pick("REPORT"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "I called 03 222333."))
    written = models.m["write_report"].seen[-1]
    assert "record_shows" in written and "holder_on_record" not in written and "possible_causes" in written
    assert "not anyone's words" in menu.PROMPT["write_report"] and "is what happened, not why" in menu.PROMPT["pick"]


def test_the_customers_side_is_required_unless_earlier_words_give_it(tmp_path, models):
    play = started(tmp_path, models, "no-answer-bad-hour", rejection_covers_customer=False)
    rejection = models.m["read_reply"].seen[0]
    assert rejection["from"] == "merchant" and rejection["reply"] == "Please try again, the customer wants the order."
    assert {"id": "C1", "question": "What the customer says happened, through the merchant", "yes_no": False} in (
        rejection["other_questions"])
    asyncio.run(play.reply("merchant", "Details are right."))
    models.queue("read_reply", read("I called twice, no answer", points=[("Q1", True)], items=[("E8", "yes")]))
    models.queue("pick", pick("K1"))
    asyncio.run(play.reply("holder", "I called twice, no answer."))
    entries = {e["id"]: e for e in models.m["pick"].seen[-1]["checklist"]}
    assert entries["C1"]["required"] and entries["C1"]["status"] == "open" and entries["C1"]["can_ask_now"]
    # The driver passes on what the customer said: that covers it, and the merchant need not be asked.
    models.queue("read_reply", read("I called 03 222333; the customer told me later she was at work",
                                    points=[("Q2", True)], items=[("C1", None)]))
    models.queue("pick", pick("REPORT"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "03 222333. She told me later she was at work."))
    assert {e["id"]: e for e in models.m["pick"].seen[-1]["checklist"]}["C1"]["status"] == "answered"
    assert sent_to(play, "Branch Manager")
    # The note is not repeated in what each person said: it is already the merchant's first line.
    assert sent_to(play, "Branch Manager")[-1].count("Please try again, the customer wants the order.") == 1


def test_the_agent_words_each_question_and_code_checks_it(tmp_path, models):
    play = started(tmp_path, models, "no-answer-bad-hour")
    asyncio.run(play.reply("merchant", "Details are right."))
    models.queue("read_reply", read("I called twice, no answer", points=[("Q1", True)], items=[("E8", "yes")]))
    models.queue("pick", pick("K1", "N5", words=[{"id": "K1", "text": "which number did you dial, and when"}]),
                 pick("K1", "N5", words=[{"id": "K1", "text": "which number did you dial"}]))
    asyncio.run(play.reply("holder", "I called twice, no answer."))
    assert "hold several things" in models.m["pick"].seen[-1]["not_done"][0]
    assert models.m["write_message"].seen[-1]["points"] == ["which number did you dial", "at what time you called"]
    entries = {e["id"]: e for e in models.m["pick"].seen[-1]["checklist"]}
    assert entries["K1"]["example_words"] == "which number you called"


def test_one_thing_allows_context_before_the_question():
    assert menu.one_thing("which number did you call")
    assert menu.one_thing("The driver called 03 111222, and it did not work. Is that the number you have?")
    assert not menu.one_thing("which number did you dial, and when")
    assert not menu.one_thing("Did you call? Did you go there?")


def test_the_choosing_call_sees_each_thing_once(tmp_path, models):
    play = started(tmp_path, models)
    models.queue("read_reply", read("He called, no answer", points=[("Q1", True)], items=[("E8", "yes")]))
    models.queue("pick", pick("K1"))
    asyncio.run(play.reply("holder", "I called, no answer."))
    seen = models.m["pick"].seen[-1]
    assert "asked" not in seen and "messages_to_people_before_report" not in seen
    assert seen["facts"][-1] == {"id": seen["facts"][-1]["id"], "from": "parcel_holder", "meaning": "He called, no answer"}
    assert any(m.get("text") == "I called, no answer." for m in seen["messages"])
    assert "share" not in menu.Pick.model_json_schema()["properties"]
    assert "what the Branch Manager will need to arrange the next step" in menu.PROMPT["pick"]


def test_code_opens_the_case_without_a_pick(tmp_path, models):
    play = started(tmp_path, models)
    assert models.m["pick"].seen == []
    [holder] = sent_to(play, "Parcel holder")
    [merchant] = sent_to(play, "Merchant")
    assert "please check these details" in holder and "A question 1." in holder
    assert "please check these details" in merchant and "A question" not in merchant
    assert models.m["write_message"].seen[0]["points"] == ["what happened with this delivery"]
    assert [event.data["tool"] for event in play._trace() if event.kind == "menu_check"] == [
        "order_details", "earlier_cases"]
    [step] = steps(play)
    assert step["chosen"] == ["E0"] and step["picked_by"] == "code"


def test_the_list_follows_what_the_reader_recorded(tmp_path, models):
    play = started(tmp_path, models)
    # A label only: the account is not given, and nothing says whether a call was made.
    models.queue("read_reply", read("No answer from the customer", points=[("Q1", False)]))
    models.queue("pick", pick("E8", "E0"))
    asyncio.run(play.reply("holder", "No answer."))
    [listed] = models.menus()
    assert {"E0", "E8", "E5", "FREE:parcel_holder"} <= set(listed)
    # Nothing shows a missed attempt yet, the merchant has not confirmed, and required items are open.
    assert not {"E3", "E4", "K1", "F1", "REPORT", "E6"} & set(listed)
    read_input = models.m["read_reply"].seen[-1]
    assert {"id": "E8", "question": "Whether the driver called or spoke to the customer", "yes_no": True} in (
        read_input["other_questions"])
    assert [q["id"] for q in read_input["asked"]] == ["Q1"] and read_input["reply"] == "No answer."
    assert all(q["id"] not in ("E1", "E6", "F1") for q in read_input["other_questions"])
    assert models.m["write_message"].seen[-1]["points"] == ["whether you called the customer",
                                                           "what happened with this delivery"]
    # He did not call: the call items drop out, and why-not and the parcel question become required.
    models.queue("read_reply", read("I did not call", points=[("Q2", True, "no"), ("Q3", True)]))
    models.queue("pick", pick("E3", "E4"))
    asyncio.run(play.reply("holder", "I did not call. Nothing to add."))
    listed = models.menus()[-1]
    assert {"E3", "E4"} <= set(listed) and not {"K1", "K3", "E8", "E0", "REPORT", "F1"} & set(listed)
    found = {item["id"]: item for item in models.m["pick"].seen[-1]["checklist"]}
    assert found["E8"]["answer"] == "no" and found["K1"]["status"] == "does not apply"


def test_a_later_plain_answer_corrects_an_earlier_one(tmp_path, models):
    play = started(tmp_path, models)
    models.queue("read_reply", read("I called the customer", points=[("Q1", True)], items=[("E8", "yes")]))
    models.queue("pick", pick("K1"))
    asyncio.run(play.reply("holder", "I called the customer."))
    assert "K1" in models.menus()[-1] and not {"E3", "E4"} & set(models.menus()[-1])
    # The answered yes/no item is still offered to the reader, with the answer so far; a text item is not.
    models.queue("read_reply", read("I did not call", points=[("Q2", True)], items=[("E8", "no")]))
    models.queue("pick", pick("E3", "E4"))
    asyncio.run(play.reply("holder", "Sorry, I said I called, but I did not."))
    offered = {item["id"]: item for item in models.m["read_reply"].seen[-1]["other_questions"]}
    assert offered["E8"]["answered_so_far"] == "yes" and "E0" not in offered
    listed = models.menus()[-1]
    assert {"E3", "E4"} <= set(listed) and "K1" not in listed
    found = {item["id"]: item for item in models.m["pick"].seen[-1]["checklist"]}
    assert found["E8"]["answer"] == "no" and found["K1"]["status"] == "answered"
    # A reply that mentions it without a plain yes or no keeps the answer.
    models.queue("read_reply", read("No point", points=[("Q3", True), ("Q4", False)], items=[("E8", None)]))
    models.queue("pick", pick("E4"))
    asyncio.run(play.reply("holder", "There was no point calling."))
    assert {i["id"]: i for i in models.m["pick"].seen[-1]["checklist"]}["E8"]["answer"] == "no"
    assert "answered_so_far" in menu.PROMPT["read_reply"] and "said_index" not in menu.PROMPT["read_reply"]


NO_ANSWER_HOUR = "no-answer-bad-hour"


def test_what_someone_can_do_now_is_known_only_by_asking_them(tmp_path, models):
    play = started(tmp_path, models, NO_ANSWER_HOUR)
    asyncio.run(play.reply("merchant", "Details are right."))
    # R110: a report of the past, read as an answer to the same-trip question nobody asked.
    models.queue("read_reply", read("I called twice, no answer", "I could not deliver", points=[("Q1", True)],
                                    items=[("E8", "yes"), ("F1", "no")]))
    models.queue("pick", pick("K1"))
    asyncio.run(play.reply("holder", "I called once each time, no answer, so I could not deliver."))
    # His own ability is not offered unasked; only the customer's side, which passed-on words can settle.
    assert [i["id"] for i in models.m["read_reply"].seen[-1]["other_questions"] if i["id"].startswith("F")] == [
        "F5"]
    models.queue("read_reply", read("I called 03 222333", points=[("Q2", True)], items=[("K1", None)]))
    models.queue("pick", pick("F1"))
    asyncio.run(play.reply("holder", "I called 03 222333."))
    listed = models.menus()[-1]
    assert {"F1", "REPORT"} <= set(listed)
    found = {item["id"]: item for item in models.m["pick"].seen[-1]["checklist"]}
    assert found["F1"]["status"] == "open" and "answer" not in found["F1"]  # nobody asked him
    assert models.m["write_message"].seen[-1]["points"] == ["whether you can still go there on this trip"]
    # Asked, he answers: now his own word counts, and the other same-trip items drop out.
    models.queue("read_reply", read("My route passes there only in the morning", points=[("Q3", True, "no")]))
    models.queue("pick", pick("REPORT"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "No, my route only passes there in the morning."))
    assert {"id": "Q3", "question": "whether you can still go there on this trip", "yes_no": True} in (
        models.m["read_reply"].seen[-1]["asked"])
    listed = models.menus()[-1]
    # He cannot go there on this trip: every same-trip item drops out, and the trip is ruled out.
    assert "REPORT" in listed and not {"F1", "F3", "F4", "F5", "F6"} & set(listed)
    trip = models.m["pick"].seen[-1]["this_trip"]
    assert trip["state"] == "ruled out: the driver can still go there on this trip is not so"
    found = {item["id"]: item for item in models.m["pick"].seen[-1]["checklist"]}
    assert found["F1"]["answer"] == "no"


def test_a_persons_own_word_on_the_trip_needs_the_question(tmp_path, models):
    play = started(tmp_path, models, REFUSED)
    asyncio.run(play.reply("merchant", "Details are right."))
    models.queue("read_reply", read("The customer refused", "I could not deliver", points=[("Q1", True)],
                                    items=[("E8", "yes")]))
    models.queue("pick", pick("R1"))
    asyncio.run(play.reply("holder", "The customer refused, so I could not deliver."))
    # A label is not the customer's words: R1 is still to be asked, and nothing marked it from the account.
    assert "R1" in models.menus()[-1] and "F1" not in models.menus()[-1]
    models.queue("read_reply", read("She said she does not want it now", points=[("Q2", True)]))
    models.queue("pick", pick("REPORT"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "She said she does not want it now."))
    assert "F1" in models.menus()[-1]


def test_a_bad_pick_is_refused_and_code_falls_back(tmp_path, models):
    play = started(tmp_path, models)
    models.queue("read_reply", read("I did not call", points=[("Q1", True)], items=[("E8", "no")]))
    models.queue("pick", pick("REPORT"), pick("K1"), pick("E3", "FREE:merchant", free_question="who called"))
    asyncio.run(play.reply("holder", "I did not call."))
    refusals = [seen.get("not_done") for seen in models.m["pick"].seen]
    assert refusals[0] is None
    assert refusals[1] == ["REPORT cannot be chosen now: first the required items: E3, E4."]
    assert refusals[2] == ["K1 cannot be chosen now: does not apply here: its condition is not met."]
    # Owner, 2026-11-12: no question chosen for the agent. Nothing is sent; the case is flagged for staff.
    assert [e.kind for e in play._trace()].count("menu_refused") == 3
    assert steps(play)[-1]["chosen"] == ["E0"] and len(sent_to(play, "Parcel holder")) == 1
    assert "flagged for a person (agent_stalled)" in play.status()


def reach_the_parcel_answer(tmp_path, models):
    play = started(tmp_path, models)
    asyncio.run(play.reply("merchant", "Details are right."))
    models.queue("read_reply", read("I did not call", points=[("Q1", True)], items=[("E8", "no")]))
    models.queue("pick", pick("E3", "E4"))
    asyncio.run(play.reply("holder", "I did not call."))
    models.queue("read_reply", read("There was no point", "The parcel is not with me",
                                    points=[("Q2", True), ("Q3", True, "no")]))
    return play


def test_no_way_forward_is_listed_once_the_parcel_is_not_with_the_holder(tmp_path, models):
    play = reach_the_parcel_answer(tmp_path, models)
    models.queue("pick", pick("REPORT"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "No point. I do not have it."))
    listed = models.menus()[-1]
    assert "REPORT" in listed and not {"F1", "F2", "F3", "F4", "E3", "E4"} & set(listed)
    assert {"E5", "E6", "FREE:merchant", "FREE:parcel_holder"} <= set(listed)
    [report] = sent_to(play, "Branch Manager")
    assert "The parcel was never loaded." in report and "No point. I do not have it." in report
    assert "Still open:" not in report
    # Their rejection comes first on the merchant's line (R105, R109); then their replies, word for word.
    assert ('What each person said:\n- Merchant: Rejected the cancellation: "Why cancel? The customer has been waiting '
            'and nobody called them." Details are right.\n- Parcel holder: I did not call. No point. I do not have it.'
            ) in report
    assert "found_so_far" in models.m["write_report"].seen[-1] and "menu" not in models.m["write_report"].seen[-1]


def test_the_free_question_is_asked_once(tmp_path, models):
    play = reach_the_parcel_answer(tmp_path, models)
    models.queue("pick", pick("FREE:parcel_holder", "E5"), pick("FREE:parcel_holder", free_question="where the parcel is"))
    asyncio.run(play.reply("holder", "No point. I do not have it."))
    assert "free question needs its words" in models.m["pick"].seen[-1]["not_done"][0]
    assert models.m["write_message"].seen[-1]["points"] == ["where the parcel is"]
    models.queue("read_reply", read("Probably at the warehouse", points=[("Q4", True)]))
    models.queue("pick", pick("REPORT"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "Probably at the warehouse."))
    assert not [i for i in models.menus()[-1] if i.startswith("FREE:")]


def test_the_customers_not_today_leaves_the_same_trip_question_to_the_driver(tmp_path, models):
    play = started(tmp_path, models, REFUSED)
    models.queue("read_reply", read("The customer is travelling"))
    asyncio.run(play.reply("merchant", "Details are right. The customer is travelling."))
    models.queue("read_reply", read("The customer refused", points=[("Q1", True)]))
    models.queue("pick", pick("R1"))
    asyncio.run(play.reply("holder", "I called and the customer refused."))
    assert "R1" in models.menus()[-1] and "REPORT" not in models.menus()[-1]
    models.queue("read_reply", read("The customer said not today, maybe next week", points=[("Q2", True)],
                                    items=[("E8", "yes")]))
    models.queue("pick", pick("REPORT"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "She said not today, I am not there, maybe next week."))
    listed = models.menus()[-1]
    # A real call was made: neither why-not nor the parcel question. What the driver can do now is his to say.
    assert not {"E3", "E4"} & set(listed) and {"REPORT", "E6", "F1"} <= set(listed)
    report = sent_to(play, "Branch Manager")[-1]
    assert ('- Merchant: Rejected the cancellation: "The customer did not refuse, they just asked for another day." '
            'Details are right. The customer is travelling.') in report
    assert "She said not today, I am not there, maybe next week." in report


def test_without_that_word_the_way_forward_is_listed_after_the_required_items(tmp_path, models):
    play = started(tmp_path, models, REFUSED)
    asyncio.run(play.reply("merchant", "Details are right."))
    models.queue("read_reply", read("The customer said the price was wrong", points=[("Q1", True)]))
    models.queue("pick", pick("R1"))
    asyncio.run(play.reply("holder", "At the door she said the price was wrong."))
    models.queue("read_reply", read("She said: this is not the price I agreed", points=[("Q2", True)]))
    models.queue("pick", pick("F1"))
    asyncio.run(play.reply("holder", "She said: this is not the price I agreed."))
    listed = models.menus()[-1]
    assert {"F1", "F5", "F6"} <= set(listed) and not {"F3", "F4"} & set(listed)
    assert models.m["pick"].seen[-1]["this_trip"] == {"state": "still open", "conditions": [
        {"id": "E4", "condition": "The parcel is with the driver", "now": "yes, as the record shows"},
        {"id": "F1", "condition": "The driver can still go there on this trip", "now": "not known yet"},
        {"id": "F5", "condition": "The customer can receive it at a time the driver can come on this trip",
         "now": "not known yet"},
        {"id": "F6", "condition": "What stopped the delivery is fixed or can be fixed now", "now": "not known yet"}]}
    models.queue("read_reply", read("I can still go there", points=[("Q3", True, "yes")]))
    models.queue("pick", pick("F5"))
    asyncio.run(play.reply("holder", "Yes I can."))
    assert {"F5", "F6"} <= set(models.menus()[-1]) and not {"F3", "F4"} & set(models.menus()[-1])
    assert models.m["write_message"].seen[-1]["points"] == ["whether the customer said they can receive it today"]
    # The customer can receive it: one try now becomes possible.
    models.queue("read_reply", read("The customer is home now", points=[("Q4", True, "yes")]))
    models.queue("pick", pick("F4"))
    asyncio.run(play.reply("merchant", "Yes, the customer is home now."))
    assert "F4" in models.menus()[-1] and models.m["pick"].seen[-1]["this_trip"]["state"] == "still open"
    assert models.m["write_message"].seen[-1]["kind"] == "request"


def test_the_customers_words_passed_on_by_the_driver_settle_their_side(tmp_path, models):
    play = started(tmp_path, models, REFUSED)
    asyncio.run(play.reply("merchant", "Details are right."))
    models.queue("read_reply", read("The customer said not today, maybe next week", points=[("Q1", True)],
                                    items=[("E8", "yes"), ("F5", "no")]))
    models.queue("pick", pick("R1"))
    asyncio.run(play.reply("holder", "I called, she said not today, maybe next week."))
    seen = models.m["pick"].seen[-1]
    assert seen["this_trip"]["state"] == "ruled out: the customer can receive it at a time the driver can come on this trip is not so"
    models.queue("read_reply", read("She said: not today, I am not there", points=[("Q2", True)]))
    models.queue("pick", pick("REPORT"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "She said: not today, I am not there."))
    listed = models.menus()[-1]
    # Only another receiver or place is left to ask about; the driver is not asked about this trip.
    assert "F3" in listed and not {"F1", "F4", "F5", "F6"} & set(listed)


def test_code_waits_while_an_answer_is_owed(tmp_path, models):
    play = started(tmp_path, models)
    asyncio.run(play.reply("merchant", "Details are right. Nobody called the customer."))
    assert models.m["pick"].seen == [] and len(sent_to(play, "Merchant")) == 1


def test_an_item_asked_twice_without_an_answer_is_covered_and_reported_as_open(tmp_path, models):
    play = started(tmp_path, models, REFUSED)
    asyncio.run(play.reply("merchant", "Details are right."))
    models.queue("read_reply", read("Refused", points=[("Q1", False)]))
    models.queue("pick", pick("E0", "R1"))
    asyncio.run(play.reply("holder", "Refused."))
    models.queue("read_reply", read("Refused", points=[("Q2", False), ("Q3", False)]))
    models.queue("pick", pick("R1"))
    asyncio.run(play.reply("holder", "Refused."))
    assert "E0" not in models.menus()[-1] and "R1" in models.menus()[-1]
    models.queue("read_reply", read("Refused", points=[("Q4", False)]))
    models.queue("pick", pick("REPORT"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "Refused."))
    assert "REPORT" in models.menus()[-1] and not {"E0", "R1"} & set(models.menus()[-1])
    [report] = sent_to(play, "Branch Manager")
    assert "Still open:\n- The parcel holder's own account" in report and "- The customer's own words when refusing" in report


def test_after_the_report_code_waits_and_an_approval_closes(tmp_path, models):
    play = reach_the_parcel_answer(tmp_path, models)
    models.queue("pick", pick("REPORT"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "No point. I do not have it."))
    picks = len(models.m["pick"].seen)
    models.queue("read_decision", {"kind": "approve", "quote": "Approved", "what_happens": "The branch checks.",
                                   "who_must_act": []})
    asyncio.run(play.reply("manager", "Approved"))
    assert len(models.m["pick"].seen) == picks
    assert "closed" in play.status().splitlines()[1]


def test_a_new_fact_after_the_report_can_go_to_the_manager(tmp_path, models):
    play = reach_the_parcel_answer(tmp_path, models)
    models.queue("pick", pick("REPORT"))
    models.queue("write_report", REPORT)
    asyncio.run(play.reply("holder", "No point. I do not have it."))
    models.queue("read_reply", read("The customer is leaving tomorrow"))
    models.queue("pick", pick("UPDATE", note="The merchant says the customer is leaving tomorrow."))
    # The first try is refused by the sending checks (no Arabic for someone whose language is unknown):
    # the update stays on the list until one is really sent.
    models.queue("pick", pick("UPDATE", note="The merchant says the customer is leaving tomorrow."))
    models.queue("write_message", {"text": "New: the customer is leaving tomorrow.", "arabic_text": None},
                 {"text": "New: the customer is leaving tomorrow.", "arabic_text": "جديد: الزبون يغادر غدا."})
    asyncio.run(play.reply("merchant", "By the way the customer leaves tomorrow."))
    assert models.menus()[-2:] == [["UPDATE", "WAIT"], ["UPDATE", "WAIT"]]
    assert "leaving tomorrow" in sent_to(play, "Branch Manager")[-1]
    assert steps(play)[-1]["chosen"] == ["WAIT"]


def test_the_pick_prompt_stays_small_and_schemas_load():
    assert len(menu.PROMPT["pick"].split()) < 600 and "decide" not in menu.PROMPT
    assert "also_settles" in menu.PROMPT["read_reply"] and "found_so_far" in menu.PROMPT["write_report"]
    assert set(menu.SCHEMAS) == set(menu.PROMPT)
    for schema in menu.SCHEMAS.values():
        schema.model_json_schema()

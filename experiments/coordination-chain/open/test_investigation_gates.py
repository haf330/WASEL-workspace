"""Offline gate checks. Scripted interpretations do not establish live model judgment."""

import asyncio

import open_design
import pytest
from investigation_gates import (
    Investigation,
    corrected_number_problem,
    phase,
    validate_sources,
)
from test_open import Models, ask, sent_to, started, step


@pytest.fixture
def models():
    return Models()


def point(message, text):
    return {"summary": text, "quotes": [{"message": message, "text": text}]}


def evidence_from(view, handling=None, available=False):
    incoming = [
        message
        for message in view["messages"]
        if message.get("from") == "parcel_holder"
    ]
    source = incoming[0]
    evidence = {
        key: point(source["number"], source["text"])
        for key in ("driver_account", "customer_account", "obstacle")
    }
    if handling:
        evidence["handling"] = {
            "kind": handling,
            "evidence": point(source["number"], source["text"]),
        }
    if available:
        evidence["driver_trip"] = {
            "answer": "yes",
            "evidence": point(source["number"], source["text"]),
        }
        evidence["customer_today"] = {
            "answer": "yes",
            "evidence": point(source["number"], source["text"]),
        }
    return evidence


def record(handling=None, available=False):
    return lambda view: step(
        "record_evidence",
        gate_record={
            "input_key": view["gates"]["input_key"],
            "evidence": evidence_from(view, handling, available),
        },
    )


def gated_ask(purpose, to, text, kind="question"):
    return {**ask(to, text, kind=kind), "purpose": purpose}


def handoff():
    return step(
        "handoff",
        handoff={
            "issue": "Unresolved issue needs the Branch Manager.",
            "next_owner": "Branch Manager",
        },
    )


def opened(tmp_path, models):
    return started(
        tmp_path,
        models,
        step("ask", ask=[ask("parcel_holder", "What happened?")]),
        step("wait"),
    )


def confirm_merchant(play, models):
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("merchant", "Details are correct."))


def test_early_feasibility_is_blocked_before_sending_any_part_of_a_batch(
    tmp_path, models
):
    play = opened(tmp_path, models)
    models.queue(
        "decide",
        step(
            "ask",
            ask=[
                ask("parcel_holder", "What prevented delivery?"),
                gated_ask(
                    "customer_today",
                    "merchant",
                    "Has the customer said whether they can receive this parcel today?",
                ),
            ],
        ),
        step("wait"),
    )
    asyncio.run(play.reply("holder", "The customer refused."))
    assert len(sent_to(play, "Parcel holder")) == 1
    assert sent_to(
        play, "Merchant"
    )  # Only the fixed confirmation, not a feasibility question.
    assert not any(
        "receive this parcel today" in text for text in sent_to(play, "Merchant")
    )
    assert (
        "not available in phase evidence" in models.m["decide"].seen[-1]["not_done"][0]
    )


def test_r126_price_proposal_goes_to_manager_before_trip_questions(tmp_path, models):
    play = opened(tmp_path, models)
    confirm_merchant(play, models)
    models.queue(
        "decide",
        step("check", check="order_details"),
        record("needs_manager"),
        step(
            "ask",
            ask=[
                gated_ask(
                    "driver_trip",
                    "parcel_holder",
                    "Can you still deliver this parcel on this trip?",
                )
            ],
        ),
        step(
            "ask",
            ask=[gated_ask("handling", "merchant", "Can you agree to collect 40?")],
        ),
        handoff(),
    )
    asyncio.run(
        play.reply(
            "holder",
            "Customer agreed 40, but the list says 50. Changing the amount needs staff.",
        )
    )
    seen = models.m["decide"].seen[-1]
    assert (
        seen["gates"]["phase"] == "manager"
        and seen["gates"]["available_questions"] == []
    )
    assert len(sent_to(play, "Parcel holder")) == 1
    assert not any(
        "agree" in text or "deliver this parcel on this trip" in text
        for text in sent_to(play, "Merchant")
    )


def test_handling_requires_account_obstacle_and_order_details_then_uses_neutral_words(
    tmp_path, models
):
    play = opened(tmp_path, models)
    confirm_merchant(play, models)
    models.queue(
        "decide",
        record(),
        step(
            "ask",
            ask=[
                gated_ask(
                    "handling", "merchant", "What can be done about this problem?"
                )
            ],
        ),
        step("check", check="order_details"),
        record(),
        step("ask", ask=[gated_ask("handling", "merchant", "Can you agree to 40?")]),
        step(
            "ask",
            ask=[
                gated_ask(
                    "handling", "merchant", "What can be done about this problem?"
                )
            ],
        ),
        step("wait"),
    )
    asyncio.run(
        play.reply(
            "holder", "The customer said the price was wrong, so delivery failed."
        )
    )
    seen = models.m["decide"].seen
    assert any(
        "handling is not available in phase evidence"
        in " ".join(view.get("not_done", []))
        for view in seen
    )
    assert any(
        "exactly; do not propose an agreement" in " ".join(view.get("not_done", []))
        for view in seen
    )
    assert any(
        "What can be done about this problem?" in text
        for text in sent_to(play, "Merchant")
    )
    assert any(
        "Parcel holder said: “The customer said the price was wrong, so delivery failed.”"
        in text
        for text in sent_to(play, "Merchant")
    )
    assert not any("Can you agree" in text for text in sent_to(play, "Merchant"))
    assert "GATE" in play.trace() and "evidence -> handling" in play.trace()


def test_new_reply_invalidates_the_gate_and_old_record_cannot_reopen_it(
    tmp_path, models
):
    play = opened(tmp_path, models)
    models.queue(
        "decide",
        step("check", check="order_details"),
        record("unchanged_delivery"),
        step(
            "ask",
            ask=[
                gated_ask(
                    "driver_trip",
                    "parcel_holder",
                    "Can you still deliver this parcel on this trip?",
                )
            ],
        ),
        step("wait"),
    )
    asyncio.run(
        play.reply(
            "holder",
            "The customer now wants it without any change; I had called at a bad time.",
        )
    )
    old_view = models.m["decide"].seen[-1]
    old_record = {
        "input_key": old_view["gates"]["input_key"],
        "evidence": old_view["gates"]["evidence"],
    }
    models.queue(
        "decide",
        step("record_evidence", gate_record=old_record),
        step(
            "ask",
            ask=[
                gated_ask(
                    "customer_today",
                    "merchant",
                    "Has the customer said whether they can receive this parcel today?",
                )
            ],
        ),
        step("wait"),
    )
    asyncio.run(
        play.reply("holder", "Correction: the customer now wants to change the amount.")
    )
    latest = models.m["decide"].seen[-1]
    assert (
        latest["gates"]["phase"] == "evidence" and latest["gates"]["previous_evidence"]
    )
    assert any(
        "stale" in " ".join(view.get("not_done", []))
        for view in models.m["decide"].seen
    )
    assert not any(
        "receive this parcel today" in text for text in sent_to(play, "Merchant")
    )


def test_volunteered_availability_is_reused_and_no_extra_request_is_available(
    tmp_path, models
):
    play = opened(tmp_path, models)
    models.queue(
        "decide",
        step("check", check="order_details"),
        record("unchanged_delivery", available=True),
        step(
            "ask",
            ask=[
                gated_ask(
                    "driver_trip",
                    "parcel_holder",
                    "Can you still deliver this parcel on this trip?",
                )
            ],
        ),
        step("ask", ask=[ask("parcel_holder", "Deliver it now.", kind="request")]),
        step("wait"),
    )
    asyncio.run(
        play.reply(
            "holder",
            "I can deliver; the customer can receive today. No change is needed.",
        )
    )
    seen = models.m["decide"].seen[-1]
    assert (
        seen["gates"]["phase"] == "ready" and seen["gates"]["available_questions"] == []
    )
    assert len(sent_to(play, "Parcel holder")) == 1


def test_gate_record_rejects_outgoing_or_wrong_speaker_quotes(tmp_path, models):
    play = opened(tmp_path, models)

    def wrong(view):
        evidence = evidence_from(view)
        outgoing = next(message for message in view["messages"] if "to" in message)
        evidence["obstacle"] = point(outgoing["number"], "What happened?")
        return step(
            "record_evidence",
            gate_record={"input_key": view["gates"]["input_key"], "evidence": evidence},
        )

    models.queue("decide", wrong, step("wait"))
    asyncio.run(play.reply("holder", "The customer could not answer then."))
    assert (
        "must quote an incoming message" in models.m["decide"].seen[-1]["not_done"][0]
    )
    sources = {1: {"from": "merchant", "text": "I can receive it."}}
    evidence = Investigation.model_validate(
        {"driver_trip": {"answer": "yes", "evidence": point(1, "I can receive it.")}}
    )
    assert validate_sources(evidence, sources)


@pytest.mark.parametrize("missing", ["driver_account", "customer_account", "obstacle"])
def test_partial_evidence_cannot_open_handling(missing):
    fields = {
        key: point(1, "An incoming account.")
        for key in ("driver_account", "customer_account", "obstacle")
    }
    fields.pop(missing)
    assert phase(Investigation.model_validate(fields), True) == "evidence"


def test_unknown_or_negative_availability_goes_to_manager():
    fields = {
        key: point(1, "An incoming account.")
        for key in ("driver_account", "customer_account", "obstacle")
    }
    fields["handling"] = {
        "kind": "unchanged_delivery",
        "evidence": point(1, "No change needed."),
    }
    for answer in ("no", "unknown"):
        fields["customer_today"] = {
            "answer": answer,
            "evidence": point(1, "No available answer."),
        }
        assert phase(Investigation.model_validate(fields), True) == "manager"


def test_corrected_call_needs_a_merchant_number_and_a_different_supported_previous_number():
    sources = {
        1: {"from": "parcel_holder", "text": "I called 03 000111."},
        2: {"from": "merchant", "text": "Use 03 909090 instead."},
    }
    fields = {
        "driver_account": point(1, sources[1]["text"]),
        "handling": {
            "kind": "corrected_number_call",
            "evidence": point(2, sources[2]["text"]),
            "number": "03 909090",
            "previous_number": "03 000111",
        },
    }
    assert (
        corrected_number_problem(Investigation.model_validate(fields), {}, sources)
        is None
    )
    for number, previous in (
        ("03 909090", "03 909090"),
        ("03 222333", "03 000111"),
        ("03 909090", "03 222333"),
    ):
        fields["handling"].update(number=number, previous_number=previous)
        assert corrected_number_problem(
            Investigation.model_validate(fields), {}, sources
        )


def test_no_tell_bypass_to_people_during_investigation(tmp_path, models):
    play = started(
        tmp_path,
        models,
        step(
            "tell",
            tell={
                "to": "merchant",
                "kind": "answer",
                "note": "Agree to 40 so the driver can deliver.",
            },
        ),
        step("wait"),
    )
    assert not any("Agree to 40" in text for text in sent_to(play, "Merchant"))
    assert models.m["write_message"].seen == []


def test_reporting_unknowns_is_available_without_opening_later_gates(tmp_path, models):
    from test_open import REPORT

    play = opened(tmp_path, models)
    confirm_merchant(play, models)
    models.queue("decide", step("report"))
    models.queue(
        "write_report",
        {**REPORT, "problem_clear": False, "cause": "Unknown: the driver is unsure."},
    )
    asyncio.run(play.reply("holder", "I do not know what happened."))
    assert len(sent_to(play, "Branch Manager")) == 1
    assert models.m["decide"].seen[-1]["gates"]["phase"] == "evidence"
    models.queue(
        "decide",
        step(
            "tell",
            tell={
                "to": "parcel_holder",
                "kind": "answer",
                "note": "Collect 40 and deliver it.",
            },
        ),
        step("wait"),
    )
    asyncio.run(play.reply("merchant", "Any update?"))
    assert not any("Collect 40" in text for text in sent_to(play, "Parcel holder"))
    assert "Before a manager decision" in models.m["decide"].seen[-1]["not_done"][0]


def test_corrected_number_call_is_sourced_gated_and_not_requested_twice(
    tmp_path, models
):
    play = opened(tmp_path, models)
    models.queue("decide", step("wait"))
    asyncio.run(
        play.reply(
            "holder",
            "I called but could not reach them. I can still deliver this trip.",
        )
    )

    def corrected(view):
        evidence = evidence_from(view)
        merchant = next(m for m in view["messages"] if m.get("from") == "merchant")
        evidence["handling"] = {
            "kind": "corrected_number_call",
            "evidence": point(merchant["number"], merchant["text"]),
            "number": "03 909090",
            "previous_number": view["tool_results"]["order_details"]["current"][
                "customer_phone"
            ],
        }
        evidence["driver_trip"] = {
            "answer": "yes",
            "evidence": evidence["driver_account"],
        }
        evidence["customer_today"] = {
            "answer": "yes",
            "evidence": point(merchant["number"], merchant["text"]),
        }
        return step(
            "record_evidence",
            gate_record={"input_key": view["gates"]["input_key"], "evidence": evidence},
        )

    def request(view):
        [option] = view["gates"]["available_questions"]
        return step(
            "ask",
            ask=[
                {
                    **ask(option["to"], option["question"], kind=option["kind"]),
                    "purpose": option["purpose"],
                }
            ],
        )

    models.queue(
        "decide", step("check", check="order_details"), corrected, request, step("wait")
    )
    asyncio.run(
        play.reply("merchant", "Use 03 909090 instead. The customer can receive today.")
    )
    assert any(
        "Please call +9613909090 and tell me what happens." in text
        for text in sent_to(play, "Parcel holder")
    )
    before = len(sent_to(play, "Parcel holder"))
    models.queue("decide", corrected, request, handoff())
    asyncio.run(play.reply("holder", "I called; no answer."))
    assert len(sent_to(play, "Parcel holder")) == before
    assert "already requested" in models.m["decide"].seen[-1]["not_done"][0]


def test_changed_record_values_invalidate_saved_gates_and_require_a_fresh_check(
    tmp_path, models, monkeypatch
):
    play = opened(tmp_path, models)
    original = open_design.OpenAgent._gate_inputs
    change_values = False

    def inputs(self, tools):
        if change_values:
            tools.confirm_values = {**tools.confirm_values, "order_price": "999"}
        return original(self, tools)

    monkeypatch.setattr(open_design.OpenAgent, "_gate_inputs", inputs)
    models.queue(
        "decide",
        step("check", check="order_details"),
        record("unchanged_delivery"),
        step("wait"),
    )
    asyncio.run(
        play.reply(
            "holder",
            "The customer said to deliver without changes after a missed call.",
        )
    )
    assert models.m["decide"].seen[-1]["gates"]["phase"] == "trip"
    change_values = True
    models.queue(
        "decide",
        step(
            "ask",
            ask=[
                gated_ask(
                    "driver_trip",
                    "parcel_holder",
                    "Can you still deliver this parcel on this trip?",
                )
            ],
        ),
        handoff(),
    )
    # A new coordinator is made for every reply; gate records must survive and be rechecked.
    asyncio.run(play.reply("merchant", "The price may have changed."))
    latest = models.m["decide"].seen[-1]
    assert (
        latest["gates"]["phase"] == "evidence"
        and not latest["gates"]["order_details_checked"]
    )
    assert latest["gates"]["previous_evidence"]
    assert len(sent_to(play, "Parcel holder")) == 1


@pytest.mark.parametrize(
    "number,text", [(999, "An account."), (1, "Words not in the message."), (1, " ")]
)
def test_invalid_quotes_do_not_establish_evidence(number, text):
    sources = {1: {"from": "parcel_holder", "text": "An account."}}
    evidence = Investigation.model_validate({"obstacle": point(number, text)})
    assert validate_sources(evidence, sources)


def test_opening_rejection_is_available_without_reasking_the_merchant(tmp_path, models):
    play = opened(tmp_path, models)

    def use_opening(view):
        evidence = evidence_from(view)
        opening = view["gates"]["opening_source"]
        evidence["customer_account"] = point(opening["message"], opening["text"])
        return step(
            "record_evidence",
            gate_record={"input_key": view["gates"]["input_key"], "evidence": evidence},
        )

    models.queue(
        "decide", step("check", check="order_details"), use_opening, step("wait")
    )
    asyncio.run(
        play.reply(
            "holder", "I called too early and the customer could not answer then."
        )
    )
    gates = models.m["decide"].seen[-1]["gates"]
    assert gates["phase"] == "handling"
    assert gates["evidence"]["customer_account"]["quotes"][0]["message"] == 0
    assert not any(
        "What did the customer" in text for text in sent_to(play, "Merchant")
    )


def test_a_previous_holder_cannot_supply_current_driver_availability():
    sources = {
        1: {
            "from": "parcel_holder",
            "text": "I can deliver today.",
            "current_holder": False,
        }
    }
    evidence = Investigation.model_validate(
        {"driver_trip": {"answer": "yes", "evidence": point(1, "I can deliver today.")}}
    )
    assert validate_sources(evidence, sources) == [
        "driver_trip must quote the current driver's own incoming message."
    ]
    ask_value = open_design.Ask.model_validate(
        {
            **gated_ask(
                "driver_trip",
                "parcel_holder",
                "Can you still deliver this parcel on this trip?",
            ),
            "holder_step": 1,
        }
    )
    from investigation_gates import check_question

    assert (
        "previous holder"
        in check_question(ask_value, "trip", Investigation(), False)[0]
    )

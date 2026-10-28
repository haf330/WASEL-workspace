"""Offline pytest suite and standalone runner. From WASEL-workspace run:

    python -B experiments/stage2-span-grounding/test_stage2_span_grounding.py

Uses the existing source package and local environment; installs nothing. Bytecode
and pytest caches are disabled; temporary files stay under
scratch/stage2-span-grounding/. Use the existing application development environment.
Network access is forbidden by an autouse fixture, including DNS lookups.
"""

import socket
import sys
from datetime import timedelta
from decimal import Decimal
from pathlib import Path
from uuid import uuid4

sys.dont_write_bytecode = True
EXPERIMENT = Path(__file__).resolve().parent
WORKSPACE = EXPERIMENT.parent.parent
SCRATCH = WORKSPACE / "scratch" / "stage2-span-grounding"
sys.path.insert(0, str(WORKSPACE / "WASEL" / "src"))
sys.path.insert(0, str(EXPERIMENT))

import pytest  # noqa: E402
from pydantic import ValidationError  # noqa: E402
from stage2_lebanese_intake_cases import CASE_BY_ID, CASES, evidence  # noqa: E402
from stage2_span_grounding_prototype import (  # noqa: E402
    SLOT_FIELDS,
    Correction,
    GroundingError,
    MissingField,
    SpanGroundedOrder,
    completion_signal_for,
    normalize_price_excerpt,
    slot_payload,
    validate_extraction,
)
from wasel_core.domain.models import CanonicalOrderDraft  # noqa: E402
from wasel_core.domain.records import Record  # noqa: E402


@pytest.fixture(autouse=True)
def forbid_network(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("This scratch suite must never attempt network access")

    monkeypatch.setattr(socket.socket, "connect", forbidden)
    monkeypatch.setattr(socket.socket, "connect_ex", forbidden)
    monkeypatch.setattr(socket, "create_connection", forbidden)
    monkeypatch.setattr(socket, "getaddrinfo", forbidden)


def revised(record, **updates):
    return type(record).model_validate({**record.model_dump(), **updates})


def without_slot(record, field):
    return revised(record, **slot_payload(field, None, None, None))


def append_message(case, text, *, direction="incoming", reply_to=None):
    previous = case.messages[-1]
    identity = revised(
        previous.identity,
        message_id=f"m{len(case.messages) + 1}",
        sender_reference=case.context.sender_reference
        if direction == "incoming"
        else "synthetic:assistant",
    )
    message = revised(
        previous,
        identity=identity,
        text=text,
        direction=direction,
        reply_to_message_id=reply_to,
        recorded_at=previous.recorded_at + timedelta(minutes=1),
    )
    return (*case.messages, message)


def run(case, record=None, messages=None, context=None):
    return validate_extraction(
        record if record is not None else case.extraction,
        messages if messages is not None else case.messages,
        context if context is not None else case.context,
    )


@pytest.mark.parametrize("case", CASES, ids=lambda case: case.case_id)
def test_all_thirty_reference_conversations(case):
    result = run(case)
    assert result.ready_for_checking is case.expected_ready
    assert result.blockers == case.expected_blockers
    # UUID, timestamps, decimals, source-reference ordering and all serialized
    # output stay identical across repeated validation and a JSON round trip.
    assert result.model_dump_json() == run(case).model_dump_json()
    round_trip = SpanGroundedOrder.model_validate_json(case.extraction.model_dump_json())
    assert result.model_dump_json() == run(case, record=round_trip).model_dump_json()
    if not case.expected_ready:
        assert result.draft is None
        return
    assert type(result.draft) is CanonicalOrderDraft
    actual = result.draft.model_dump(mode="json")
    for key, value in case.expected_values.items():
        assert actual[key] == value, (case.case_id, key, actual[key], value)
    assert actual["merchant_id"] == case.context.merchant_id
    assert actual["created_by"] == case.context.created_by
    assert actual["draft_id"] == str(case.context.draft_id)
    assert actual["source_channel"] == "whatsapp"
    # Existing core contract is used again, with no test-local replacement model.
    validated = CanonicalOrderDraft.model_validate(result.draft.model_dump())
    assert validated == result.draft


@pytest.mark.parametrize(
    "case", [c for c in CASES if not c.expected_ready], ids=lambda c: c.case_id
)
def test_every_blocked_reference_halts_before_canonical_construction(case, monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("Canonical construction must not run for blocked intake")

    monkeypatch.setattr(CanonicalOrderDraft, "model_validate", forbidden)
    result = run(case)
    assert result.draft is None
    assert result.blockers == case.expected_blockers


def test_reference_inventory_and_requested_coverage():
    assert len(CASES) == len(CASE_BY_ID) == 30
    assert all(len(case.messages) >= 2 for case in CASES)
    assert sum(case.expected_ready for case in CASES) == 18
    tags = {tag for case in CASES for tag in case.tags}
    assert {
        "arabic_words",
        "arabic_digits",
        "arabizi",
        "mixed",
        "price_correction",
        "phone_correction",
        "floor_correction",
        "reply",
        "arabic_negation",
        "arabizi_negation",
        "pause",
        "silence",
        "negated_completion",
        "conflict",
        "unresolved_reference",
        "currency_ambiguity",
        "wa-summary",
        "mixed_intent",
    } <= tags
    assert {field for case in CASES for field in SLOT_FIELDS if case.extraction.span(field)} == set(
        SLOT_FIELDS
    )
    assert issubclass(SpanGroundedOrder, Record)
    import wasel_core.domain.models as models

    assert Path(models.__file__).resolve().is_relative_to(WORKSPACE / "WASEL" / "src")


def test_flat_business_schema_and_structured_uncertainty_lists():
    fields = SpanGroundedOrder.model_fields
    for field in SLOT_FIELDS:
        assert {
            f"{field}_{suffix}"
            for suffix in ("source_message_id", "source_excerpt", "normalized_value")
        } <= fields.keys()
    assert "order" not in fields and "slots" not in fields
    for case_id, field in (
        ("c22", "missing_fields"),
        ("c23", "unresolved_references"),
        ("c25", "source_conflicts"),
        ("c29", "intent_ambiguities"),
    ):
        serialized = CASE_BY_ID[case_id].extraction.model_dump(mode="json")[field]
        assert isinstance(serialized, list) and isinstance(serialized[0], dict)


@pytest.mark.parametrize("field", SLOT_FIELDS)
@pytest.mark.parametrize("suffix", ("source_message_id", "source_excerpt", "normalized_value"))
def test_partial_slot_triples_are_invalid(field, suffix):
    # c30 covers every extracted business field.
    payload = CASE_BY_ID["c30"].extraction.model_dump()
    payload[f"{field}_{suffix}"] = None
    with pytest.raises(ValidationError, match="supply all three"):
        SpanGroundedOrder.model_validate(payload)


@pytest.mark.parametrize(
    "change,code",
    (
        ({"customer_name_source_message_id": "not-a-message"}, "unknown_source_message"),
        ({"customer_name_source_excerpt": "سارة  ناصر"}, "excerpt_not_verbatim_substring"),
        ({"customer_name_source_excerpt": "ساره ناصر"}, "excerpt_not_verbatim_substring"),
        ({"order_price_source_excerpt": "30 USD"}, "excerpt_not_verbatim_substring"),
        ({"order_price_normalized_value": "300"}, "normalization_mismatch:order_price"),
        ({"currency_normalized_value": "LBP"}, "normalization_mismatch:currency"),
        (
            {"customer_phone_normalized_value": "+96171222222"},
            "normalization_mismatch:customer_phone",
        ),
    ),
)
def test_fabricated_or_misnormalized_slot_is_rejected(change, code):
    case = CASE_BY_ID["c01"]
    with pytest.raises(GroundingError, match=code):
        run(case, record=revised(case.extraction, **change))


@pytest.mark.parametrize(
    "case_id,replacement",
    (
        ("c15", "تدق عالجرس، اتصل قبل ما توصل"),
        ("c16", "tde2 3al jaras, de2 telephone"),
    ),
)
def test_negation_cannot_be_removed_from_normalized_instructions(case_id, replacement):
    case = CASE_BY_ID[case_id]
    with pytest.raises(GroundingError, match="normalization_mismatch:delivery_instructions"):
        run(
            case,
            record=revised(case.extraction, delivery_instructions_normalized_value=replacement),
        )


@pytest.mark.parametrize(
    "case_id,clipped",
    (
        ("c15", "تدق عالجرس، اتصل قبل ما توصل"),
        ("c16", "tde2 3al jaras, de2 telephone"),
    ),
)
def test_verbatim_instruction_substring_cannot_cut_off_adjacent_negation(case_id, clipped):
    case = CASE_BY_ID[case_id]
    record = revised(
        case.extraction,
        **slot_payload("delivery_instructions", "m3", clipped, clipped),
    )
    assert clipped in case.messages[2].text
    with pytest.raises(GroundingError, match="span_cuts_negation"):
        run(case, record=record)


def test_cross_message_excerpt_is_not_a_span():
    case = CASE_BY_ID["c01"]
    excerpt = case.messages[0].text + " " + case.messages[1].text
    record = revised(case.extraction, **slot_payload("original_address", "m1", excerpt, excerpt))
    with pytest.raises(GroundingError, match="excerpt_not_verbatim_substring"):
        run(case, record=record)


def test_outgoing_prompts_are_not_business_evidence():
    case = CASE_BY_ID["c12"]
    record = revised(
        case.extraction, **slot_payload("customer_name", "m4", "الرقم الأساسي", "الرقم الأساسي")
    )
    with pytest.raises(GroundingError, match="business_evidence_must_be_incoming"):
        run(case, record=record)


@pytest.mark.parametrize(
    "field,value",
    (
        ("merchant_id", "foreign-merchant"),
        ("conversation_id", uuid4()),
    ),
)
def test_foreign_messages_are_rejected(field, value):
    case = CASE_BY_ID["c01"]
    messages = (revised(case.messages[0], **{field: value}), *case.messages[1:])
    with pytest.raises(GroundingError, match="conversation_scope_mismatch"):
        run(case, messages=messages)


@pytest.mark.parametrize(
    "field,value",
    (
        ("sender_reference", "foreign-sender"),
        ("integration_reference", "foreign-integration"),
        ("channel", "portal"),
    ),
)
def test_foreign_message_identity_is_rejected(field, value):
    case = CASE_BY_ID["c01"]
    identity = revised(case.messages[0].identity, **{field: value})
    messages = (revised(case.messages[0], identity=identity), *case.messages[1:])
    with pytest.raises(GroundingError, match="conversation_scope_mismatch"):
        run(case, messages=messages)


def test_duplicate_message_ids_cannot_hide_a_source():
    case = CASE_BY_ID["c01"]
    message = revised(case.messages[1], identity=case.messages[0].identity)
    with pytest.raises(GroundingError, match="duplicate_message_id"):
        run(case, messages=(case.messages[0], message, *case.messages[2:]))


def test_message_order_is_not_silently_sorted():
    case = CASE_BY_ID["c01"]
    with pytest.raises(GroundingError, match="messages_out_of_order"):
        run(case, messages=(case.messages[1], case.messages[0], *case.messages[2:]))


def test_empty_conversation_is_invalid():
    with pytest.raises(GroundingError, match="empty_conversation"):
        run(CASE_BY_ID["c01"], messages=())


def test_pydantic_model_copy_cannot_bypass_boundary_validation():
    case = CASE_BY_ID["c01"]
    forged = case.extraction.model_copy(update={"customer_name_source_excerpt": None})
    with pytest.raises(ValidationError, match="supply all three"):
        run(case, record=forged)
    forged = case.extraction.model_copy(update={"undeclared_business_field": "invented"})
    # Unknown fields are also rejected on ordinary payload construction.
    with pytest.raises(ValidationError, match="Extra inputs"):
        SpanGroundedOrder.model_validate(
            {**forged.model_dump(), "undeclared_business_field": "invented"}
        )


def test_missing_fields_must_honestly_match_absent_required_values():
    case = CASE_BY_ID["c01"]
    record = without_slot(case.extraction, "customer_phone")
    with pytest.raises(GroundingError, match="missing_fields_do_not_match"):
        run(case, record=record)
    record = revised(
        record, missing_fields=(MissingField(field="customer_phone", reason="Not supplied"),)
    )
    assert run(case, record=record).blockers == ("missing_fields",)
    record = revised(
        case.extraction, missing_fields=(MissingField(field="currency", reason="Incorrect"),)
    )
    with pytest.raises(GroundingError, match="missing_fields_do_not_match"):
        run(case, record=record)


@pytest.mark.parametrize("case_id", ("c23", "c25", "c29"))
def test_uncertainty_evidence_is_grounded_too(case_id):
    case = CASE_BY_ID[case_id]
    payload = case.extraction.model_dump()
    if case_id == "c23":
        payload["unresolved_references"][0]["evidence"]["source_excerpt"] = "fabricated"
    elif case_id == "c25":
        payload["source_conflicts"][0]["candidates"][1]["source_excerpt"] = "fabricated"
    else:
        payload["intent_ambiguities"][0]["evidence"][0]["source_excerpt"] = "fabricated"
    with pytest.raises(GroundingError, match="excerpt_not_verbatim_substring"):
        run(case, record=SpanGroundedOrder.model_validate(payload))


def test_conflict_needs_two_distinct_sources():
    case = CASE_BY_ID["c25"]
    issue = case.extraction.source_conflicts[0]
    issue = revised(issue, candidates=(issue.candidates[0], issue.candidates[0]))
    with pytest.raises(GroundingError, match="conflict_requires_distinct_evidence"):
        run(case, record=revised(case.extraction, source_conflicts=(issue,)))


@pytest.mark.parametrize("case_id", ("c08", "c09", "c10", "c11"))
def test_stale_pre_correction_slots_are_rejected(case_id):
    case = CASE_BY_ID[case_id]
    change = case.extraction.corrections[0]
    prior_value = {"c08": "20", "c09": "+96171111111", "c10": "الطابق الثالث", "c11": "USD"}[
        case_id
    ]
    record = revised(
        case.extraction,
        **slot_payload(
            change.field,
            change.previous.source_message_id,
            change.previous.source_excerpt,
            prior_value,
        ),
    )
    with pytest.raises(GroundingError, match="selected_slot_is_not_latest_explicit_correction"):
        run(case, record=record)


def test_correction_cannot_run_backwards_or_cite_another_signal():
    case = CASE_BY_ID["c08"]
    change = case.extraction.corrections[0]
    backwards = revised(change, previous=change.replacement, replacement=change.previous)
    with pytest.raises(GroundingError, match="correction_must_follow"):
        run(case, record=revised(case.extraction, corrections=(backwards,)))
    elsewhere = revised(change, correction_signal=evidence("m2", "السعر"))
    with pytest.raises(GroundingError, match="correction_signal_must_be_in_replacement_message"):
        run(case, record=revised(case.extraction, corrections=(elsewhere,)))


def test_consecutive_corrections_need_an_unbroken_chain():
    case = CASE_BY_ID["c08"]
    messages = append_message(case, "تصحيح تاني السعر 35")
    second = Correction(
        field="order_price",
        previous=evidence("m3", "30"),
        replacement=evidence("m5", "35"),
        correction_signal=evidence("m5", "تصحيح تاني"),
    )
    record = revised(
        case.extraction,
        **slot_payload("order_price", "m5", "35", "35"),
        corrections=(*case.extraction.corrections, second),
    )
    assert run(case, record=record, messages=messages).draft.order_price == Decimal("35")
    broken = revised(second, previous=evidence("m2", "20"))
    record = revised(record, corrections=(*case.extraction.corrections, broken))
    with pytest.raises(GroundingError, match="broken_correction_chain"):
        run(case, record=record, messages=messages)


def test_reply_annotation_must_match_actual_message_metadata():
    case = CASE_BY_ID["c13"]
    reference = revised(case.extraction.resolved_references[0], target_message_id="m3")
    with pytest.raises(GroundingError, match="reply_target_mismatch"):
        run(case, record=revised(case.extraction, resolved_references=(reference,)))
    reference = revised(reference, target_message_id="missing")
    with pytest.raises(GroundingError, match="unknown_reply_target"):
        run(case, record=revised(case.extraction, resolved_references=(reference,)))
    with pytest.raises(GroundingError, match="reply_link_requires_resolution_or_uncertainty"):
        run(case, record=revised(case.extraction, resolved_references=()))


def test_reply_cannot_reference_the_future():
    case = CASE_BY_ID["c13"]
    messages = list(case.messages)
    messages[3] = revised(messages[3], reply_to_message_id="m5")
    reference = revised(case.extraction.resolved_references[0], target_message_id="m5")
    with pytest.raises(GroundingError, match="reply_target_must_precede_answer"):
        run(
            case,
            record=revised(case.extraction, resolved_references=(reference,)),
            messages=messages,
        )


def test_unresolved_reply_metadata_is_checked():
    case = CASE_BY_ID["c24"]
    issue = revised(case.extraction.unresolved_references[0], target_message_id="another-id")
    with pytest.raises(GroundingError, match="unresolved_reply_target_mismatch"):
        run(case, record=revised(case.extraction, unresolved_references=(issue,)))


@pytest.mark.parametrize("case_id", ("c18", "c19", "c20", "c21"))
def test_pause_silence_acknowledgment_and_negation_cannot_be_forged_as_completion(case_id):
    case = CASE_BY_ID[case_id]
    last = case.messages[-1]
    forged = revised(
        case.extraction,
        completion_status="explicit_complete",
        completion_source_message_id=last.identity.message_id,
        completion_source_excerpt=last.text,
    )
    with pytest.raises(GroundingError, match="completion_status_mismatch"):
        run(case, record=forged)


def test_completion_evidence_must_be_the_whole_actual_signal():
    case = CASE_BY_ID["c01"]
    record = revised(case.extraction, completion_source_excerpt="خلص")
    with pytest.raises(GroundingError, match="completion_evidence_mismatch"):
        run(case, record=record)


@pytest.mark.parametrize(
    "text",
    (
        "العنوان جنب محل خلص",
        "he said done but I'm still typing",
        "أكدت الطلب؟",
        "أكيد",
        "confirmed",
        "لسا ناقص الرقم",
    ),
)
def test_unknown_sentences_and_final_approval_are_not_entry_completion(text):
    case = CASE_BY_ID["c19"]
    messages = append_message(case, text)
    assert completion_signal_for(messages) == ("collecting", None)
    assert run(case, messages=messages).draft is None


def test_outgoing_completion_prompt_cannot_finish_entry():
    case = CASE_BY_ID["c19"]
    messages = append_message(case, "هيدي كل التفاصيل", direction="outgoing")
    assert completion_signal_for(messages) == ("collecting", None)
    assert run(case, messages=messages).blockers == ("completion:collecting",)


def test_cancelled_entry_never_constructs_a_draft():
    case = CASE_BY_ID["c01"]
    messages = append_message(case, "الغي إدخال الطلب")
    record = revised(
        case.extraction,
        completion_status="cancelled",
        completion_source_message_id="m5",
        completion_source_excerpt="الغي إدخال الطلب",
    )
    assert run(case, record=record, messages=messages).blockers == ("completion:cancelled",)


def test_answer_to_missing_detail_reuses_prior_completion():
    case = CASE_BY_ID["c22"]
    messages = append_message(case, "الرقم 71 333 333")
    record = revised(
        case.extraction,
        **slot_payload("customer_phone", "m4", "71 333 333", "+96171333333"),
        missing_fields=(),
    )
    result = run(case, record=record, messages=messages)
    assert result.ready_for_checking
    assert result.extraction.completion_source_message_id == "m3"
    assert result.draft.customer_phone == "+96171333333"


@pytest.mark.parametrize(
    "field,excerpt,value,error",
    (
        ("customer_name", "123", "123", "customer name cannot contain only digits"),
        ("order_price", "-1", "-1", "greater than or equal to 0"),
        ("parcel_count", "0", 0, "greater than 0"),
        ("weight_kg", "-1", "-1", "greater than 0"),
        ("map_link", "not-a-url", "not-a-url", "valid URL"),
    ),
)
def test_complete_grounded_slots_must_pass_the_real_canonical_contract(
    field, excerpt, value, error
):
    case = CASE_BY_ID["c01"]
    messages = append_message(case, excerpt)
    record = revised(case.extraction, **slot_payload(field, "m5", excerpt, value))
    with pytest.raises(ValidationError, match=error):
        run(case, record=record, messages=messages)


@pytest.mark.parametrize(
    "field,value",
    (
        ("order_price_normalized_value", 18.45),
        ("weight_kg_normalized_value", 1.25),
        ("order_price_normalized_value", True),
        ("parcel_count_normalized_value", True),
        ("fragile_normalized_value", "false"),
    ),
)
def test_float_amounts_and_coerced_business_types_are_rejected(field, value):
    with pytest.raises(ValidationError):
        revised(CASE_BY_ID["c30"].extraction, **{field: value})


@pytest.mark.parametrize(
    "excerpt,amount",
    (
        ("ثلاثين دولار", "30"),
        ("خمسة وعشرين الف", "25000"),
        ("tletin dollar", "30"),
        ("khamsa w 3eshreen alf", "25000"),
        ("۲۵۰۰۰", "25000"),
        ("٢٥٬٠٠٠", "25000"),
        ("18.4500", "18.4500"),
    ),
)
def test_bounded_offline_price_normalization(excerpt, amount):
    assert str(normalize_price_excerpt(excerpt)) == amount


@pytest.mark.parametrize("excerpt", ("حوالي تلاتين", "30 or 40", "25,00", "NaN", "inf", "30 USD"))
def test_unsupported_or_ambiguous_prices_fail_closed(excerpt):
    with pytest.raises(GroundingError, match="unsupported_price_excerpt"):
        normalize_price_excerpt(excerpt)


def test_default_currency_is_trusted_context_without_a_fabricated_span():
    case = CASE_BY_ID["c06"]
    assert case.extraction.currency_normalized_value is None
    assert run(case).draft.currency == "USD"
    with pytest.raises(GroundingError, match="missing_fields_do_not_match"):
        run(case, context=revised(case.context, default_currency=None))


def test_national_phone_requires_known_country_context():
    case = CASE_BY_ID["c01"]
    with pytest.raises(GroundingError, match="phone_region_required"):
        run(case, context=revised(case.context, phone_region=None))


def test_invalid_primary_phone_is_not_rescued_by_an_alternate():
    case = CASE_BY_ID["c30"]
    messages = append_message(case, "123")
    record = revised(case.extraction, **slot_payload("customer_phone", "m6", "123", "123"))
    with pytest.raises(GroundingError, match="invalid_phone_excerpt"):
        run(case, record=record, messages=messages)


def test_exact_decimal_precision_optional_defaults_and_provenance():
    assert str(run(CASE_BY_ID["c06"]).draft.order_price) == "18.4500"
    draft = run(CASE_BY_ID["c01"]).draft
    assert draft.parcel_count == 1
    assert CASE_BY_ID["c01"].extraction.parcel_count_source_excerpt is None
    result = run(CASE_BY_ID["c13"])
    assert result.draft.source_references == ("m1", "m2", "m4", "m5")
    assert "m3" not in result.draft.source_references  # delivery fee is not COD


def test_unknown_business_fields_and_blank_evidence_are_rejected():
    with pytest.raises(ValidationError, match="Extra inputs"):
        SpanGroundedOrder.model_validate({"invented_slot": "value"})
    with pytest.raises(ValidationError):
        revised(CASE_BY_ID["c01"].extraction, customer_name_source_excerpt="")
    with pytest.raises(ValidationError, match="frozen"):
        CASE_BY_ID["c01"].extraction.customer_name_normalized_value = "Changed"


if __name__ == "__main__":
    SCRATCH.mkdir(parents=True, exist_ok=True)
    raise SystemExit(
        pytest.main(
            [
                str(Path(__file__).resolve()),
                str(EXPERIMENT / "test_stage2_span_grounding_experiment.py"),
                str(EXPERIMENT / "test_stage2_integration_boundary.py"),
                "-q",
                "-p",
                "no:cacheprovider",
                "--basetemp",
                str(SCRATCH / ".pytest-stage2-tmp"),
            ]
        )
    )

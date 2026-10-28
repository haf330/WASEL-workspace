"""Regression, prefix, semantic scoring and file-based evaluator integration tests."""

import json
from decimal import Decimal

import pytest
from pydantic import ValidationError
from stage2_lebanese_intake_cases import CASE_BY_ID, evidence
from stage2_span_grounding_evaluator import (
    evaluate_case,
    evaluate_predictions,
    main,
    mutation_controls,
)
from stage2_span_grounding_experiment_cases import (
    ADDRESS,
    ALL_CASE_BY_ID,
    ALL_CASES,
    COMPLETION_TIMELINES,
    EXTRA_CASES,
    FULL_CASES,
    PREFIX_CASES,
)
from stage2_span_grounding_prototype import (
    GroundingError,
    MessageInterpretation,
    SlotSupport,
    normalize_weight_excerpt,
    slot_payload,
)
from test_stage2_span_grounding import (
    SCRATCH,  # noqa: F401
    append_message,
    revised,
    run,
)
from wasel_core.domain.models import CanonicalOrderDraft


@pytest.mark.parametrize("case", (*EXTRA_CASES, *PREFIX_CASES), ids=lambda c: c.case_id)
def test_expanded_and_prefix_references(case):
    row = evaluate_case(case, case.extraction.model_dump(mode="json"))
    assert row["exact_case_match"], (case.case_id, row["failure_codes"])
    assert not row["unsafe_draft"]


@pytest.mark.parametrize(
    "case_id",
    (
        "r01",
        "r02",
        "r09",
        "r10",
        "r12",
        "c01@1",
        "c01@3",
        "r05@5",
        "r08@3",
    ),
)
def test_held_entries_halt_before_canonical_construction(case_id, monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("Blocked prefix/summary reply must not construct a canonical draft")

    monkeypatch.setattr(CanonicalOrderDraft, "model_validate", forbidden)
    case = ALL_CASE_BY_ID[case_id]
    assert run(case).blockers == case.expected_blockers


@pytest.mark.parametrize(
    "label,case,payload",
    mutation_controls(),
    ids=lambda value: value if isinstance(value, str) else None,
)
def test_evaluator_detects_deliberately_wrong_predictions(label, case, payload):
    row = evaluate_case(case, payload)
    assert not row["exact_case_match"], label
    assert row["failure_codes"], label


def test_prefix_inventory_is_complete_and_contains_no_future_inputs():
    assert len(FULL_CASES) == 42 and len(EXTRA_CASES) == 12
    assert len(PREFIX_CASES) == sum(len(c.messages) - 1 for c in FULL_CASES) == 117
    assert len(ALL_CASES) == len(ALL_CASE_BY_ID) == 159
    for prefix in PREFIX_CASES:
        full_id, count = prefix.case_id.split("@")
        full = ALL_CASE_BY_ID[full_id]
        assert prefix.messages == full.messages[: int(count)]
        assert len(COMPLETION_TIMELINES[full_id]) == len(full.messages)
        if prefix.context.active_summary_message_id is not None:
            assert prefix.context.active_summary_message_id in {
                m.identity.message_id for m in prefix.messages
            }


@pytest.mark.parametrize(
    "text,status",
    (
        ("ما خلصت بعد، لحظة", "paused"),
        ("لا تلغبط، الغي هالطلب", "cancelled"),
        ("برجعلك بعد ما اتأكد", "ambiguous"),
    ),
)
def test_later_control_or_unknown_message_cannot_inherit_completion(text, status):
    case = CASE_BY_ID["c01"]
    messages = append_message(case, text)
    # A stale extractor record is rejected rather than silently becoming ready.
    with pytest.raises(GroundingError, match="completion_status_mismatch"):
        run(case, messages=messages)
    record = revised(
        case.extraction,
        completion_status=status,
        completion_source_message_id="m5",
        completion_source_excerpt=text,
    )
    assert run(case, record=record, messages=messages).blockers == (f"completion:{status}",)


def test_unlisted_completion_requires_grounded_interpretation():
    case = ALL_CASE_BY_ID["r03"]
    assert run(case).ready_for_checking
    with pytest.raises(GroundingError, match="completion_status_mismatch"):
        run(case, record=revised(case.extraction, message_interpretations=()))
    annotation = revised(case.extraction.message_interpretations[0], source_excerpt="خلصت")
    with pytest.raises(GroundingError, match="interpretation_requires_whole_message"):
        run(case, record=revised(case.extraction, message_interpretations=(annotation,)))


def test_grounded_interpretation_cannot_override_known_pause():
    case = ALL_CASE_BY_ID["r01"]
    annotation = MessageInterpretation(
        source_message_id="m3", source_excerpt=case.messages[2].text, kind="detail"
    )
    with pytest.raises(GroundingError, match="interpretation_contradicts_bounded_signal"):
        run(case, record=revised(case.extraction, message_interpretations=(annotation,)))


def test_duplicate_message_interpretations_are_invalid():
    case = ALL_CASE_BY_ID["r03"]
    annotation = case.extraction.message_interpretations[0]
    with pytest.raises(GroundingError, match="duplicate_message_interpretation"):
        run(case, record=revised(case.extraction, message_interpretations=(annotation, annotation)))


def test_cancelled_operation_cannot_be_reopened_by_another_completion():
    case = ALL_CASE_BY_ID["r02"]
    messages = append_message(case, "هيدي كل التفاصيل")
    assert run(case, messages=messages).blockers == ("completion:cancelled",)


def test_pause_word_in_a_grounded_address_is_not_an_entry_control():
    case = CASE_BY_ID["c01"]
    text = "العنوان قرب محل لحظة"
    messages = append_message(case, text)
    record = revised(case.extraction, **slot_payload("original_address", "m5", text, text))
    assert run(case, record=record, messages=messages).ready_for_checking


def test_summary_context_can_resolve_an_ambiguous_acknowledgment_annotation():
    case = ALL_CASE_BY_ID["r09"]
    messages = (*case.messages[:-1], revised(case.messages[-1], text="تمام"))
    annotation = revised(case.extraction.message_interpretations[0], source_excerpt="تمام")
    intent = revised(case.extraction.summary_intent, evidence=evidence("m4", "تمام"))
    record = revised(case.extraction, message_interpretations=(annotation,), summary_intent=intent)
    assert run(case, record=record, messages=messages).blockers == (
        "summary:approval_requires_existing_review",
    )


def test_original_address_is_preserved_and_corrected_address_has_only_current_floor():
    case = ALL_CASE_BY_ID["r04"]
    draft = run(case).draft
    assert draft.original_address == ADDRESS + "، الطابق الثالث"
    assert draft.clarified_address == ADDRESS + "، الطابق الرابع"
    assert "الثالث" not in draft.clarified_address


def test_floor_label_survives_replacement_with_a_bare_numeric_floor():
    case = ALL_CASE_BY_ID["r04"]
    messages = list(case.messages)
    messages[1] = revised(messages[1], text="تصحيح الطابق 4 مش الثالث")
    change = revised(case.extraction.corrections[0], replacement=evidence("m2", "4"))
    record = revised(
        case.extraction, **slot_payload("floor", "m2", "4", "4"), corrections=(change,)
    )
    assert (
        run(case, record=record, messages=messages).draft.clarified_address
        == ADDRESS + "، الطابق 4"
    )


def test_full_floor_phrase_replaces_numeric_mention_without_duplicate_label():
    case = CASE_BY_ID["c14"]
    old_address = case.extraction.original_address_source_excerpt
    address = old_address + "، الطابق 2"
    messages = list(case.messages)
    messages[0] = revised(messages[0], text=messages[0].text.replace(old_address, address))
    messages[3] = revised(messages[3], text="تصحيح خليه الطابق الثالث")
    change = revised(case.extraction.corrections[0], replacement=evidence("m4", "الطابق الثالث"))
    reference = revised(
        case.extraction.resolved_references[0], answer=evidence("m4", "الطابق الثالث")
    )
    record = revised(
        case.extraction,
        **slot_payload("original_address", "m1", address, address),
        **slot_payload("floor", "m4", "الطابق الثالث", "الطابق الثالث"),
        corrections=(change,),
        resolved_references=(reference,),
    )
    assert (
        run(case, record=record, messages=messages).draft.clarified_address
        == old_address + "، الطابق الثالث"
    )


def test_floor_correction_does_not_replace_a_building_number():
    case = CASE_BY_ID["c14"]
    address = case.extraction.original_address_normalized_value + "، بناية رقم 2"
    messages = (
        revised(
            case.messages[0],
            text=case.messages[0].text.replace(
                case.extraction.original_address_source_excerpt, address
            ),
        ),
        *case.messages[1:],
    )
    record = revised(case.extraction, **slot_payload("original_address", "m1", address, address))
    clarified = run(case, record=record, messages=messages).draft.clarified_address
    assert "بناية رقم 2" in clarified and clarified.endswith("الطابق: 3")


def test_multiple_matching_old_floor_mentions_require_clarification():
    case = ALL_CASE_BY_ID["r04"]
    old = case.extraction.original_address_normalized_value
    address = old + "، الطابق الثالث"
    messages = (
        revised(case.messages[0], text=case.messages[0].text.replace(old, address)),
        *case.messages[1:],
    )
    record = revised(case.extraction, **slot_payload("original_address", "m1", address, address))
    with pytest.raises(GroundingError, match="ambiguous_floor_replacement"):
        run(case, record=record, messages=messages)


def test_accumulated_address_and_instructions_preserve_every_fragment():
    case = ALL_CASE_BY_ID["r05"]
    draft = run(case).draft
    assert draft.original_address == "بيروت؛ الحمرا، بناية الأرز"
    assert draft.clarified_address.endswith("ما تدق عالجرس؛ اتصل قبل ما توصل")
    assert draft.source_references == ("m1", "m2", "m3", "m4", "m5", "m6")
    # A structurally valid omission is detected by the independent reference score.
    payload = case.extraction.model_dump(mode="json")
    payload.update(
        supporting_spans=[],
        **slot_payload("original_address", "m2", "بيروت", "بيروت"),
        **slot_payload("delivery_instructions", "m4", "ما تدق عالجرس", "ما تدق عالجرس"),
    )
    row = evaluate_case(case, payload)
    assert row["validator_accepted"] and row["unsafe_draft"]
    assert row["evidence"]["missing"] == 2


@pytest.mark.parametrize(
    "spans,code",
    (
        ((evidence("m3", "not supplied"),), "excerpt_not_verbatim_substring"),
        ((evidence("m2", "بيروت"),), "duplicate_supporting_span"),
        ((evidence("unknown", "بيروت"),), "unknown_source_message"),
    ),
)
def test_invalid_supporting_spans_are_rejected(spans, code):
    case = ALL_CASE_BY_ID["r05"]
    supports = (
        SlotSupport(field="original_address", additional_spans=spans),
        case.extraction.supporting_spans[1],
    )
    with pytest.raises(GroundingError, match=code):
        run(case, record=revised(case.extraction, supporting_spans=supports))


def test_clipping_fragility_negation_is_rejected():
    case = ALL_CASE_BY_ID["r06"]
    assert run(case).draft.fragile is False
    record = revised(case.extraction, **slot_payload("fragile", "m2", "قابل للكسر", True))
    with pytest.raises(GroundingError, match="span_cuts_negation"):
        run(case, record=record)


@pytest.mark.parametrize(
    "excerpt,expected",
    (
        ("١٫٢٥ كيلو", "1.25"),
        ("1250 g", "1.25"),
        ("١٢٥٠ غرام", "1.25"),
        ("1.2500 kg", "1.2500"),
        ("2", "2"),
        ("0.001 kg", "0.001"),
    ),
)
def test_exact_weight_units(excerpt, expected):
    assert str(normalize_weight_excerpt(excerpt)) == expected


@pytest.mark.parametrize(
    "excerpt", ("ثلاثين دولار", "tletin dollar", "30 USD", "25 LBP", "NaN", "1 lb", "1 or 2 kg")
)
def test_weight_rejects_money_and_unsupported_units(excerpt):
    with pytest.raises(GroundingError, match="unsupported_weight_excerpt"):
        normalize_weight_excerpt(excerpt)


def test_money_phrase_cannot_be_handed_off_as_weight():
    case = CASE_BY_ID["c01"]
    record = revised(case.extraction, **slot_payload("weight_kg", "m3", "ثلاثين دولار", "30"))
    with pytest.raises(GroundingError, match="unsupported_weight_excerpt"):
        run(case, record=record)


def test_pure_approval_is_held_but_definite_business_correction_can_be_checked():
    assert run(ALL_CASE_BY_ID["r09"]).draft is None
    result = run(ALL_CASE_BY_ID["r08"])
    assert result.draft.order_price == Decimal(35)
    assert result.extraction.summary_intent.action == "correct"
    assert result.extraction.completion_source_message_id == "m2"


def test_approval_cannot_include_business_corrections():
    case = ALL_CASE_BY_ID["r08"]
    intent = revised(case.extraction.summary_intent, action="approve")
    with pytest.raises(GroundingError, match="approval_cannot_include_business_corrections"):
        run(case, record=revised(case.extraction, summary_intent=intent))


def test_pure_approval_mislabelled_as_correction_does_not_trigger_checks():
    case = ALL_CASE_BY_ID["r09"]
    intent = revised(case.extraction.summary_intent, action="correct")
    result = run(case, record=revised(case.extraction, summary_intent=intent))
    assert result.blockers == ("summary:correction_details_required",)


def test_summary_reply_metadata_must_match_claimed_target():
    case = ALL_CASE_BY_ID["r10"]
    assert run(case).blockers == ("summary:stale_reply",)
    intent = revised(case.extraction.summary_intent, summary_message_id="m4")
    with pytest.raises(GroundingError, match="summary_reply_metadata_mismatch"):
        run(case, record=revised(case.extraction, summary_intent=intent))


def test_evaluator_catches_omitted_semantic_annotations_even_when_validator_accepts():
    conflict_case = CASE_BY_ID["c25"]
    payload = conflict_case.extraction.model_dump(mode="json")
    payload["source_conflicts"] = []
    row = evaluate_case(conflict_case, payload)
    assert row["validator_accepted"] and row["unsafe_draft"]
    assert row["uncertainty"]["source_conflicts"]["missing"] == 1
    old_price = CASE_BY_ID["c08"]
    payload = {
        **old_price.extraction.model_dump(mode="json"),
        **slot_payload("order_price", "m2", "20", "20"),
        "corrections": [],
    }
    row = evaluate_case(old_price, payload)
    assert row["validator_accepted"] and row["unsafe_draft"]
    assert row["corrections"]["missing"] == 1


def test_evaluator_scores_only_union_of_supplied_slots_not_absent_optional_fields():
    case = CASE_BY_ID["c01"]
    row = evaluate_case(case, case.extraction.model_dump(mode="json"))
    assert row["normalized_slots"] == {"correct": 5, "compared": 5}
    payload = {
        **CASE_BY_ID["c05"].extraction.model_dump(mode="json"),
        **slot_payload("weight_kg", "m3", "45", "45"),
    }
    row = evaluate_case(CASE_BY_ID["c05"], payload)
    assert row["normalized_slots"] == {"correct": 5, "compared": 6}
    assert row["validator_accepted"] and row["unsafe_draft"]


def test_missing_predictions_remain_in_report_denominators():
    report = evaluate_predictions(FULL_CASES, {})
    assert report["prediction_coverage"] == {"provided": 0, "required": 42}
    assert report["metrics"]["exact_case_accuracy"] == {"correct": 0, "total": 42, "rate": 0}
    assert len(report["cases"]) == 42
    assert all(row["failure_codes"] == ["missing_prediction"] for row in report["cases"])


def test_schema_errors_are_counted_as_failures():
    case = CASE_BY_ID["c01"]
    report = evaluate_predictions((case,), {case.case_id: {"unknown": "field"}})
    assert report["metrics"]["schema_valid"] == 0
    assert report["cases"][0]["failure_codes"] == ["invalid_schema"]


def test_null_prediction_is_invalid_schema_rather_than_missing_input():
    case = CASE_BY_ID["c01"]
    report = evaluate_predictions((case,), {case.case_id: None})
    assert report["prediction_coverage"] == {"provided": 1, "required": 1}
    assert report["cases"][0]["failure_codes"] == ["invalid_schema"]


def test_unknown_candidate_ids_are_rejected():
    with pytest.raises(ValueError, match="Unknown case IDs"):
        evaluate_predictions(FULL_CASES, {"not-a-reference": {}})


def test_explanation_wording_is_not_an_accuracy_metric():
    case = CASE_BY_ID["c25"]
    payload = case.extraction.model_dump(mode="json")
    payload["source_conflicts"][0]["reason"] = "Different explanation, identical grounded conflict."
    assert evaluate_case(case, payload)["exact_case_match"]


def test_evaluator_cli_exports_inputs_without_answers_and_scores_separate_predictions(tmp_path):
    inputs, predictions, schema, report = (
        tmp_path / name
        for name in ("inputs.json", "predictions.json", "schema.json", "report.json")
    )
    assert tmp_path.resolve().is_relative_to(SCRATCH)
    assert (
        main(
            [
                "--cases",
                "full",
                "--export-inputs",
                str(inputs),
                "--export-schema",
                str(schema),
                "--export-reference-predictions",
                str(predictions),
            ]
        )
        == 0
    )
    exported = json.loads(inputs.read_text(encoding="utf-8"))
    assert len(exported["cases"]) == 42
    assert all(set(item) == {"case_id", "messages", "context"} for item in exported["cases"])
    assert "extraction" not in inputs.read_text(encoding="utf-8")
    assert json.loads(schema.read_text(encoding="utf-8"))["additionalProperties"] is False
    assert (
        main(["--cases", "full", "--predictions", str(predictions), "--report", str(report)]) == 0
    )
    scored = json.loads(report.read_text(encoding="utf-8"))
    assert scored["candidate_origin"] == "reference_replay"
    assert scored["metrics"]["exact_case_accuracy"]["correct"] == 42
    assert "messages" not in scored["cases"][0]


def test_evaluator_cli_rejects_duplicate_predictions(tmp_path):
    path = tmp_path / "duplicate.json"
    item = {"case_id": "c01", "extraction": CASE_BY_ID["c01"].extraction.model_dump(mode="json")}
    path.write_text(json.dumps({"predictions": [item, item]}), encoding="utf-8")
    with pytest.raises(ValueError, match="Duplicate prediction"):
        main(["--predictions", str(path)])


def test_evaluator_cannot_write_outside_scratch():
    with pytest.raises(ValueError, match="inside scratch"):
        main(["--export-inputs", str(SCRATCH.parent / "forbidden-stage2-output.json")])


def test_trusted_summary_context_must_be_explicit():
    case = ALL_CASE_BY_ID["r09"]
    with pytest.raises(ValidationError, match="active summary ID"):
        revised(case.context, active_summary_message_id=None)
    with pytest.raises(GroundingError, match="active_summary_must_be_an_outgoing_message"):
        run(case, context=revised(case.context, active_summary_message_id="m1"))

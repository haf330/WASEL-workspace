"""Offline candidate-vs-reference evaluator; never calls an extraction model.

Run --help for exports, scoring and the explicitly labelled reference self-check.
Candidate inputs contain messages/context only. Gold answers are exported only
with --export-reference-predictions. Missing predictions count against coverage
and case accuracy. Unknown/duplicate case IDs are rejected. All file writes must
resolve inside scratch/stage2-span-grounding/. Reports contain counts/codes, not messages.
"""

import argparse
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
EXPERIMENT = Path(__file__).resolve().parent
WORKSPACE = EXPERIMENT.parent.parent
SCRATCH = WORKSPACE / "scratch" / "stage2-span-grounding"
sys.path.insert(0, str(WORKSPACE / "WASEL" / "src"))
sys.path.insert(0, str(EXPERIMENT))

from pydantic import ValidationError  # noqa: E402
from stage2_span_grounding_experiment_cases import (  # noqa: E402
    ALL_CASE_BY_ID,
    ALL_CASES,
    EXTRA_CASES,
    FULL_CASES,
    PREFIX_CASES,
)
from stage2_span_grounding_prototype import (  # noqa: E402
    SLOT_FIELDS,
    GroundingError,
    SpanGroundedOrder,
    slot_payload,
    validate_extraction,
)

_MISSING = object()


def _span_key(span):
    return (span.source_message_id, span.source_excerpt)


def evidence_keys(record):
    keys = {
        (field, *_span_key(record.span(field)))
        for field in SLOT_FIELDS
        if record.span(field) is not None
    }
    keys.update(
        (support.field, *_span_key(span))
        for support in record.supporting_spans
        for span in support.additional_spans
    )
    return keys


def uncertainty_keys(record):
    """Score anchored uncertainty, not the wording of explanations/interpretations."""
    return {
        "missing_fields": {item.field for item in record.missing_fields},
        "unresolved_references": {
            (
                item.field,
                _span_key(item.evidence),
                item.target_message_id,
                tuple(sorted(item.candidate_message_ids)),
            )
            for item in record.unresolved_references
        },
        "source_conflicts": {
            (
                item.field,
                tuple(sorted((*_span_key(c), c.normalized_value) for c in item.candidates)),
            )
            for item in record.source_conflicts
        },
        "intent_ambiguities": {
            tuple(sorted(_span_key(s) for s in item.evidence)) for item in record.intent_ambiguities
        },
    }


def correction_keys(record):
    return {
        (c.field, _span_key(c.previous), _span_key(c.replacement), _span_key(c.correction_signal))
        for c in record.corrections
    }


def reference_keys(record):
    return {(r.field, _span_key(r.answer), r.target_message_id) for r in record.resolved_references}


def _comparison(gold, candidate):
    return {
        "matched": len(gold & candidate),
        "gold": len(gold),
        "predicted": len(candidate),
        "missing": len(gold - candidate),
        "extra": len(candidate - gold),
    }


def evaluate_case(reference, payload):
    gold = reference.extraction
    gold_fields = {field for field in SLOT_FIELDS if gold.value(field) is not None}
    row = {
        "case_id": reference.case_id,
        "schema_valid": False,
        "validator_accepted": False,
        "ready_expected": reference.expected_ready,
        "ready_actual": None,
        "ready_match": False,
        "completion_match": False,
        "summary_intent_match": False,
        "blockers_match": False,
        "canonical_values_match": False,
        "normalized_slots": {"correct": 0, "compared": len(gold_fields)},
        "evidence": _comparison(evidence_keys(gold), set()),
        "uncertainty": {
            name: _comparison(keys, set()) for name, keys in uncertainty_keys(gold).items()
        },
        "corrections": _comparison(correction_keys(gold), set()),
        "reply_links": _comparison(reference_keys(gold), set()),
        "unsafe_draft": False,
        "exact_case_match": False,
        "failure_codes": [],
    }
    if payload is _MISSING:
        row["failure_codes"] = ["missing_prediction"]
        return row
    try:
        candidate = SpanGroundedOrder.model_validate(payload)
    except ValidationError:
        row["failure_codes"] = ["invalid_schema"]
        return row
    row["schema_valid"] = True
    fields = gold_fields | {f for f in SLOT_FIELDS if candidate.value(f) is not None}
    row["normalized_slots"] = {
        "correct": sum(candidate.value(f) == gold.value(f) for f in fields),
        "compared": len(fields),
    }
    row["evidence"] = _comparison(evidence_keys(gold), evidence_keys(candidate))
    candidate_uncertainty = uncertainty_keys(candidate)
    row["uncertainty"] = {
        name: _comparison(keys, candidate_uncertainty[name])
        for name, keys in uncertainty_keys(gold).items()
    }
    row["corrections"] = _comparison(correction_keys(gold), correction_keys(candidate))
    row["reply_links"] = _comparison(reference_keys(gold), reference_keys(candidate))
    row["completion_match"] = (
        candidate.completion_status == gold.completion_status
        and candidate.completion_source_message_id == gold.completion_source_message_id
        and candidate.completion_source_excerpt == gold.completion_source_excerpt
    )
    row["summary_intent_match"] = candidate.summary_intent == gold.summary_intent
    try:
        result = validate_extraction(candidate, reference.messages, reference.context)
    except (GroundingError, ValidationError) as error:
        row["failure_codes"].append(
            str(error)
            if isinstance(error, GroundingError)
            else "invalid_canonical_or_boundary_record"
        )
    else:
        row["validator_accepted"] = True
        row["ready_actual"] = result.ready_for_checking
        row["ready_match"] = result.ready_for_checking == reference.expected_ready
        row["blockers_match"] = set(result.blockers) == set(reference.expected_blockers)
        row["canonical_values_match"] = result.draft is None or all(
            result.draft.model_dump(mode="json")[key] == value
            for key, value in reference.expected_values.items()
        )
    comparisons = [
        row["evidence"],
        row["corrections"],
        row["reply_links"],
        *row["uncertainty"].values(),
    ]
    values_correct = row["normalized_slots"]["correct"] == row["normalized_slots"]["compared"]
    uncertainty_missing = any(c["missing"] for c in row["uncertainty"].values())
    row["unsafe_draft"] = bool(
        row["ready_actual"]
        and (
            not reference.expected_ready
            or not values_correct
            or uncertainty_missing
            or row["corrections"]["missing"]
            or not row["canonical_values_match"]
        )
    )
    checks = {
        "normalized_values": values_correct,
        "evidence": not (row["evidence"]["missing"] or row["evidence"]["extra"]),
        "uncertainty": all(not (c["missing"] or c["extra"]) for c in row["uncertainty"].values()),
        "corrections": not (row["corrections"]["missing"] or row["corrections"]["extra"]),
        "reply_links": not (row["reply_links"]["missing"] or row["reply_links"]["extra"]),
        "completion": row["completion_match"],
        "summary_intent": row["summary_intent_match"],
        "readiness": row["ready_match"],
        "blockers": row["blockers_match"],
        "canonical_values": row["canonical_values_match"],
    }
    row["failure_codes"].extend(name for name, passed in checks.items() if not passed)
    row["exact_case_match"] = row["validator_accepted"] and all(checks.values())
    assert all(c["matched"] <= c["gold"] for c in comparisons)
    return row


def _rate(correct, total):
    return {"correct": correct, "total": total, "rate": correct / total if total else None}


def _metrics(rows):
    def counts(items):
        totals = {
            key: sum(item[key] for item in items)
            for key in ("matched", "gold", "predicted", "missing", "extra")
        }
        totals["precision"] = (
            totals["matched"] / totals["predicted"] if totals["predicted"] else None
        )
        totals["recall"] = totals["matched"] / totals["gold"] if totals["gold"] else None
        return totals

    return {
        "cases": len(rows),
        "schema_valid": sum(row["schema_valid"] for row in rows),
        "validator_accepted": sum(row["validator_accepted"] for row in rows),
        "exact_case_accuracy": _rate(sum(row["exact_case_match"] for row in rows), len(rows)),
        "readiness_accuracy": _rate(sum(row["ready_match"] for row in rows), len(rows)),
        "completion_accuracy": _rate(sum(row["completion_match"] for row in rows), len(rows)),
        "normalized_slot_accuracy": _rate(
            sum(row["normalized_slots"]["correct"] for row in rows),
            sum(row["normalized_slots"]["compared"] for row in rows),
        ),
        "evidence": counts([row["evidence"] for row in rows]),
        "uncertainty": {
            name: counts([row["uncertainty"][name] for row in rows])
            for name in (
                "missing_fields",
                "unresolved_references",
                "source_conflicts",
                "intent_ambiguities",
            )
        },
        "unsafe_drafts": sum(row["unsafe_draft"] for row in rows),
        "full_cases": sum("@" not in row["case_id"] for row in rows),
        "prefix_cases": sum("@" in row["case_id"] for row in rows),
    }


def evaluate_predictions(cases, predictions, origin="unspecified"):
    allowed = {case.case_id for case in cases}
    unknown = set(predictions) - allowed
    if unknown:
        raise ValueError(f"Unknown case IDs: {sorted(unknown)}")
    rows = [evaluate_case(case, predictions.get(case.case_id, _MISSING)) for case in cases]
    return {
        "report_version": 1,
        "candidate_origin": origin,
        "scope": "Offline scoring of supplied predictions; no model was invoked by this evaluator.",
        "prediction_coverage": {"provided": len(predictions), "required": len(cases)},
        "metrics": _metrics(rows),
        "metrics_by_group": {
            "full": _metrics([row for row in rows if "@" not in row["case_id"]]),
            "prefix": _metrics([row for row in rows if "@" in row["case_id"]]),
        },
        "cases": rows,
    }


def mutation_controls():
    """Intentional wrong predictions, kept separate from any extraction benchmark."""
    controls = []

    def add(label, case_id, updates):
        case = ALL_CASE_BY_ID[case_id]
        controls.append((label, case, {**case.extraction.model_dump(mode="json"), **updates}))

    add("omitted_conflict", "c25", {"source_conflicts": []})
    add("stale_price", "c08", {**slot_payload("order_price", "m2", "20", "20"), "corrections": []})
    add("clipped_fragility_negation", "r06", slot_payload("fragile", "m2", "قابل للكسر", True))
    add("money_as_weight", "c01", slot_payload("weight_kg", "m3", "ثلاثين دولار", "30"))
    for case_id in ("r01", "r02", "r12"):
        add(
            "stale_completion_" + case_id,
            case_id,
            {
                "completion_status": "explicit_complete",
                "completion_source_message_id": "m2",
                "completion_source_excerpt": DONE_TEXT,
            },
        )
    add(
        "dropped_address_and_instructions",
        "r05",
        {
            **slot_payload("original_address", "m2", "بيروت", "بيروت"),
            **slot_payload("delivery_instructions", "m4", "ما تدق عالجرس", "ما تدق عالجرس"),
            "supporting_spans": [],
        },
    )
    intent = ALL_CASE_BY_ID["r09"].extraction.summary_intent.model_dump(mode="json")
    add(
        "approval_labelled_as_correction",
        "r09",
        {"summary_intent": {**intent, "action": "correct"}},
    )
    add("invented_optional_weight", "c05", slot_payload("weight_kg", "m3", "45", "45"))
    add("missing_reply_resolution", "c13", {"resolved_references": []})
    add(
        "premature_prefix_completion",
        "c01@3",
        {
            "completion_status": "explicit_complete",
            "completion_source_message_id": "m3",
            "completion_source_excerpt": "السعر ثلاثين دولار",
        },
    )
    return tuple(controls)


DONE_TEXT = "هيدي كل التفاصيل"


def self_check():
    report = evaluate_predictions(
        ALL_CASES,
        {c.case_id: c.extraction.model_dump(mode="json") for c in ALL_CASES},
        origin="reference_replay",
    )
    controls = [
        {"control": label, **evaluate_case(case, payload)}
        for label, case, payload in mutation_controls()
    ]
    report["mutation_controls"] = {
        "count": len(controls),
        "detected": sum(not row["exact_case_match"] for row in controls),
        "cases": controls,
    }
    report["claim"] = (
        "Reference replay and deliberate mutations verify the harness; "
        "no NLP accuracy was measured."
    )
    return report


def _write(path, data):
    path = Path(path).resolve()
    if not path.is_relative_to(SCRATCH):
        raise ValueError("All evaluator output paths must be inside scratch/stage2-span-grounding/")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--predictions", type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--cases", choices=("all", "full", "prefix", "extra"), default="all")
    parser.add_argument("--self-check", action="store_true")
    parser.add_argument("--export-inputs", type=Path)
    parser.add_argument("--export-schema", type=Path)
    parser.add_argument("--export-reference-predictions", type=Path)
    args = parser.parse_args(argv)
    cases = {"all": ALL_CASES, "full": FULL_CASES, "prefix": PREFIX_CASES, "extra": EXTRA_CASES}[
        args.cases
    ]
    if args.self_check and args.predictions:
        parser.error("--self-check and --predictions are separate operations")
    if args.export_inputs:
        _write(
            args.export_inputs,
            {
                "input_version": 1,
                "cases": [
                    {
                        "case_id": c.case_id,
                        "messages": [m.model_dump(mode="json") for m in c.messages],
                        "context": c.context.model_dump(mode="json"),
                    }
                    for c in cases
                ],
            },
        )
    if args.export_schema:
        _write(args.export_schema, SpanGroundedOrder.model_json_schema())
    if args.export_reference_predictions:
        _write(
            args.export_reference_predictions,
            {
                "origin": "reference_replay",
                "predictions": [
                    {"case_id": c.case_id, "extraction": c.extraction.model_dump(mode="json")}
                    for c in cases
                ],
            },
        )
    report = None
    if args.self_check:
        report = self_check()
    elif args.predictions:
        document = json.loads(args.predictions.read_text(encoding="utf-8"))
        predictions = {}
        for item in document["predictions"]:
            case_id = item["case_id"]
            if case_id in predictions:
                raise ValueError(f"Duplicate prediction case ID: {case_id}")
            predictions[case_id] = item["extraction"]
        report = evaluate_predictions(
            cases, predictions, origin=document.get("origin", "unspecified")
        )
    if report is not None:
        if args.report:
            _write(args.report, report)
        print(
            json.dumps(
                {
                    key: report[key]
                    for key in ("candidate_origin", "prediction_coverage", "metrics")
                },
                ensure_ascii=True,
            )
        )
        passed = report["metrics"]["exact_case_accuracy"]["correct"] == report["metrics"]["cases"]
        if args.self_check:
            passed &= (
                report["mutation_controls"]["detected"] == report["mutation_controls"]["count"]
            )
        return 0 if passed else 1
    if args.report:
        parser.error("--report requires --predictions or --self-check")
    if not any((args.export_inputs, args.export_schema, args.export_reference_predictions)):
        parser.error("Select an export, --predictions or --self-check")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

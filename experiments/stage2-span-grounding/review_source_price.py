"""Focused source-price contract cases against an explicit application export.

Preserved c06/c07 messages and manually supplied JSON proposals; no extractor.
Exit 1 means a core case failed. Proposed token-boundary hardening is reported
separately and does not determine that exit. Exit 0 establishes only this pack.
"""

import argparse
import json
import socket
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--application-src", type=Path, required=True)
    args = parser.parse_args()
    source = args.application_src.resolve()
    if not (source / "wasel_core/intake/state.py").is_file():
        parser.error("Exported application intake source is required")
    sys.dont_write_bytecode = True
    sys.path[:0] = [str(source), str(Path(__file__).resolve().parent)]

    def forbidden(*args, **kwargs):
        raise AssertionError("Source-price review forbids network and DNS")

    socket.socket.connect = forbidden
    socket.socket.connect_ex = forbidden
    socket.create_connection = forbidden
    socket.getaddrinfo = forbidden

    from pydantic import ValidationError
    from wasel_core.domain.accounts import AccountContext, AccountOrderDefaults
    from wasel_core.intake import state as candidate

    assert Path(candidate.__file__).resolve().is_relative_to(source)

    from stage2_span_grounding_experiment_cases import ALL_CASE_BY_ID

    cases = (
        ("exact_literal", "c06", "control", "exact", {}),
        ("explicit_zero", "c07", "control", "exact", {}),
        ("mismatched_999", "c06", "accepted_outcome", "hold", {"value": "999"}),
        ("unsupported_zero", "c06", "accepted_outcome", "hold", {"value": "0"}),
        ("decimal_scale", "c06", "accepted_outcome", "hold_or_exact", {"value": "18.45"}),
        (
            "clipped_numeric_token",
            "c06",
            "proposed_hardening",
            "hold",
            {"value": "18", "excerpt": "18"},
        ),
        ("unknown_source", "c06", "existing_guard", "atomic_refusal", {"message_id": "absent"}),
        ("nonverbatim_quote", "c06", "existing_guard", "atomic_refusal", {"excerpt": "999"}),
        ("missing_evidence", "c06", "existing_guard", "atomic_refusal", {"evidence": []}),
        ("integral_float", "c06", "existing_guard", "atomic_refusal", {"value": 1.0}),
        ("fractional_float", "c06", "existing_guard", "atomic_refusal", {"value": 18.45}),
    )
    results = []
    for name, case_id, category, expectation, mutation in cases:
        case = ALL_CASE_BY_ID[case_id]
        context = case.context
        intake = candidate.Intake(
            AccountContext(
                actor_id=context.created_by,
                merchant_id=context.merchant_id,
                merchant_name="Existing sanitized reference merchant",
                entry_mode="merchant",
                defaults=AccountOrderDefaults(
                    phone_region=context.phone_region,
                    phone_region_source="company" if context.phone_region else None,
                    currency=context.default_currency,
                    currency_source="company" if context.default_currency else None,
                ),
                checked_at=case.messages[0].recorded_at,
            )
        )
        intake.transcript = [
            {
                "id": message.identity.message_id,
                "role": "merchant" if message.direction == "incoming" else "assistant",
                "text": message.text,
            }
            for message in case.messages
        ]
        payload = case.extraction.model_dump(mode="json")
        changes = []
        for field in candidate.FIELDS:
            if f"{field}_source_message_id" not in type(case.extraction).model_fields:
                continue
            span = case.extraction.span(field)
            if span is None:
                continue
            change = dict(
                field=field,
                value=payload[f"{field}_normalized_value"],
                kind="addition",
                evidence=[dict(message_id=span.source_message_id, excerpt=span.source_excerpt)],
            )
            if field == "order_price":
                for key in ("value", "evidence"):
                    if key in mutation:
                        change[key] = mutation[key]
                for key in ("message_id", "excerpt"):
                    if key in mutation:
                        change["evidence"][0][key] = mutation[key]
            changes.append(change)
        address = case.extraction.span("original_address")
        body = dict(
            changes=changes,
            issues=[],
            unresolved_fields=[],
            resolutions=[],
            intent="finished",
            intent_evidence=[
                dict(
                    message_id=case.extraction.completion_source_message_id,
                    excerpt=case.extraction.completion_source_excerpt,
                )
            ],
            address_quality="adequate",
            address_evidence=[
                dict(message_id=address.source_message_id, excerpt=address.source_excerpt)
            ],
        )
        before = intake.order_state()
        refused, phase = False, "decode"
        try:
            proposal = candidate.Proposal.model_validate_json(json.dumps(body, ensure_ascii=False))
            phase = "apply"
            intake.apply(proposal)
        except (ValidationError, ValueError):
            refused = True
        state = intake.snapshot()
        ready = state["status"] == "ready_for_checking"
        canonical = state["canonical_order"]
        actual = canonical["order_price"] if canonical else None
        expected = payload["order_price_normalized_value"]
        actual_currency = canonical["currency"] if canonical else None
        expected_currency = payload["currency_normalized_value"] or context.default_currency
        held = not ready and canonical is None and state["check_request"] is None
        exact = (
            ready
            and state["check_request"] is not None
            and actual == expected
            and actual_currency == expected_currency
        )
        atomic = intake.order_state() == before and intake.revision == 0
        passed = {
            "exact": exact,
            "hold": held,
            "hold_or_exact": held or exact,
            "atomic_refusal": refused and atomic and held,
        }[expectation]
        if category == "control" and not passed:
            raise AssertionError(f"Reference control failed: {name}; this pack cannot assess gaps")
        results.append(
            dict(
                name=name,
                reference=case_id,
                category=category,
                expectation=expectation,
                passed=passed,
                status=state["status"],
                canonical_price=actual,
                reference_price=expected,
                canonical_currency=actual_currency,
                reference_currency=expected_currency,
                refused_at=phase if refused else None,
                atomic_refusal=refused and atomic,
            )
        )
    core = [r for r in results if r["category"] != "proposed_hardening"]
    proposed = [r for r in results if r["category"] == "proposed_hardening"]
    failed = sum(not r["passed"] for r in core)
    print(
        json.dumps(
            dict(
                origin="manual_json_proposal_mutations_of_preserved_references",
                extractor_ran=False,
                application_source=str(source),
                results=results,
                core=dict(total=len(core), passed=len(core) - failed, failed=failed),
                proposed_hardening=dict(
                    total=len(proposed), gaps=sum(not r["passed"] for r in proposed)
                ),
                claim=(
                    "Bounded contract observations; neither language accuracy "
                    "nor full intake acceptance."
                ),
            ),
            ensure_ascii=True,
            indent=2,
        )
    )
    return int(failed > 0)


if __name__ == "__main__":
    raise SystemExit(main())

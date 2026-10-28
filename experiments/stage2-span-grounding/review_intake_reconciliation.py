"""Offline independent contract checks against an explicitly exported intake source.

Uses preserved messages in their original order and supplied/manual proposals.
No extractor, generated merchant text, event loop, network, or production edits.
Passing assertions include observations of documented limitations; they are not
an intake acceptance score. Run review_intake_alignment.py separately for the
two unsafe-ready findings (whose expected exit remains 1 while unresolved).
"""

import argparse
import inspect
import json
import socket
import sys
from pathlib import Path
from uuid import uuid4


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--application-src", type=Path, required=True)
    args = parser.parse_args()
    source = args.application_src.resolve()
    if not (source / "wasel_core" / "intake" / "state.py").is_file():
        parser.error("Exported application intake source is required")
    sys.dont_write_bytecode = True
    sys.path[:0] = [str(source), str(Path(__file__).resolve().parent)]

    def forbidden(*args, **kwargs):
        raise AssertionError("Independent contract review forbids network and DNS")

    socket.socket.connect = forbidden
    socket.socket.connect_ex = forbidden
    socket.create_connection = forbidden
    socket.getaddrinfo = forbidden

    from wasel_core.adapters.recording_messaging import RecordingMessagingAdapter
    from wasel_core.checking import OrderChecker, OrderReviewer
    from wasel_core.domain.accounts import AccountContext, AccountOrderDefaults
    from wasel_core.domain.geo import GeoResolution
    from wasel_core.domain.messaging import MessageRecipient
    from wasel_core.domain.records import utc_now
    from wasel_core.domain.validation import CompanyOrderValidationResult
    from wasel_core.intake import state as candidate
    from wasel_core.intake.review import SingleOrderConversation
    from wasel_core.memory.transient_reviews import TransientOrderReviews

    assert Path(candidate.__file__).resolve().is_relative_to(source)
    assert Path(inspect.getfile(SingleOrderConversation)).resolve().is_relative_to(source)

    from stage2_span_grounding_experiment_cases import ALL_CASE_BY_ID

    checks, limitations = [], []

    def checked(name, condition):
        assert condition, name
        checks.append(name)

    def account(case):
        context = case.context
        return AccountContext(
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

    def message_record(message):
        return {
            "id": message.identity.message_id,
            "role": "merchant" if message.direction == "incoming" else "assistant",
            "text": message.text,
        }

    def evidence(message):
        return {"message_id": message.identity.message_id, "excerpt": message.text}

    def changes(case):
        result = []
        payload = case.extraction.model_dump(mode="json")
        for field in candidate.FIELDS:
            if f"{field}_source_message_id" not in type(case.extraction).model_fields:
                continue
            span = case.extraction.span(field)
            if span:
                result.append(
                    {
                        "field": field,
                        "value": payload[f"{field}_normalized_value"],
                        "kind": "addition",
                        "evidence": [
                            {"message_id": span.source_message_id, "excerpt": span.source_excerpt}
                        ],
                    }
                )
        return result

    def proposal(case, **updates):
        latest = next(m for m in reversed(case.messages) if m.direction == "incoming")
        body = {
            "changes": [],
            "issues": [],
            "unresolved_fields": [],
            "resolutions": [],
            "intent": "no_change",
            "intent_evidence": [evidence(latest)],
            "address_quality": "unknown",
            "address_evidence": [],
        }
        return candidate.Proposal.model_validate(body | updates)

    def loaded(case_id, *, intent="finished", omit=()):
        case = ALL_CASE_BY_ID[case_id]
        intake = candidate.Intake(account(case))
        intake.transcript = [message_record(m) for m in case.messages]
        address = case.extraction.span("original_address")
        intake.apply(
            proposal(
                case,
                changes=[c for c in changes(case) if c["field"] not in omit],
                intent=intent,
                address_quality="adequate",
                address_evidence=[
                    {"message_id": address.source_message_id, "excerpt": address.source_excerpt}
                ],
            )
        )
        return case, intake

    case, intake = loaded("c06")
    checked("reference_decimal_text_preserved", str(intake.draft.order_price) == "18.4500")
    for label, bad in (
        ("unknown_source_refused", {"message_id": "absent", "excerpt": "18.4500"}),
        ("nonverbatim_source_refused", {"message_id": "m1", "excerpt": "absent excerpt"}),
    ):
        before = intake.order_state()
        try:
            intake.apply(
                proposal(
                    case,
                    changes=[
                        dict(field="order_price", value="999", kind="correction", evidence=[bad])
                    ],
                )
            )
        except ValueError:
            checked(label, intake.order_state() == before)
        else:
            raise AssertionError(label)

    outgoing_case, outgoing_intake = loaded("r09@3", intent="no_change")
    outgoing = outgoing_case.messages[-1]
    try:
        outgoing_intake.check_evidence([candidate.Evidence.model_validate(evidence(outgoing))])
    except ValueError:
        checked("outgoing_business_evidence_refused", True)
    else:
        raise AssertionError("Outgoing summary accepted as business evidence")

    case, intake = loaded("c09@2", intent="no_change", omit=("currency",))
    old_phone = intake.details["customer_phone"]
    full = ALL_CASE_BY_ID["c09"]
    intake.transcript.append(message_record(full.messages[2]))
    selected = [c for c in changes(full) if c["field"] in ("customer_phone", "currency")]
    for change in selected:
        if change["field"] == "customer_phone":
            change.update(value="123", kind="correction")  # Deliberately invalid model scalar.
    result = intake.apply(proposal(ALL_CASE_BY_ID["c09@3"], changes=selected))
    checked(
        "invalid_correction_keeps_history_and_valid_sibling",
        intake.details["customer_phone"] == old_phone
        and "customer_phone" in intake.invalid
        and "currency" in result["accepted"],
    )
    intake.transcript.append(message_record(full.messages[3]))
    intake.apply(proposal(full, intent="finished"))
    checked(
        "invalid_hold_survives_omission_and_completion",
        intake.draft is None and bool(intake.invalid),
    )
    waiver = dict(
        field="customer_phone",
        explanation="Supplied resolution",
        evidence=[evidence(full.messages[3])],
    )
    intake.apply(proposal(full, resolutions=[waiver]))
    checked(
        "semantic_resolution_cannot_waive_invalid_hold",
        intake.draft is None and bool(intake.invalid),
    )
    replacement = next(c for c in changes(full) if c["field"] == "customer_phone")
    replacement["kind"] = "correction"
    intake.apply(proposal(full, changes=[replacement]))
    checked(
        "valid_replacement_reuses_completion", intake.snapshot()["status"] == "ready_for_checking"
    )

    case, intake = loaded("c30@3", intent="no_change")
    old_count = intake.details["parcel_count"]
    bad_count = next(c for c in changes(case) if c["field"] == "parcel_count")
    bad_count.update(value="0", kind="correction")
    intake.apply(proposal(case, changes=[bad_count]))
    full = ALL_CASE_BY_ID["c30"]
    intake.transcript.append(message_record(full.messages[3]))
    additions = [c for c in changes(full) if c["evidence"][0]["message_id"] == "m4"]
    intake.apply(proposal(ALL_CASE_BY_ID["c30@4"], changes=additions))
    intake.transcript.append(message_record(full.messages[4]))
    intake.apply(proposal(full, intent="finished"))
    checked(
        "invalid_optional_hold_survives_unrelated_detail_and_completion",
        intake.details["parcel_count"] == old_count
        and "parcel_count" in intake.invalid
        and intake.draft is None
        and "map_link" in intake.details,
    )

    for case_id in ("r01", "r12"):
        _, intake = loaded(f"{case_id}@2")
        full = ALL_CASE_BY_ID[case_id]
        intake.transcript.append(message_record(full.messages[2]))
        intake.apply(proposal(full, intent="continue"))
        intake.apply(proposal(full))
        checked(f"{case_id}_pause_revokes_completion", not intake.complete and intake.draft is None)
    case, intake = loaded("r02@2")
    full = ALL_CASE_BY_ID["r02"]
    intake.transcript.append(message_record(full.messages[2]))
    intake.apply(proposal(full, intent="cancel"))
    try:
        intake.apply(proposal(full, intent="finished"))
    except ValueError:
        checked("cancellation_cannot_reopen", intake.cancelled and intake.draft is None)
    else:
        raise AssertionError("Cancelled operation reopened")

    case, intake = loaded("c06")
    intake.interpretation_pending = True
    checked(
        "pending_interpretation_blocks_prior_readiness",
        intake.snapshot()["canonical_order"] is None,
    )
    intake.apply(proposal(case))
    checked("processed_noop_retains_completion", intake.complete and intake.draft is not None)

    class Geography:
        async def resolve_geography(self, request):
            return GeoResolution(
                draft_id=request.order.draft_id,
                input_fingerprint=GeoResolution.fingerprint_for(
                    request.order, country_code=request.country_context
                ),
                status="unresolved",
                reasons=("insufficient_address",),
                evaluated_at=utc_now(),
            )

    class Company:
        async def validate_order(self, request):
            return CompanyOrderValidationResult(
                draft_id=request.order.draft_id,
                input_fingerprint=request.fingerprint(),
                evaluated_at=utc_now(),
                status="completed",
            )

    def run_inline(coroutine):
        # Supplied ports return inline, avoiding even Windows event-loop sockets.
        try:
            coroutine.send(None)
        except StopIteration as done:
            return done.value
        finally:
            coroutine.close()
        raise AssertionError("Supplied ports must never suspend for I/O")

    def reviewed(case_id):
        prefix = ALL_CASE_BY_ID[f"{case_id}@2"]
        intake = candidate.Intake(account(prefix))
        intake.transcript = [message_record(prefix.messages[0])]
        flow = SingleOrderConversation(
            intake,
            OrderChecker(Geography(), Company()),
            OrderReviewer(TransientOrderReviews(), RecordingMessagingAdapter()),
            MessageRecipient(
                channel="whatsapp", recipient_reference=prefix.context.sender_reference
            ),
            uuid4(),
        )
        turn = flow.begin_turn(prefix.messages[1].identity.message_id, prefix.messages[1].text)
        run_inline(
            flow.apply(
                proposal(
                    prefix,
                    changes=changes(prefix),
                    intent="finished",
                    address_quality="adequate",
                    address_evidence=[evidence(prefix.messages[0])],
                ),
                turn=turn,
            )
        )
        return ALL_CASE_BY_ID[case_id], flow

    for case_id, decision in (
        ("r09", "approve"),
        ("r08", "approve"),
        ("r11", "correction"),
        ("c29", "unclear"),
    ):
        case, flow = reviewed(case_id)
        old = flow.review().summary
        message = case.messages[-1]
        turn = flow.begin_turn(message.identity.message_id, message.text)
        updates = dict(
            review_decision=decision,
            review_reference=str(old.message_reference),
            review_evidence=[evidence(message)],
        )
        if case_id in ("r08", "r11"):
            field = "order_price" if case_id == "r08" else "customer_phone"
            update = next(c for c in changes(case) if c["field"] == field)
            update["kind"] = "correction"
            if case_id == "r11":
                update["value"] = "123"  # Manual invalid-replacement control.
            updates["changes"] = [update]
        elif case_id == "c29":
            updates.update(
                intent="unclear",
                issues=[
                    dict(
                        field="order_price",
                        explanation="Preserved uncertain correction",
                        evidence=[evidence(message)],
                    )
                ],
            )
        run_inline(flow.apply(proposal(case, **updates), turn=turn))
        if case_id == "r09":
            checked(
                "current_summary_approval_uses_existing_workflow",
                flow.confirmation_evidence().matches_order(flow.intake.draft),
            )
        elif case_id == "r08":
            checked(
                "mixed_correction_requires_new_summary_and_approval",
                flow.review().confirmation is None
                and flow.review().summary.message_reference != old.message_reference
                and str(flow.review().request.order.order_price) == "35",
            )
        else:
            checked(
                f"{case_id}_correction_holds_confirmation",
                flow.review().confirmation is None
                and flow.review().summary is None
                and flow.intake.draft is None,
            )

    checked(
        "reply_metadata_api_absent",
        "reply_to_message_id"
        not in inspect.signature(SingleOrderConversation.begin_turn).parameters,
    )
    limitations.append(
        "Actual reply_to_message_id is not accepted/validated; "
        "summary UUID binding is a separate supported guard."
    )
    case, intake = loaded("r01@2")
    full = ALL_CASE_BY_ID["r01"]
    intake.transcript.append(message_record(full.messages[2]))
    intake.apply(proposal(full, intent="finished"))
    checked("misclassified_pause_can_still_reach_readiness", intake.draft is not None)
    limitations.append(
        "A manually misclassified pause with verbatim evidence still passes; "
        "correct intent labels, not natural-language understanding, were verified."
    )
    case, intake = loaded("c06")
    price = next(c for c in changes(case) if c["field"] == "order_price")
    price.update(value="18.45", kind="correction")
    intake.apply(proposal(case, changes=[price]))
    checked(
        "equivalent_model_decimal_scale_is_not_source_derived",
        str(intake.draft.order_price) == "18.45",
    )
    limitations.append(
        "Code preserves proposed decimal scale, but does not derive "
        "the merchant's 18.4500 representation."
    )
    print(
        json.dumps(
            dict(
                origin="manual_contract_checks_of_preserved_references",
                extractor_ran=False,
                application_source=str(source),
                assertion_count=len(checks),
                assertions=checks,
                observed_limitations=limitations,
            ),
            ensure_ascii=True,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

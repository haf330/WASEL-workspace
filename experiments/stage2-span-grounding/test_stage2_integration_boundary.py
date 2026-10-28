"""Offline boundary checks using preserved records; no new merchant conversations.

These test actual wasel_core check contracts and coordinator with supplied ports.
They do not run an extractor or establish extraction accuracy.
"""

from decimal import Decimal

import pytest
from pydantic import ValidationError
from stage2_integration_boundary import (
    ExtractionEnvelope,
    ExtractionSnapshot,
    evaluate_candidate,
)
from stage2_span_grounding_evaluator import evaluate_case, mutation_controls
from stage2_span_grounding_experiment_cases import ALL_CASE_BY_ID, ALL_CASES
from test_stage2_span_grounding import forbid_network, revised  # noqa: F401
from wasel_core.checking.orders import OrderChecker
from wasel_core.domain.accounts import AccountContext, AccountOrderDefaults
from wasel_core.domain.geo import GeoResolution
from wasel_core.domain.models import CanonicalOrderDraft
from wasel_core.domain.order_checking import OrderCheckRequest
from wasel_core.domain.validation import CompanyOrderValidationResult


def snapshot(case, **updates):
    context = case.context
    defaults = AccountOrderDefaults(
        currency=context.default_currency,
        currency_source="company" if context.default_currency else None,
        phone_region=context.phone_region,
        phone_region_source="company" if context.phone_region else None,
    )
    request = ExtractionSnapshot(
        revision=0,
        messages=case.messages,
        context=context,
        account_context=AccountContext(
            actor_id=context.created_by,
            merchant_id=context.merchant_id,
            merchant_name="Preserved synthetic reference merchant",
            entry_mode="merchant",
            defaults=defaults,
            checked_at=case.messages[0].recorded_at,
        ),
        country_context=None,
    )
    return revised(request, **updates) if updates else request


def replay_payload(request, extraction):
    """Reference replay only. Never present this helper as an extractor."""
    return ExtractionEnvelope(
        schema_version="stage2.snapshot.v1",
        input_fingerprint=request.fingerprint(),
        extraction=extraction,
    ).model_dump(mode="json")


@pytest.mark.parametrize("case", ALL_CASES, ids=lambda case: case.case_id)
def test_existing_reference_replay_reaches_only_the_expected_handoff(case):
    request = snapshot(case)
    result = evaluate_candidate(request, replay_payload(request, case.extraction))
    assert (result.action == "checking") is case.expected_ready
    if case.expected_ready:
        assert type(result.check_request) is OrderCheckRequest
        assert result.check_request.order.draft_id == case.context.draft_id
        assert result.check_request.company_checks_owner == "wasel"
        for field, value in case.expected_values.items():
            assert result.check_request.order.model_dump(mode="json")[field] == value
    else:
        assert result.check_request is None
        assert result.codes == case.expected_blockers


@pytest.mark.parametrize("case_id", ("r01", "r02", "r09", "r10", "r12", "c01@1", "c01@3"))
def test_honest_blockers_stop_before_canonical_construction(case_id, monkeypatch):
    case = ALL_CASE_BY_ID[case_id]
    request = snapshot(case)
    payload = replay_payload(request, case.extraction)

    def forbidden(*args, **kwargs):
        raise AssertionError("blocked output must not construct a canonical draft")

    monkeypatch.setattr(CanonicalOrderDraft, "model_validate", forbidden)
    assert evaluate_candidate(request, payload).check_request is None


@pytest.mark.parametrize("change", ("revision", "message", "reply", "draft", "defaults"))
def test_stale_output_is_rejected_before_grounding(change, monkeypatch):
    case = ALL_CASE_BY_ID["c01"]
    request = snapshot(case)
    payload = replay_payload(request, case.extraction)
    if change == "revision":
        current = revised(request, revision=1)
    elif change in ("message", "reply"):
        message = request.messages[-1]
        message = revised(
            message,
            **(
                {"text": request.messages[0].text}
                if change == "message"
                else {"reply_to_message_id": "m1"}
            ),
        )
        current = revised(request, messages=(*request.messages[:-1], message))
    elif change == "draft":
        current = revised(
            request,
            context=revised(request.context, draft_id=ALL_CASE_BY_ID["c02"].context.draft_id),
        )
    else:
        current = revised(
            request,
            context=revised(request.context, default_currency="LBP"),
            account_context=revised(
                request.account_context,
                defaults=revised(
                    request.account_context.defaults, currency="LBP", currency_source="company"
                ),
            ),
        )

    def forbidden(*args, **kwargs):
        raise AssertionError("stale output must be refused before canonical construction")

    monkeypatch.setattr(CanonicalOrderDraft, "model_validate", forbidden)
    assert evaluate_candidate(current, payload).codes == ("stale_input_fingerprint",)


@pytest.mark.parametrize("injected", ("context", "merchant_id", "ready_for_checking"))
def test_model_cannot_override_trusted_inputs_or_readiness(injected):
    case = ALL_CASE_BY_ID["c01"]
    request = snapshot(case)
    payload = replay_payload(request, case.extraction)
    payload[injected] = "untrusted"
    assert evaluate_candidate(request, payload).codes == ("invalid_extraction_envelope",)


def test_copied_invalid_records_are_revalidated():
    case = ALL_CASE_BY_ID["c01"]
    request = snapshot(case)
    envelope = ExtractionEnvelope(
        schema_version="stage2.snapshot.v1",
        input_fingerprint=request.fingerprint(),
        extraction=case.extraction.model_copy(update={"order_price_normalized_value": True}),
    )
    assert evaluate_candidate(request, envelope).action == "reject"
    with pytest.raises(ValidationError):
        evaluate_candidate(
            request.model_copy(update={"context": revised(request.context, created_by="other")}),
            replay_payload(request, case.extraction),
        )


def test_missing_detail_reports_fields_but_pause_does_not_prompt_for_completion():
    case = ALL_CASE_BY_ID["c01@3"]
    request = snapshot(case)
    result = evaluate_candidate(request, replay_payload(request, case.extraction))
    assert result.action == "hold"
    assert result.check_request is None


class SuppliedGeography:
    def __init__(self):
        self.calls = []

    async def resolve_geography(self, request):
        self.calls.append(request)
        return GeoResolution(
            draft_id=request.order.draft_id,
            input_fingerprint=GeoResolution.fingerprint_for(
                request.order, country_code=request.country_context
            ),
            status="unresolved",
            reasons=("insufficient_address",),
            evaluated_at=request.order.updated_at,
        )


class SuppliedCompany:
    def __init__(self, status):
        self.status, self.calls = status, []

    async def validate_order(self, request):
        self.calls.append(request)
        return CompanyOrderValidationResult(
            draft_id=request.order.draft_id,
            input_fingerprint=request.fingerprint(),
            status=self.status,
            reason=None if self.status == "completed" else "Supplied offline failure",
            evaluated_at=request.order.updated_at,
        )


def run_supplied_ports(coroutine):
    # Every supplied port returns inline. Avoid event-loop wakeup sockets, which
    # Windows creates even without external I/O; keep the network guard intact.
    try:
        coroutine.send(None)
    except StopIteration as completed:
        return completed.value
    finally:
        coroutine.close()
    raise AssertionError("Supplied offline ports must not suspend for I/O")


@pytest.mark.parametrize(
    "status,blocked", (("completed", False), ("temporarily_unavailable", True))
)
def test_real_checker_keeps_geographic_review_separate_from_company_blocking(status, blocked):
    case = ALL_CASE_BY_ID["c06"]
    request = snapshot(case)
    boundary = evaluate_candidate(request, replay_payload(request, case.extraction))
    assert str(boundary.check_request.order.order_price) == "18.4500"
    geography, company = SuppliedGeography(), SuppliedCompany(status)
    result = run_supplied_ports(
        OrderChecker(geography, company).check_order(boundary.check_request)
    )
    assert len(geography.calls) == len(company.calls) == 1
    assert result.matches_request(boundary.check_request)
    assert result.needs_operations_review
    assert result.blocks_submission is blocked
    changed = revised(
        boundary.check_request,
        order=revised(boundary.check_request.order, order_price=Decimal("18.46")),
    )
    assert not result.matches_request(changed)


def test_summary_approval_never_becomes_confirmation_or_a_new_draft():
    case = ALL_CASE_BY_ID["r09"]
    request = snapshot(case)
    result = evaluate_candidate(request, replay_payload(request, case.extraction))
    assert result.action == "review_required"
    assert result.check_request is None


@pytest.mark.parametrize("label", ("omitted_conflict", "stale_price"))
def test_semantically_wrong_but_grounded_records_still_need_independent_evaluation(label):
    _, case, payload = next(item for item in mutation_controls() if item[0] == label)
    request = snapshot(case)
    envelope = replay_payload(request, case.extraction)
    envelope["extraction"] = payload
    # Deliberately preserve this limitation: passing the boundary is not accuracy.
    assert evaluate_candidate(request, envelope).action == "checking"
    assert evaluate_case(case, payload)["unsafe_draft"]

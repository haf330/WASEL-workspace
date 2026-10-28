"""Offline snapshot adapter, not the proposed incremental intake implementation.

The caller supplies trusted context; an extractor can supply only a bound record.
No extractor is implemented here. Tests replay existing synthetic reference records.
This module calls no ports, stores no state and creates no confirmation evidence.
See INTEGRATION_PLAN.md for the delta/reducer work still required in the application.
"""

from dataclasses import dataclass
from typing import Annotated, Literal, Protocol, Self

from pydantic import Field, ValidationError, model_validator
from stage2_span_grounding_prototype import (
    GroundingError,
    IntakeContext,
    SpanGroundedOrder,
    validate_extraction,
)
from wasel_core.domain.accounts import AccountContext
from wasel_core.domain.geo import CountryCode
from wasel_core.domain.geographic_resolution import CompanyGeoSnapshot
from wasel_core.domain.memory import ConversationMessage
from wasel_core.domain.order_checking import OrderCheckRequest
from wasel_core.domain.records import Fingerprint, Record


class ExtractionSnapshot(Record):
    """Code-owned inputs, with no expected answer or reference-case identifier.

    Deliberately merchant-only: the experiment hardcodes merchant entry. Trusted
    account/default provenance must agree before canonical construction is tried.
    Revision and full-input fingerprint detect stale work, not authentication.
    """

    revision: Annotated[int, Field(strict=True, ge=0)]
    messages: Annotated[tuple[ConversationMessage, ...], Field(min_length=1)]
    context: IntakeContext
    account_context: AccountContext
    country_context: CountryCode | None
    company_geography: CompanyGeoSnapshot | None = None

    @model_validator(mode="after")
    def require_matching_trusted_inputs(self) -> Self:
        account, context = self.account_context, self.context
        if account.entry_mode != "merchant":
            raise ValueError("snapshot adapter supports merchant entry only")
        if account.merchant_id != context.merchant_id or account.actor_id != context.created_by:
            raise ValueError("account and intake identity must agree")
        if (
            account.defaults.phone_region != context.phone_region
            or account.defaults.currency != context.default_currency
            or account.defaults.delivery_country != self.country_context
        ):
            raise ValueError("defaults must come from the supplied account snapshot")
        return self


class ExtractionEnvelope(Record):
    """Untrusted extractor output; cannot replace context, messages or defaults."""

    schema_version: Literal["stage2.snapshot.v1"]
    input_fingerprint: Fingerprint
    extraction: SpanGroundedOrder


class SnapshotExtractionPort(Protocol):
    """Candidate seam only; the product will expose one delta proposal tool.

    Implementations receive only this snapshot, without gold labels, case IDs or
    future messages. This offline experiment provides no model implementation.
    """

    async def extract(self, request: ExtractionSnapshot) -> ExtractionEnvelope: ...


@dataclass(frozen=True)
class BoundaryOutcome:
    action: Literal["reject", "hold", "clarify", "cancelled", "review_required", "checking"]
    codes: tuple[str, ...] = ()
    clarification_fields: tuple[str, ...] = ()
    check_request: OrderCheckRequest | None = None


def evaluate_candidate(request: ExtractionSnapshot, payload: object) -> BoundaryOutcome:
    """Validate a full snapshot and prepare an existing check request when eligible.

    Invalid extractor contracts are rejected; honest incomplete/uncertain records
    are held or returned for clarification. Canonical local errors also hold the
    handoff. Caller-input errors and programming/cancellation errors propagate.
    No partial updates, issue resolution or state mutation is implemented here.
    """
    request = ExtractionSnapshot.model_validate_json(request.model_dump_json(warnings=False))
    try:
        envelope = ExtractionEnvelope.model_validate(payload)
        # Revalidate nested instances, including unsafe model_copy/model_construct.
        envelope = ExtractionEnvelope.model_validate_json(envelope.model_dump_json(warnings=False))
    except ValidationError:
        return BoundaryOutcome("reject", ("invalid_extraction_envelope",))
    if envelope.input_fingerprint != request.fingerprint():
        return BoundaryOutcome("reject", ("stale_input_fingerprint",))
    extraction = envelope.extraction
    try:
        grounded = validate_extraction(extraction, request.messages, request.context)
    except GroundingError as error:
        return BoundaryOutcome("reject", (str(error),))
    except ValidationError as error:
        fields = tuple(sorted({str(item["loc"][0]) for item in error.errors() if item["loc"]}))
        return BoundaryOutcome("clarify", ("invalid_canonical_values",), fields)
    if grounded.draft is not None:
        check_request = OrderCheckRequest(
            order=grounded.draft,
            account_context=request.account_context,
            country_context=request.country_context,
            company_geography=request.company_geography,
        )
        return BoundaryOutcome("checking", check_request=check_request)
    if grounded.blockers == ("summary:approval_requires_existing_review",):
        # An annotation is not SummaryReply, actor authority or OrderConfirmation.
        return BoundaryOutcome("review_required", grounded.blockers)
    if extraction.completion_status == "cancelled" or "summary:cancelled" in grounded.blockers:
        return BoundaryOutcome("cancelled", grounded.blockers)
    fields = tuple(
        sorted(
            {item.field for item in extraction.missing_fields}
            | {item.field for item in extraction.unresolved_references}
            | {item.field for item in extraction.source_conflicts}
        )
    )
    action = (
        "clarify" if extraction.completion_status in ("explicit_complete", "ambiguous") else "hold"
    )
    return BoundaryOutcome(action, grounded.blockers, fields)

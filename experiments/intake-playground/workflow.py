"""Local conversation wiring: configured geography and simulated company/messaging."""

from uuid import UUID

from wasel_core.adapters.recording_messaging import RecordingMessagingAdapter
from wasel_core.checking import OrderChecker, OrderReviewer
from wasel_core.domain.geo import GeoResolution
from wasel_core.domain.messaging import MessageRecipient
from wasel_core.domain.records import utc_now
from wasel_core.domain.validation import CompanyOrderValidationResult
from wasel_core.intake.review import SingleOrderConversation
from wasel_core.memory.transient_reviews import TransientOrderReviews


class SuppliedGeography:
    def __init__(self, session):
        self.session = session

    async def resolve_geography(self, request):
        return GeoResolution(
            draft_id=request.order.draft_id,
            input_fingerprint=GeoResolution.fingerprint_for(
                request.order, country_code=request.country_context
            ),
            status="unresolved",
            evaluated_at=utc_now(),
            reasons=("insufficient_address",)
            if self.session.address_quality == "no_more_detail"
            else ("missing_mapping",),
        )


class SuppliedCompany:
    def __init__(self):
        self.mode = "normal"

    async def validate_order(self, request):
        return CompanyOrderValidationResult(
            draft_id=request.order.draft_id,
            input_fingerprint=request.fingerprint(),
            evaluated_at=utc_now(),
            status="completed",
            issues=(
                {
                    "code": "simulated_block",
                    "message": "Supplied simulated company error.",
                    "severity": "error",
                    "fields": ("order_price",),
                },
            )
            if self.mode == "blocking"
            else (),
        )


class LiveGeography:
    def __init__(self, session, runtime):
        self.session = session
        self.runtime = runtime

    async def resolve_geography(self, request):
        self.session.geographic_attribution = {"sources": []}
        self.session.geographic_diagnostics = None

        def before_model():
            guard = getattr(self.session, "geographic_model_guard", None)
            if guard is not None:
                guard()

        def diagnostics(value):
            self.session.geographic_diagnostics = value

        def attribution(value):
            self.session.geographic_attribution = value

        return await self.runtime.resolve(
            request, before_model=before_model, diagnostics=diagnostics, attribution=attribution
        )


class LiveAddressAssessment:
    def __init__(self, session):
        self.session = session

    async def assess_address(self, request):
        self.session.address_assessment_sources = []
        self.session.address_assessment_diagnostics = None

        def before_model():
            guard = getattr(self.session, "geographic_model_guard", None)
            if guard:
                guard()

        def diagnostics(value):
            self.session.address_assessment_diagnostics = value

        def attribution(value):
            self.session.address_assessment_sources = value["sources"]

        return await self.session.routing_runtime.assess_address(
            request, before_model=before_model, diagnostics=diagnostics, attribution=attribution
        )


def conversation(session):
    if not hasattr(session, "flow"):
        session.company = SuppliedCompany()
        session.flow = SingleOrderConversation(
            session,
            OrderChecker(
                LiveGeography(session, session.routing_runtime)
                if getattr(session, "routing_runtime", None) is not None
                else SuppliedGeography(session),
                session.company,
            ),
            OrderReviewer(TransientOrderReviews(), RecordingMessagingAdapter()),
            MessageRecipient(channel="whatsapp", recipient_reference="simulated:merchant"),
            UUID(session.id),
            address_assessor=LiveAddressAssessment(session)
            if getattr(session, "routing_runtime", None) is not None
            else None,
        )
    return session.flow

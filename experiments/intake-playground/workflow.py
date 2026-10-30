"""Local conversation wiring: configured geography and simulated company/messaging."""

from uuid import UUID

from core import ROOT, simulated_account
from wasel_core.adapters.recording_messaging import RecordingMessagingAdapter
from wasel_core.checking import OrderChecker, OrderReviewer
from wasel_core.domain.geo import GeoResolution
from wasel_core.domain.messaging import MessageRecipient
from wasel_core.domain.records import utc_now
from wasel_core.domain.validation import CompanyOrderValidationResult
from wasel_core.intake.review import SingleOrderConversation
from wasel_core.memory.database import SQLiteDatabase
from wasel_core.memory.order_reviews import SQLiteOrderReviews
from wasel_core.memory.submissions import SQLiteSubmissions
from wasel_core.memory.transient_reviews import TransientOrderReviews
from wasel_core.submission import OrderSubmitter
from wasel_runtime.settings import load_settings
from wasel_runtime.simulator.company import SimulatedCompany
from wasel_runtime.simulator.fixtures import AccountCatalog, load_catalogs
from wasel_runtime.simulator.state import SimulatorState
from wasel_runtime.simulator.submission import PreparedSimulatorCreation


def synthetic_submission(directory, *, scenario=None):
    """Fresh process-owned synthetic databases; no network client or restart replay."""
    settings = load_settings(ROOT / "WASEL/examples/simulator.toml")
    settings = settings.model_copy(
        update={
            "application_database": directory / "application.sqlite3",
            "simulator_database": directory / "company.sqlite3",
        }
    )
    SQLiteDatabase.initialize(settings.application_database, dataset="synthetic")
    SimulatorState.initialize(settings.simulator_database)
    account = simulated_account()
    # Bind the existing invented playground identity to the existing simulator.
    catalogs = (
        AccountCatalog.model_validate(
            {
                "merchants": [
                    {"merchant_id": account.merchant_id, "display_name": account.merchant_name}
                ],
                "accounts": [
                    {
                        "actor_reference": "synthetic:merchant",
                        "actor_id": account.actor_id,
                        "entry_mode": "merchant",
                        "merchant_ids": [account.merchant_id],
                    }
                ],
            }
        ),
        load_catalogs(settings)[1],
    )
    return (
        SQLiteDatabase(settings.application_database, dataset="synthetic"),
        SimulatedCompany(settings, scenario=scenario, catalogs=catalogs),
    )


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


def conversation(session):
    if not hasattr(session, "flow"):
        session.company = SuppliedCompany()
        synthetic = getattr(session, "synthetic_submission", None)
        store = SQLiteOrderReviews(synthetic[0]) if synthetic else TransientOrderReviews()
        submitter = (
            OrderSubmitter(SQLiteSubmissions(synthetic[0]), PreparedSimulatorCreation(synthetic[1]))
            if synthetic
            else None
        )
        session.flow = SingleOrderConversation(
            session,
            OrderChecker(
                LiveGeography(session, session.routing_runtime)
                if getattr(session, "routing_runtime", None) is not None
                else SuppliedGeography(session),
                session.company,
            ),
            OrderReviewer(store, RecordingMessagingAdapter()),
            MessageRecipient(channel="whatsapp", recipient_reference="simulated:merchant"),
            UUID(session.id),
            submitter=submitter,
        )
    return session.flow

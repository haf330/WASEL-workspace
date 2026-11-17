"""Local conversation wiring: configured geography and simulated company/messaging."""

import copy
import threading
from collections import OrderedDict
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
from wasel_core.memory.order_history import SQLiteOrderHistory
from wasel_core.memory.order_reviews import SQLiteOrderReviews
from wasel_core.memory.submissions import SQLiteSubmissions
from wasel_core.memory.transient_reviews import TransientOrderReviews
from wasel_core.submission import OrderSubmitter
from wasel_runtime.settings import load_settings
from wasel_runtime.simulator.company import SimulatedCompany
from wasel_runtime.simulator.fixtures import AccountCatalog, load_catalogs
from wasel_runtime.simulator.state import SimulatorState
from wasel_runtime.simulator.submission import PreparedSimulatorCreation


def synthetic_submission(directory, *, scenario=None, resume=False):
    """Fresh synthetic databases, or explicit reopening for the background profile."""
    settings = load_settings(ROOT / "WASEL/examples/simulator.toml")
    settings = settings.model_copy(
        update={
            "application_database": directory / "application.sqlite3",
            "simulator_database": directory / "company.sqlite3",
        }
    )
    if not resume or not settings.application_database.exists():
        SQLiteDatabase.initialize(settings.application_database, dataset="synthetic")
    if not resume or not settings.simulator_database.exists():
        SimulatorState.initialize(settings.simulator_database)
    account = simulated_account()
    # Bind the existing invented playground identity to the existing simulator.
    catalogs = (
        AccountCatalog.model_validate(
            {
                "merchants": [
                    {
                        "merchant_id": account.merchant_id,
                        "display_name": account.merchant_name,
                        # Invented like the fixture merchant (owner P15); not a company rule.
                        "pickup": {
                            "pickup_address": "Invented pickup street 1, Fixture Area Alpha",
                            "pickup_branch_id": "fixture-branch",
                        },
                    }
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
        result, _ = await self.resolve_with_context(request)
        return result

    async def resolve_with_context(self, request):
        # The checker validates against the snapshot holding the area the loop chose.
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

        return await self.runtime.resolve_with_context(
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
                and not session.defer_geography
                else SuppliedGeography(session),
                session.company,
                defer_geography=session.defer_geography,
            ),
            OrderReviewer(store, RecordingMessagingAdapter()),
            MessageRecipient(channel="whatsapp", recipient_reference="simulated:merchant"),
            UUID(session.id),
            submitter=submitter,
            history_store=SQLiteOrderHistory(synthetic[0]) if synthetic else None,
            confirmed_handler=session.background.enqueue
            if getattr(session, "background", None)
            else None,
        )
    return session.flow


def background_orders(directory, synthetic, runtime):
    from wasel_runtime.confirmed_orders import ConfirmedOrders

    traces = OrderedDict()
    trace_lock = threading.Lock()

    def trace_for(order_id):
        with trace_lock:
            return copy.deepcopy(traces.get(str(order_id)))

    class Geography:
        async def resolve_with_context(self, request):
            if runtime and hasattr(runtime, "resolve_with_context"):
                order_id = str(request.order.draft_id)
                with trace_lock:
                    traces[order_id] = {"events": [], "diagnostics": None, "sources": []}
                    traces.move_to_end(order_id)
                    while len(traces) > 128:
                        traces.popitem(last=False)

                def add_event(event):
                    with trace_lock:
                        if order_id in traces and len(traces[order_id]["events"]) < 100:
                            traces[order_id]["events"].append(copy.deepcopy(event))

                def diagnostics(value):
                    with trace_lock:
                        if order_id in traces:
                            traces[order_id]["diagnostics"] = copy.deepcopy(value)

                def attribution(value):
                    with trace_lock:
                        if order_id in traces:
                            traces[order_id]["sources"] = copy.deepcopy(value.get("sources", []))

                return await runtime.resolve_with_context(
                    request, trace=add_event, diagnostics=diagnostics, attribution=attribution
                )
            return await self.resolve_geography(request), request.company_geography

        async def resolve_geography(self, request):
            if runtime:
                return await runtime.resolve(request)
            return GeoResolution(
                draft_id=request.order.draft_id,
                input_fingerprint=GeoResolution.fingerprint_for(
                    request.order, country_code=request.country_context
                ),
                evaluated_at=utc_now(),
                status="unresolved",
                reasons=("missing_mapping",),
            )

    path = directory / "confirmed-jobs.sqlite3"
    ConfirmedOrders.initialize(path)
    reviewer = OrderReviewer(SQLiteOrderReviews(synthetic[0]), RecordingMessagingAdapter())
    jobs = ConfirmedOrders(
        path,
        reviewer,
        OrderChecker(Geography(), SuppliedCompany()),
        OrderSubmitter(SQLiteSubmissions(synthetic[0]), PreparedSimulatorCreation(synthetic[1])),
        geography_context=runtime.reference.snapshot_for if runtime else None,
    )
    jobs.geographic_trace_for = trace_for
    return jobs

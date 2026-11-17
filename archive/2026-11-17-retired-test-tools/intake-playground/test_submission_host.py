"""Offline host wiring using invented messages and the actual SQLite/simulator path."""

import asyncio
import json
from threading import Thread
from unittest.mock import AsyncMock

import httpx
import pytest
from server import App, Budget, Handler, ThreadingHTTPServer
from test_semantic_host import ScriptedEndpoint
from wasel_core.checking import ReviewRefused
from wasel_core.intake.replies import submission_reply
from wasel_core.memory.database import (
    SCHEMA_VERSION,
    MemoryUnavailable,
    SQLiteDatabase,
    UnknownCommit,
)
from wasel_core.memory.order_history import SQLiteOrderHistory
from wasel_core.memory.order_reviews import SQLiteOrderReviews
from wasel_core.memory.submissions import SQLiteSubmissions
from workflow import conversation, synthetic_submission

DETAILS = {
    "customer_name": "Synthetic Customer",
    "customer_phone": "+12025550123",
    "original_address": "Synthetic Area Alpha, building A",
    "order_price": "12.30",
    "parcel_count": "1",
    "weight_kg": "1",
}
MESSAGE = (
    "Order for Synthetic Customer, +12025550123, Synthetic Area Alpha, building A. "
    "Price 12.30 USD, 1 parcel, weight 1 kg."
)


class MerchantEndpoint(ScriptedEndpoint):
    """Script interpretation only; all real host transitions and services execute."""

    language = "en"
    stale = False

    def generate(self, messages, *, proposal, audit=False, **kwargs):
        if audit or not proposal:
            return super().generate(messages, proposal=proposal, audit=audit, **kwargs)
        session = self.session
        current = session.transcript[-1]
        evidence = [{"message_id": current["id"], "excerpt": current["text"]}]
        body = {"changes": [], "response_language": self.language}
        if current["id"] == "m1":
            body.update(
                changes=[
                    {
                        "field": field,
                        "value": value,
                        "kind": "addition",
                        "evidence": [
                            {
                                "message_id": current["id"],
                                "excerpt": "Price 12.30 USD"
                                if field == "order_price"
                                else "1 parcel"
                                if field == "parcel_count"
                                else "weight 1 kg"
                                if field == "weight_kg"
                                else value,
                            }
                        ],
                    }
                    for field, value in DETAILS.items()
                ],
                address_quality="adequate",
                address_evidence=evidence,
            )
        elif current["id"] == "m2":
            body.update(intent="finished", intent_evidence=evidence)
        else:
            review = conversation(session).review()
            body.update(
                review_decision="approve",
                review_reference="stale"
                if self.stale or not review.summary
                else str(review.summary.message_reference),
                review_evidence=evidence,
            )
        self.calls.append((True, False, False))
        return {
            "tool_calls": [
                {
                    "id": "scripted",
                    "function": {
                        "name": "propose_order_changes",
                        "arguments": json.dumps(body),
                    },
                }
            ]
        }, {}


def setup(tmp_path, *, scenario="unprotected", synthetic=True, language="en", intake_only=False):
    endpoint = MerchantEndpoint(Budget(tmp_path / "budget.sqlite3"), ["pass"] * 8)
    endpoint.language = language
    app = App(
        endpoint,
        synthetic=synthetic_submission(tmp_path / "run", scenario=scenario) if synthetic else None,
        intake_only=intake_only,
    )
    session = app.new_session()
    endpoint.session = session
    initial = app.turn(session, MESSAGE)
    assert not initial["last_error"], initial["last_error"]
    state = app.turn(session, "These are all the order details.")
    flow = conversation(session)
    assert not state["last_error"]
    assert flow.review(), {
        k: state[k] for k in ("details", "issues", "complete", "status", "trace")
    }
    assert flow.review().summary and not flow.review().confirmation
    if synthetic:
        flow.submitter.creation.execute_prepared = AsyncMock(
            wraps=flow.submitter.creation.execute_prepared
        )
    return app, session, flow


@pytest.mark.parametrize(
    ("language", "expected"),
    [
        ("en", "Please confirm the summary above or tell us what to correct."),
        ("ar", "يرجى تأكيد الملخص أعلاه أو إخبارنا بما تريد تصحيحه."),
    ],
)
def test_intake_only_summary_reply_does_not_claim_order_is_saved(tmp_path, language, expected):
    app, session, flow = setup(tmp_path, intake_only=True, language=language)
    assert flow.review().summary and not flow.confirmed_saved
    assert session.transcript[-1]["text"] == expected


def orders(app):
    with app.synthetic[1].state.transaction() as db:
        return db.execute("SELECT * FROM orders").fetchall()


@pytest.mark.parametrize("category", [None, "normal", "bulky_heavy", "unknown"])
@pytest.mark.parametrize("synthetic", [False, True])
def test_optional_weight_classification_review_and_synthetic_translation(
    tmp_path, monkeypatch, category, synthetic
):
    import sys

    details = {field: value for field, value in DETAILS.items() if field != "weight_kg"}
    if category is not None:
        details["parcel_service"] = category
    monkeypatch.setattr(sys.modules[__name__], "DETAILS", details)
    monkeypatch.setattr(
        sys.modules[__name__], "MESSAGE", MESSAGE.replace("weight 1 kg.", category or "")
    )
    app, session, flow = setup(tmp_path, synthetic=synthetic)
    state = app.turn(session, "Yes, the summary is correct.")
    assert not state["last_error"]
    assert flow.review().confirmation_usable and flow.intake.draft.weight_kg is None
    assert flow.intake.draft.parcel_service == category
    if not synthetic:
        assert not flow.submission_started and flow.snapshot()["review"]["status"] == "confirmed"
        return
    execution = SQLiteSubmissions(app.synthetic[0]).load(flow.key)
    translated = json.loads(execution.journal.translated_parameters_json)
    assert translated["order"].get("parcel_service") == category
    assert translated["order"]["weight_kg"] is None
    assert flow.submission_outcome.status == "accepted" and len(orders(app)) == 1
    stored = json.loads(orders(app)[0]["request"])
    assert (
        stored["order"].get("parcel_service") == category and stored["order"]["weight_kg"] is None
    )
    with pytest.raises(ReviewRefused, match="submission_started"):
        app.turn(session, "Actually the parcel is bulky or heavy")
    reopened = SQLiteDatabase(app.synthetic[0].path, dataset="synthetic")
    assert SQLiteOrderReviews(reopened).load(flow.key).confirmation_usable
    timeline = SQLiteOrderHistory(reopened).timeline(flow.key)
    assert timeline["submission_history_reference"]
    (history,) = timeline["confirmations"]
    assert history.summaries[-1].message == flow.review().summary
    assert history.confirmation == flow.review().confirmation
    assert (
        SQLiteSubmissions(reopened).load(flow.key).journal.translated_parameters_json
        == execution.journal.translated_parameters_json
    )


@pytest.mark.parametrize("language", ["en", "ar"])
def test_messages_through_confirmation_official_number_and_no_duplicate(tmp_path, language):
    app, session, flow = setup(tmp_path, language=language)
    state = app.turn(session, "Yes, the summary is correct.")
    assert not state["last_error"]
    outcome = flow.submission_outcome
    assert outcome.status == "accepted" and state["submission"]["intake_closed"]
    assert len(orders(app)) == 1
    number = orders(app)[0]["number"]
    assert number in state["transcript"][-1]["text"]
    assert state["submission"]["text"] == flow.reviewer.messaging.messages[-1].text
    assert state["submission"]["text"] == submission_reply(outcome, language=language)
    assert app.endpoint.calls[-1] == (False, True, False)  # audit; no model reply
    original = flow.review()
    for _ in range(2):
        with pytest.raises(ReviewRefused, match="submission_started"):
            app.turn(session, "Change the price")
        with pytest.raises(ValueError, match="Submission has started"):
            app.simulate_check(session, "blocking")
        asyncio.run(flow.submitter.submit(flow.key))
        asyncio.run(flow.report(outcome, language=language))
        assert app.view(session)["submission"]["evidence"]
    assert flow.review() == original and original.confirmation_usable
    assert flow.submitter.creation.execute_prepared.await_count == 1
    assert len(flow.reviewer.messaging.messages) == 2
    assert len(orders(app)) == 1
    reopened = SQLiteDatabase(app.synthetic[0].path, dataset="synthetic")
    assert SQLiteOrderReviews(reopened).load(flow.key).confirmation_usable
    assert SQLiteSubmissions(reopened).load(flow.key).result == outcome.result
    with reopened.transaction() as db:
        assert db.execute("PRAGMA user_version").fetchone()[0] == SCHEMA_VERSION
        assert db.execute("SELECT count(*) FROM messages").fetchone()[0] == 0
    fresh = app.new_session()
    assert not fresh.transcript and not conversation(fresh).submission_started


@pytest.mark.parametrize("category", [None, "unknown"])
def test_unknown_dual_service_submits_supported_locality_without_route(
    tmp_path, monkeypatch, category
):
    import sys
    from types import SimpleNamespace

    from wasel_core.domain.geo import GeoResolution
    from wasel_core.domain.records import utc_now
    from wasel_runtime.routing_reference import RoutingData, RoutingPolicy, RoutingReference

    details = {k: v for k, v in DETAILS.items() if k != "weight_kg"}
    if category:
        details["parcel_service"] = category
    monkeypatch.setattr(sys.modules[__name__], "DETAILS", details)
    monkeypatch.setattr(
        sys.modules[__name__], "MESSAGE", MESSAGE.replace("weight 1 kg.", category or "")
    )
    app, session, flow = setup(tmp_path)
    rows = [
        dict(
            reference=f"synthetic:{i}",
            area="Synthetic Area Alpha",
            area_context="Test group",
            service=service,
            branch_id=f"B{i}",
            branch_name="Synthetic branch",
            route_id=f"R{i}",
            route_name="Synthetic route",
            source_row=i,
        )
        for i, service in [(2, "normal"), (3, "bulky")]
    ]
    reference = RoutingReference(
        RoutingData(
            version="synthetic-v1",
            status="owner_curated_test_reference",
            source_sha256="a" * 64,
            source_sheet="Synthetic",
            coverage_complete=False,
            policy={},
            counts={"retained_assignments": 2, "retained_areas": 1},
            assignments=rows,
        ),
        RoutingPolicy(dual_service_group="Test group"),
    )
    flow.intake.geography_context = reference.snapshot_for

    async def partial(request):
        area = request.company_geography.areas[0]
        assert not area.assignments and "parcel service is unknown" in area.description
        return GeoResolution(
            draft_id=request.order.draft_id,
            input_fingerprint=GeoResolution.fingerprint_for(request.order, country_code="LB"),
            evaluated_at=utc_now(),
            status="unresolved",
            locality=area.name,
            country_code="LB",
            reasons=("missing_mapping",),
            evidence_references=(area.reference,),
            mapping_version=reference.version,
        )

    flow.checker.geography = SimpleNamespace(resolve_geography=partial)
    flow.reviewer.invalidate_checks(flow.key, "Fresh synthetic dual-service context")
    # Mapping-only rechecking preserves the exact business summary; the current
    # merchant reply can approve it after fresh checks. Category edits differ.
    state = app.turn(session, "Yes, the summary is correct.")
    assert not state["last_error"] and flow.submission_outcome.status == "accepted"
    submitted = json.loads(orders(app)[0]["request"])
    assert submitted["order"]["weight_kg"] is None
    assert submitted["order"].get("parcel_service") == category
    assert submitted["geo_resolution"]["locality"] == "Synthetic Area Alpha"
    assert submitted["geo_resolution"]["route_id"] is None
    assert submitted["geo_resolution"]["status"] == "unresolved"


@pytest.mark.parametrize("hold", ["stale", "semantic", "blocking", "correction"])
def test_held_confirmation_cannot_submit(tmp_path, hold):
    app, session, flow = setup(tmp_path)
    if hold == "stale":
        app.endpoint.stale = True
    elif hold == "semantic":
        app.endpoint.outcomes = ["findings", "findings"]
    elif hold == "blocking":
        app.simulate_check(session, "blocking")
    else:
        flow.correction_pending = True
    app.turn(session, "Yes, the summary is correct.")
    assert not flow.submission_started and not orders(app)
    assert flow.submitter.creation.execute_prepared.await_count == 0


@pytest.mark.parametrize(
    "scenario,status,count",
    [
        ("lost_reply", "unknown", 1),
        ("rejected", "rejected", 0),
        ("definite_failure", "failed", 0),
    ],
)
@pytest.mark.parametrize("language", ["en", "ar"])
def test_company_outcomes_visible_without_model_claim(tmp_path, scenario, status, count, language):
    app, session, flow = setup(tmp_path, scenario=scenario, language=language)
    state = app.turn(session, "Yes, the summary is correct.")
    assert state["submission"]["status"] == status
    assert state["submission"]["text"] == submission_reply(
        flow.submission_outcome, language=language
    )
    assert state["submission"]["text"] in state["transcript"][-1]["text"]
    for _ in range(2):
        app.view(session)
        asyncio.run(flow.submitter.submit(flow.key))
    assert len(orders(app)) == count
    assert flow.submitter.creation.execute_prepared.await_count == 1


@pytest.mark.parametrize(
    "failure", ["send_value", "send_runtime", "send_failed", "display", "unfinished", "save"]
)
def test_failure_preserves_confirmation_evidence_and_never_resends(tmp_path, monkeypatch, failure):
    app, session, flow = setup(tmp_path)
    if failure.startswith("send"):
        original_send = flow.reviewer.messaging.send_text

        async def failed_send(message):
            if failure == "send_failed":
                result = await original_send(message)
                return result.model_copy(update={"status": "failed"})
            raise (ValueError if failure == "send_value" else RuntimeError)("outcome send failed")

        monkeypatch.setattr(flow.reviewer.messaging, "send_text", failed_send)
    elif failure == "display":
        original_view = app.view
        failed = False

        def failed_view(current):
            nonlocal failed
            if flow.submission_started and not failed:
                failed = True
                raise ValueError("late display failed")
            return original_view(current)

        monkeypatch.setattr(app, "view", failed_view)
    elif failure == "unfinished":
        flow.submitter.creation.execute_prepared = AsyncMock(
            side_effect=RuntimeError("interrupted")
        )
    else:
        monkeypatch.setattr(
            flow.submitter.store,
            "finish",
            lambda *args: (_ for _ in ()).throw(MemoryUnavailable("result write failed")),
        )
    state = app.turn(session, "Yes, the summary is correct.")
    assert flow.review().confirmation_usable
    assert not session.interpretation_pending
    assert state["submission"]["status"] == (
        "unfinished" if failure == "unfinished" else "accepted"
    )
    if failure == "save":
        assert state["submission"]["evidence"]["persistence"] == "unconfirmed"
        assert "unconfirmed" in state["submission"]["text"]
        assert orders(app)[0]["number"] in state["transcript"][-1]["text"]
    if failure.startswith("send"):
        assert state["submission"]["report_send_status"] in ("failed", "unconfirmed")
    for _ in range(2):
        with pytest.raises(ReviewRefused):
            app.turn(session, "Yes again")
        app.view(session)
        asyncio.run(flow.submitter.submit(flow.key))
    assert flow.submitter.creation.execute_prepared.await_count == 1
    assert len(orders(app)) == (0 if failure == "unfinished" else 1)


def test_review_only_mode_stays_transient_and_gets_natural_reply(tmp_path):
    app, session, flow = setup(tmp_path, synthetic=False)
    state = app.turn(session, "Yes, the summary is correct.")
    assert flow.review().confirmation_usable and flow.submitter is None
    assert state["submission"] is None and not state["synthetic_submission"]
    assert state["transcript"][-1]["text"] == "Recorded."
    assert not (tmp_path / "run").exists()


@pytest.mark.parametrize("language", ["en", "ar"])
def test_uncertain_claim_and_unreadable_evidence_remain_visible(tmp_path, monkeypatch, language):
    app, session, flow = setup(tmp_path, language=language)
    claim = flow.submitter.store.claim

    def uncertain_claim(execution):
        claim(execution)
        raise UnknownCommit("claim commitment uncertain")

    monkeypatch.setattr(flow.submitter.store, "claim", uncertain_claim)
    state = app.turn(session, "Yes, the summary is correct.")
    assert flow.review().confirmation_usable
    assert state["submission"]["status"] == "unfinished"
    assert state["submission"]["evidence"]
    assert not orders(app)
    assert flow.submitter.creation.execute_prepared.await_count == 0
    monkeypatch.setattr(
        flow.submitter.store,
        "load",
        lambda *args: (_ for _ in ()).throw(MemoryUnavailable("unreadable evidence")),
    )
    state = app.view(session)
    assert state["submission"]["status"] == "unfinished"
    assert state["submission"]["evidence"] is None
    assert state["transcript"][-1]["text"]
    assert (
        "يلزم التحقق" in state["submission"]["text"]
        if language == "ar"
        else ("Verification is needed" in state["submission"]["text"])
    )
    assert flow.review().confirmation_usable


def test_fresh_process_database_isolated_and_existing_database_never_overwritten(tmp_path):
    first = synthetic_submission(tmp_path / "first")
    second = synthetic_submission(tmp_path / "second")
    assert first[0].path != second[0].path
    with pytest.raises(FileExistsError):
        synthetic_submission(tmp_path / "first")


def test_failed_http_display_can_be_viewed_and_exported_without_resend(tmp_path, monkeypatch):
    app, session, flow = setup(tmp_path)
    original = Handler.send
    failed = False

    def fail_response(handler, status, payload, *args):
        nonlocal failed
        if handler.path == "/api/message" and flow.submission_started and not failed:
            failed = True
            raise ConnectionResetError("browser response lost after submission")
        return original(handler, status, payload, *args)

    monkeypatch.setattr(Handler, "send", fail_response)
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.app = app
    thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
    thread.start()
    try:
        with httpx.Client(
            base_url=f"http://127.0.0.1:{server.server_port}", trust_env=False
        ) as client:
            body = {"session_id": session.id, "text": "Yes", "synthetic": True}
            headers = {"X-Wasel-Token": app.csrf}
            assert client.post("/api/message", json=body, headers=headers).status_code == 500
            assert flow.review().confirmation_usable
            state = client.post("/api/view", json=body, headers=headers).json()
            number = orders(app)[0]["number"]
            assert number in state["transcript"][-1]["text"]
            assert client.post("/api/message", json=body, headers=headers).status_code == 400
            exported = client.post("/api/export", json=body, headers=headers).json()
            assert number in exported["transcript"][-1]["text"]
            assert exported["snapshot"]["submission"]["status"] == "accepted"
            assert client.post("/api/view", json=body).status_code == 403
        assert flow.submitter.creation.execute_prepared.await_count == 1
        assert len(orders(app)) == 1
    finally:
        server.shutdown()
        thread.join()
        server.server_close()

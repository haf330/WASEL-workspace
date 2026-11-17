"""Required-field collection can confirm before internal geography starts."""

import asyncio
from unittest.mock import AsyncMock

from server import App, Budget
from test_submission_host import MESSAGE, MerchantEndpoint
from workflow import background_orders, conversation, synthetic_submission


def test_confirmation_saves_then_background_processes(tmp_path):
    synthetic = synthetic_submission(tmp_path / "data")
    background = background_orders(tmp_path / "data", synthetic, None)
    background.checker.check_order = AsyncMock(wraps=background.checker.check_order)
    endpoint = MerchantEndpoint(Budget(tmp_path / "usage.sqlite3"), ["pass"] * 8)
    app = App(endpoint, synthetic=synthetic, intake_only=True, background=background)
    session = app.new_session()
    endpoint.session = session
    app.turn(session, MESSAGE)
    assert not session.address_lookups if hasattr(session, "address_lookups") else True
    assert "address_detail" not in session.snapshot()["issues"]
    app.turn(session, "That is all")
    assert conversation(session).review().summary
    app.turn(session, "Yes, confirm these details")
    assert conversation(session).confirmed_saved
    assert background.jobs()[0]["phase"] == "queued"
    background.checker.check_order.assert_not_awaited()
    assert "saved" in app.view(session)["transcript"][-2]["text"].lower() or any(
        "saved" in m["text"].lower() for m in app.view(session)["transcript"]
    )
    asyncio.run(background.run_pending())
    assert background.jobs()[0]["phase"] == "done"
    assert app.view(session)["submission"]["status"] == "accepted"
    reopened = synthetic_submission(tmp_path / "data", resume=True)
    restarted = background_orders(tmp_path / "data", reopened, None)
    asyncio.run(restarted.run_pending())
    assert restarted.jobs()[0]["phase"] == "done"


def test_shared_technical_fallback_is_bounded(tmp_path):
    from server import TechnicalFailure

    class Temporary(MerchantEndpoint):
        failed = False

        def generate(self, *args, **kwargs):
            if not self.failed:
                self.failed = True
                raise TechnicalFailure("temporary")
            return super().generate(*args, **kwargs)

    endpoint = Temporary(Budget(tmp_path / "usage.sqlite3"), ["pass"] * 8)
    app = App(endpoint, intake_only=True)
    session = app.new_session()
    endpoint.session = session
    state = app.turn(session, MESSAGE)
    assert not state["last_error"]
    assert session.model_calls_this_turn == 3
    assert not state["missing"]


def test_cli_reopens_explicit_background_directory(tmp_path, monkeypatch):
    import sys
    from types import SimpleNamespace

    import server

    class LocalServer:
        def __init__(self, *args):
            pass

        def serve_forever(self):
            pass

    monkeypatch.setattr(server, "ThreadingHTTPServer", LocalServer)
    monkeypatch.setattr(
        server.threading,
        "Thread",
        lambda **kwargs: SimpleNamespace(
            start=lambda: None, join=lambda: None, is_alive=lambda: False
        ),
    )
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "server.py",
            "--intake-only",
            "--synthetic-submission",
            "--background-directory",
            str(tmp_path / "persistent"),
            "--front-door-directory",
            str(tmp_path / "topics"),
        ],
    )
    server.main()
    # This must reopen, rather than attempting exclusive initialization again.
    server.main()


def completed_background(tmp_path, *, process=True):
    from types import SimpleNamespace

    from wasel_core.domain.geo import GeoResolution
    from wasel_core.domain.geographic_resolution import CompanyGeoSnapshot
    from wasel_core.domain.records import utc_now

    snapshot = CompanyGeoSnapshot(
        source_references=("synthetic:mapping",),
        scope_description="Synthetic inspection regression",
        coverage_complete=False,
        mapping_version="inspection-v1",
    )

    class Runtime:
        reference = SimpleNamespace(snapshot_for=lambda order: snapshot)

        def view(self):
            return {
                "mode": "live_geography_simulated_company",
                "reference_version": "inspection-v1",
            }

        async def resolve(self, request):
            return GeoResolution(
                draft_id=request.order.draft_id,
                input_fingerprint=GeoResolution.fingerprint_for(
                    request.order, country_code=request.country_context
                ),
                evaluated_at=utc_now(),
                status="unresolved",
                reasons=("missing_mapping",),
                mapping_version="inspection-v1",
            )

    runtime = Runtime()
    synthetic = synthetic_submission(tmp_path / "data")
    jobs = background_orders(tmp_path / "data", synthetic, runtime)
    endpoint = MerchantEndpoint(Budget(tmp_path / "usage.sqlite3"), ["pass"] * 8)
    app = App(endpoint, runtime, synthetic=synthetic, intake_only=True, background=jobs)
    session = app.new_session()
    endpoint.session = session
    app.turn(session, MESSAGE)
    app.turn(session, "That is all")
    app.turn(session, "Confirm")
    if process:
        asyncio.run(jobs.run_pending())
    return app, session, jobs


def test_background_creation_indicator_reads_durable_submission(tmp_path):
    app, session, jobs = completed_background(tmp_path)
    assert app.view(session)["review"]["company_creation_attempted"] is True


def test_background_geography_current_despite_added_company_context(tmp_path):
    app, session, jobs = completed_background(tmp_path)
    assert session.check_request.company_geography is None
    assert app.view(session)["geography"]["result_current"] is True


def test_background_notification_reads_completed_job(tmp_path):
    app, session, jobs = completed_background(tmp_path)
    assert jobs.jobs()[0]["phase"] == "done"
    assert app.view(session)["submission"]["report_send_status"] == "accepted"


def test_queued_confirmation_does_not_claim_geography_or_company_creation(tmp_path):
    app, session, jobs = completed_background(tmp_path, process=False)
    state = app.view(session)
    assert state["review"]["company_creation_attempted"] is False
    assert state["review"]["submission_status"] == "queued"
    assert state["geography"]["result_current"] is False
    assert state["submission"]["report_send_status"] == "pending"


def test_reopened_background_inspection_never_reexecutes_work(tmp_path):
    app, session, jobs = completed_background(tmp_path)
    synthetic = synthetic_submission(tmp_path / "data", resume=True)
    app.background = background_orders(tmp_path / "data", synthetic, app.routing_runtime)
    session.flow.submission_outcome = None
    session.flow.outcome_reports = {}
    app.background.submitter.submit = AsyncMock(side_effect=AssertionError("must not submit"))
    app.background.checker.check_order = AsyncMock(side_effect=AssertionError("must not check"))
    app.background.reviewer.messaging.send_text = AsyncMock(
        side_effect=AssertionError("must not send")
    )
    for _ in range(3):
        state = app.view(session)
        assert state["review"]["company_creation_attempted"] is True
        assert state["submission"]["report_send_status"] == "accepted"
        assert state["submission"]["report_send_evidence"]["real_delivery_verified"] is False
    app.background.submitter.submit.assert_not_awaited()
    app.background.checker.check_order.assert_not_awaited()
    app.background.reviewer.messaging.send_text.assert_not_awaited()


def test_changed_mapping_version_cannot_be_reported_current(tmp_path):
    app, session, jobs = completed_background(tmp_path)
    app.routing_runtime.view = lambda: {"reference_version": "different-version"}
    assert app.view(session)["geography"]["result_current"] is False


def test_uncertain_background_notification_does_not_become_accepted(tmp_path):
    app, session, jobs = completed_background(tmp_path)
    jobs._phase(jobs.jobs()[0], "notification_claimed")
    state = app.view(session)
    assert state["submission"]["report_send_status"] == "unconfirmed"
    assert state["review"]["company_creation_attempted"] is True


def test_background_claim_without_result_keeps_attempt_uncertain(tmp_path):
    app, session, jobs = completed_background(tmp_path, process=False)
    jobs.submitter.creation.execute_prepared = AsyncMock(side_effect=OSError("interrupted"))
    asyncio.run(jobs.run_pending())
    state = app.view(session)
    assert state["review"]["company_creation_attempted"] is None
    assert state["submission"]["status"] == "unfinished"
    assert state["submission"]["report_send_status"] == "unconfirmed"


def test_background_trace_is_order_bound_and_export_omits_provider_text(tmp_path):
    from types import SimpleNamespace

    from server import sanitize_geographic_export
    from wasel_core.domain.geo import GeoResolution
    from wasel_core.domain.geographic_resolution import CompanyGeoSnapshot
    from wasel_core.domain.records import utc_now

    snapshot = CompanyGeoSnapshot(
        source_references=("synthetic:mapping",),
        scope_description="Synthetic trace",
        coverage_complete=False,
        mapping_version="test-v1",
    )

    class TracedRuntime:
        reference = SimpleNamespace(snapshot_for=lambda order: snapshot)

        def view(self):
            return {"mode": "live_geography_simulated_company", "reference_version": "test-v1"}

        async def resolve_with_context(self, request, *, trace, diagnostics, attribution):
            trace({"kind": "started", "company_geography": {"areas": []}})
            trace(
                {
                    "kind": "evidence_result",
                    "status": "completed",
                    "reason": None,
                    "findings": [{"reference": "google:fixture", "label": "Provider summary"}],
                    "sources": [{"reference": "google:fixture", "url": "https://maps.google.com/"}],
                }
            )
            diagnostics({"model_attempts": 2})
            attribution(
                {"sources": [{"reference": "google:fixture", "url": "https://maps.google.com/"}]}
            )
            return GeoResolution(
                draft_id=request.order.draft_id,
                input_fingerprint=GeoResolution.fingerprint_for(
                    request.order, country_code=request.country_context
                ),
                evaluated_at=utc_now(),
                status="unresolved",
                reasons=("missing_mapping",),
                mapping_version="test-v1",
            ), snapshot

    runtime = TracedRuntime()
    synthetic = synthetic_submission(tmp_path / "data")
    jobs = background_orders(tmp_path / "data", synthetic, runtime)
    endpoint = MerchantEndpoint(Budget(tmp_path / "usage.sqlite3"), ["pass"] * 8)
    app = App(endpoint, runtime, synthetic=synthetic, intake_only=True, background=jobs)
    session = app.new_session()
    endpoint.session = session
    app.turn(session, MESSAGE)
    app.turn(session, "That is all")
    app.turn(session, "Confirm")
    asyncio.run(jobs.run_pending())
    state = app.view(session)
    trace = state["geography"]["trace"]
    assert trace["events"][1]["findings"][0]["label"] == "Provider summary"
    assert state["geography"]["diagnostics"]["model_attempts"] == 2
    assert jobs.geographic_trace_for("some-other-order") is None
    import copy

    result = {"snapshot": copy.deepcopy(state), "geography": copy.deepcopy(state["geography"])}
    sanitize_geographic_export(result)
    for geography in (result["snapshot"]["geography"], result["geography"]):
        event = geography["trace"]["events"][1]
        assert event["finding_count"] == 1
        assert event["finding_references"] == ["google:fixture"]
        assert "findings" not in event and "sources" not in event
    assert (
        jobs.geographic_trace_for(session.id)["events"][1]["findings"][0]["label"]
        == "Provider summary"
    )


def test_candidate_comparison_export_retains_model_explanations():
    from server import sanitize_geographic_export

    assessment = {
        "candidate_reference": "synthetic:area",
        "assessment": "supports",
        "explanation": "Provider summary",
        "evidence_references": ["google:fixture"],
    }
    events = [
        {"kind": "candidate_comparison", "assessments": [assessment.copy()]},
        {"kind": "model_action", "action": {"candidate_assessments": [assessment.copy()]}},
    ]
    result = {"snapshot": {"geography": {"trace": {"events": events}}}, "geography": None}
    sanitize_geographic_export(result)
    assert events[0]["assessments"][0]["explanation"] == "Provider summary"
    assert events[1]["action"]["candidate_assessments"][0]["explanation"] == "Provider summary"
    assert events[0]["assessments"][0]["evidence_references"] == ["google:fixture"]

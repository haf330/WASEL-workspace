"""Local experimental conversation server. No transcript or key logging/storage."""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import secrets
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from uuid import uuid4

from core import ROOT, Intake

# isort: split

from pickup import PlaygroundPickup, live_factory, unavailable_view
from pydantic import ValidationError
from wasel_core.domain.submission import SubmissionOutcome
from wasel_core.conversation.topics import BurstTimings
from wasel_core.intake.replies import submission_reply
from wasel_runtime.geography.settings import load_credentials_file
from wasel_runtime.geography.usage import UsageLedger
from wasel_runtime.intake_geography import IntakeGeography, IntakeGeographySettings

# CR-4b step 2: the order turn and its model client live in the application now; these names
# are re-exported for this page and its tests. `Budget` is the application's usage record.
from wasel_runtime.intake_turn import (  # noqa: F401
    BACKUP_MODEL,
    BACKUP_PROVIDER,
    CALL_RESERVATION,
    GEOGRAPHIC_CALLS_PER_TURN,
    INPUT_PRICE,
    MAX_CALL_SECONDS,
    MAX_CONTEXT_BYTES,
    MAX_TOKENS,
    MODEL,
    OUTPUT_PRICE,
    PROVIDER,
    REVIEW_PROMPT,
    Endpoint,
    IntakeUsage,
    TechnicalFailure,
    conversational_state,
    locating_fingerprint,
    run_turn,
    shared_context,
)
from wasel_runtime.intake_turn import IntakeUsage as Budget
from workflow import conversation, synthetic_submission


def sanitize_geographic_export(result):
    """Keep safe trace metadata, without archiving provider finding content."""
    for geography in (result["snapshot"].get("geography"), result.get("geography")):
        trace = geography.get("trace") if geography else None
        if trace:
            for event in trace.get("events", []):
                if event.get("kind") == "evidence_result":
                    findings = event.pop("findings", [])
                    event["finding_count"] = len(findings)
                    event["finding_references"] = [finding.get("reference") for finding in findings]
                    event.pop("sources", None)


HERE = Path(__file__).resolve().parent
PROMPT = (ROOT / "WASEL/src/wasel_core/intake/instructions.md").read_text(encoding="utf-8")


class App:
    def __init__(
        self,
        endpoint,
        routing_runtime=None,
        *,
        synthetic=None,
        intake_only=False,
        background=None,
        pickup=None,
    ):
        self.endpoint = endpoint
        self.pickup = pickup
        self.routing_runtime = routing_runtime
        self.synthetic = synthetic
        self.intake_only = intake_only
        self.background = background
        self.endpoint.intake_only = intake_only
        self.sessions = {}
        self.lock = threading.Lock()
        self.csrf = secrets.token_urlsafe(24)

    def new_session(self):
        session = Intake(
            geography_context=(
                self.routing_runtime.reference.snapshot_for
                if self.routing_runtime and not self.intake_only
                else None
            )
        )
        session.defer_geography = self.intake_only
        session.background = self.background
        session.routing_runtime = self.routing_runtime
        session.synthetic_submission = self.synthetic
        self.sessions[session.id] = session
        return session

    def view(self, session):
        flow = conversation(session)
        state = flow.snapshot()
        state["background"] = self.background.jobs() if self.background else None
        if flow.confirmed_saved:
            state["transcript"] = [
                *state["transcript"],
                {
                    "id": "wasel-saved",
                    "role": "agent",
                    "text": "تم حفظ الطلب. سنبلغك بنتيجة المعالجة."
                    if getattr(session, "submission_language", "en") == "ar"
                    else "Your order is saved. We will notify you when processing is complete.",
                },
            ]
        state["synthetic_submission"] = self.synthetic is not None
        state["pickup"] = (
            self.pickup.view(session)
            if self.pickup
            else unavailable_view("Pickup needs synthetic submission (--synthetic-submission).")
        )
        state["submission"] = self.submission_view(session)
        if self.background and flow.confirmed_saved:
            submission = state["submission"]
            execution = (submission.get("evidence") or {}).get("execution")
            # A durable claim without a result does not prove an external call started.
            state["review"]["company_creation_attempted"] = (
                True if execution and execution.get("result") else None if execution else False
            )
            state["review"]["submission_status"] = submission["status"]
        if state["submission"]:
            # Derive visible text from retained evidence, even after a failed display.
            # This is local projection only: no messaging send, creation or reconciliation.
            state["transcript"] = [
                *state["transcript"],
                {
                    "id": "submission-outcome",
                    "role": "agent",
                    "text": "SYNTHETIC COMPANY · " + state["submission"]["text"],
                },
            ]
        review = flow.review()
        current_geography = bool(
            state["status"] == "ready_for_checking"
            and session.check_request
            and review
            and review.checks
            and review.checks.matches_request(session.check_request)
        )
        if self.background and flow.confirmed_saved and self.routing_runtime:
            # Background processing adds mapping context, but must retain the exact
            # confirmed business inputs. Compare those separately from that enrichment.
            request = session.check_request
            current_geography = bool(
                request
                and review
                and review.checks
                and review.request.order == request.order
                and review.request.account_context == request.account_context
                and review.request.country_context == request.country_context
                and review.request.company_geography is not None
                and review.request.company_geography.mapping_version
                == self.routing_runtime.view().get("reference_version")
                and review.checks.matches_request(review.request)
            )
        background_trace = (
            self.background.geographic_trace_for(session.id)
            if self.background and hasattr(self.background, "geographic_trace_for")
            else None
        )
        return state | {
            "budget": self.endpoint.budget.view(),
            "model": self.endpoint.model,
            "provider": self.endpoint.provider,
            "live": self.endpoint.enabled and bool(self.endpoint.key),
            "prompt": (ROOT / "WASEL/src/wasel_core/intake/collection_instructions.md").read_text()
            if self.intake_only
            else PROMPT,
            "prompt_version": "optional-weight-parcel-service-v3"
            if self.intake_only
            else "single-order-intake-v4-parcel-service",
            "limits": {
                "model_calls_per_turn": 6,
                "geographic_model_calls_per_turn": GEOGRAPHIC_CALLS_PER_TURN,
                "model_seconds_per_call": MAX_CALL_SECONDS,
                "context_bytes": MAX_CONTEXT_BYTES,
            },
            "semantic_models": {
                "primary": self.endpoint.model,
                "primary_route": self.endpoint.provider,
                "backup": self.endpoint.backup_model,
                "backup_route": self.endpoint.backup_provider,
            },
            "semantic_model_calls": getattr(session, "semantic_calls", []),
            "review_prompt": REVIEW_PROMPT,
            "review_prompt_version": "semantic-review-v2-parcel-service",
            "simulated_integrations": True,
            "simulated_company": True,
            "geography": (
                self.routing_runtime.view()
                | {
                    "result_current": current_geography,
                    "trace": background_trace,
                    "sources": (
                        (background_trace or {}).get("sources", [])
                        or getattr(session, "geographic_attribution", {}).get("sources", [])
                        if current_geography
                        else []
                    ),
                    "diagnostics": (
                        (background_trace or {}).get("diagnostics")
                        or getattr(session, "geographic_diagnostics", None)
                        if current_geography
                        else None
                    ),
                }
                if self.routing_runtime
                else {"mode": "supplied_geography_simulated_company"}
            ),
            "model_calls_this_turn": getattr(session, "model_calls_this_turn", 0),
            "address_lookups": getattr(session, "address_lookups", []),
            "model_output_normalizations": getattr(session, "model_normalizations", []),
            "address_assessment_run": {
                "diagnostics": getattr(session, "address_assessment_diagnostics", None)
                if state.get("address_assessment")
                else None,
                "sources": getattr(session, "address_assessment_sources", [])
                if state.get("address_assessment")
                else [],
            },
        }

    def submission_view(self, session):
        flow = conversation(session)
        if self.background and flow.confirmed_saved:
            execution = self.background.submitter.store.load(flow.key)
            if execution:
                flow.submission_outcome = SubmissionOutcome(execution=execution)
            else:
                job = next((j for j in self.background.jobs() if j["id"] == session.id), None)
                blocked = job is not None and job["phase"] == "blocked"
                return {
                    "status": "blocked" if blocked else "queued",
                    "text": "Saved in WASEL; background processing needs review."
                    if blocked
                    else "Saved in WASEL; background processing is pending.",
                    "report_send_status": "pending",
                    "intake_closed": True,
                }
        elif not flow.submission_started:
            return None
        outcome = flow.submission_outcome
        if outcome is None and flow.key:
            # Only inspect this process's attempted submission; never resume dispatch.
            try:
                execution = flow.submitter.store.load(flow.key)
                if execution:
                    outcome = SubmissionOutcome(execution=execution)
            except Exception:
                pass  # Unreadable storage cannot establish noncreation.
        language = getattr(session, "submission_language", "en")
        text = (
            submission_reply(outcome, language=language)
            if outcome
            else (
                "تعذّر التحقق من نتيجة الطلب بعد. يلزم التحقق؛ لم تتم إعادة الإرسال."
                if language == "ar"
                else "The order outcome could not be verified yet. Verification is needed; no resend was attempted."
            )
        )
        send = flow.outcome_reports.get(outcome.fingerprint()) if outcome else None
        report_status = send.status.value if send else "unconfirmed"
        report_evidence = {"source": "conversation_send_result" if send else "not_recorded"}
        if self.background and flow.confirmed_saved:
            job = next((j for j in self.background.jobs() if j["id"] == session.id), None)
            if job:
                # done is committed only after a matching accepted recording-send result.
                # This survives process restart but is not an actual channel delivery receipt.
                report_status = (
                    "accepted"
                    if job["phase"] == "done"
                    else (
                        "pending"
                        if job["phase"] in ("queued", "ready", "submitted")
                        else "unconfirmed"
                    )
                )
                report_evidence = {
                    "source": "background_job_phase",
                    "phase": job["phase"],
                    "real_delivery_verified": False,
                }
        return {
            "status": outcome.status if outcome else "unfinished",
            "text": text,
            "evidence": outcome.model_dump(mode="json") if outcome else None,
            "report_send_status": report_status,
            "report_send_evidence": report_evidence,
            "intake_closed": True,
        }

    def turn(self, session, text, earlier=()):
        """The application's order turn (CR-4b step 2), then this page's view."""
        return run_turn(self, session, text, earlier)

    def conversation(self, session):
        return conversation(session)

    def simulate_check(self, session, mode):
        flow = conversation(session)
        if flow.submission_started:
            raise ValueError("Submission has started. Use New conversation for another order.")
        state = session.snapshot()
        if state["status"] != "ready_for_checking" or not session.check_request:
            raise ValueError("Resolve intake issues and finish entry before supplied checking.")
        session.company.mode = mode
        if flow.key:
            review = asyncio.run(
                flow.reviewer.recheck(flow.key, flow.checker, request=session.check_request)
            )
            result = review.checks
        else:
            result = asyncio.run(flow.checker.check_order(session.check_request))
        return {
            "simulated": True,
            "source": (
                "actual geographic evaluation; supplied simulated company checks"
                if self.routing_runtime
                else "locally supplied results; no geographic/company network call"
            ),
            "intake_revision": session.revision,
            "matches_request": result.matches_request(session.check_request),
            "blocks_submission": result.blocks_submission,
            "needs_operations_review": result.needs_operations_review,
            "result": result.model_dump(mode="json"),
            "state": self.view(session),
        }


def front_door_action(server, path, body):
    """CR-4a page actions; the host is created on first use."""
    host = getattr(server, "front_door", None)
    if host is None:
        from front_door_host import FrontDoorHost

        directory = getattr(server, "front_door_directory", None) or (
            ROOT / "scratch/front-door-playground" / time.strftime("%Y%m%dT%H%M%S")
        )
        host = server.front_door = FrontDoorHost(server.app, directory)
    action = path.removeprefix("/api/fd/")
    if action == "message" and host.door.bursts is not None:
        # MB1: a held message never waits behind a running turn.
        return host.message(str(body.get("text", ""))[:6000], body.get("reply_to"))
    with host.lock:
        if action == "view":
            return host.view()
        if action == "message":
            return host.message(str(body.get("text", ""))[:6000], body.get("reply_to"))
        if action == "menu":
            return host.menu(body.get("kind"))
        if action == "tap":
            return host.tap(str(body.get("choice", "")), str(body.get("title", "")))
        if action == "coordination-asks":
            return host.coordination_asks()
        if action == "advance":
            return host.advance(body.get("hours", 0))
        if action == "settle":
            return host.settle()
        raise ValueError("Unknown front-door action.")


class Handler(BaseHTTPRequestHandler):
    server_version = "WASELIntakeExperiment"

    def log_message(self, *_):
        pass

    @property
    def app(self):
        return self.server.app

    def send(self, status, payload, content_type="application/json; charset=utf-8"):
        body = (
            payload.encode()
            if isinstance(payload, str)
            else json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode()
        )
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; img-src 'self' data:; frame-ancestors 'none'",
        )
        self.end_headers()
        self.wfile.write(body)

    def valid_host(self):
        return self.headers.get("Host") in (
            f"127.0.0.1:{self.server.server_port}",
            f"localhost:{self.server.server_port}",
        )

    def do_GET(self):
        if not self.valid_host():
            return self.send(403, {"error": "Local host only."})
        if self.path == "/":
            return self.send(
                200, (HERE / "index.html").read_text(encoding="utf-8"), "text/html; charset=utf-8"
            )
        if self.path == "/front-door":
            return self.send(
                200,
                (HERE / "front_door.html").read_text(encoding="utf-8"),
                "text/html; charset=utf-8",
            )
        if self.path == "/api/config":
            return self.send(
                200,
                {
                    "csrf": self.app.csrf,
                    "model": self.app.endpoint.model,
                    "provider": self.app.endpoint.provider,
                    "live": self.app.endpoint.enabled and bool(self.app.endpoint.key),
                    "budget": self.app.endpoint.budget.view(),
                },
            )
        return self.send(404, {"error": "Not found."})

    def do_POST(self):
        if not self.valid_host() or self.headers.get("X-Wasel-Token") != self.app.csrf:
            return self.send(403, {"error": "Local session authorization required."})
        origin = self.headers.get("Origin")
        if origin and origin not in (
            f"http://127.0.0.1:{self.server.server_port}",
            f"http://localhost:{self.server.server_port}",
        ):
            return self.send(403, {"error": "Same-origin requests only."})
        if not self.app.lock.acquire(blocking=False):
            return self.send(409, {"error": "Another turn is running. Wait for it to finish."})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if size <= 0 or size > 12000:
                raise ValueError("Request size is invalid.")
            body = json.loads(self.rfile.read(size))
            if self.path == "/api/new":
                old = body.get("session_id")
                if old:
                    self.app.sessions.pop(old, None)
                session = self.app.new_session()
                return self.send(200, self.app.view(session))
            if self.path.startswith("/api/fd/"):
                return self.send(200, front_door_action(self.server, self.path, body))
            session = self.app.sessions.get(body.get("session_id"))
            if not session:
                raise ValueError("Conversation is not active. Start a new one.")
            if self.path == "/api/view":
                return self.send(200, self.app.view(session))
            if self.path == "/api/message":
                text = body.get("text")
                if not isinstance(text, str) or not text.strip():
                    raise ValueError("Enter a merchant message.")
                if body.get("synthetic") is not True:
                    raise ValueError(
                        "Use invented data only and acknowledge the test-data checkbox."
                    )
                return self.send(200, self.app.turn(session, text.strip()))
            if self.path == "/api/export":
                visible = self.app.view(session)
                result = session.export() | {
                    "snapshot": visible,
                    "transcript": visible["transcript"],
                    "synthetic": True,
                    "simulated_integrations": True,
                    "simulated_company": True,
                    "geography": self.app.view(session)["geography"],
                    "address_assessment_run": self.app.view(session)["address_assessment_run"],
                    "address_lookups": self.app.view(session)["address_lookups"],
                    "customer_data": "invented_only",
                    "origin": "owner_interactive_session",
                }
                sanitize_geographic_export(result)
                result["budget"] = self.app.endpoint.budget.view()
                result["model"] = self.app.endpoint.model
                result["provider"] = self.app.endpoint.provider
                result["semantic_models"] = self.app.view(session)["semantic_models"]
                result["review_prompt"] = REVIEW_PROMPT
                result["semantic_model_calls"] = getattr(session, "semantic_calls", [])
                result["prompt"] = visible["prompt"]
                result["prompt_version"] = visible["prompt_version"]
                result["review_prompt_version"] = "semantic-review-v1"
                return self.send(200, result)
            if self.path.startswith("/api/pickup/"):
                if not self.app.pickup:
                    raise ValueError("Pickup is unavailable in this mode.")
                pickup, action = self.app.pickup, self.path.removeprefix("/api/pickup/")
                if action == "start":
                    pickup.start(session)
                elif action == "message":
                    text = body.get("text")
                    if not isinstance(text, str) or not text.strip():
                        raise ValueError("Enter a merchant message.")
                    if body.get("synthetic") is not True:
                        raise ValueError("Use invented data only.")
                    pickup.receive(session, text.strip())
                elif action == "leave":
                    pickup.leave(session)
                elif action == "website-order":
                    pickup.add_website_order()
                elif action == "collect":
                    pickup.mark_collected(body.get("number"))
                else:
                    return self.send(404, {"error": "Not found."})
                return self.send(200, self.app.view(session))
            if self.path == "/api/check":
                mode = body.get("mode", "normal")
                if mode not in ("normal", "blocking"):
                    raise ValueError("Unknown supplied-check scenario.")
                return self.send(200, self.app.simulate_check(session, mode))
            return self.send(404, {"error": "Not found."})
        except (ValueError, ValidationError, TypeError, KeyError):
            return self.send(
                400,
                {
                    "error": "Request could not be processed. Check the active conversation and request details."
                },
            )
        except Exception:
            return self.send(
                500,
                {
                    "error": "Local harness error. No retry was made; inspect current state before continuing."
                },
            )
        finally:
            self.app.lock.release()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--intake-only",
        action="store_true",
        help="Collect required fields without geographic questions or calls.",
    )
    parser.add_argument(
        "--background-directory",
        type=Path,
        help="Explicit synthetic durable background directory; requires --intake-only and --synthetic-submission.",
    )
    parser.add_argument("--port", type=int, default=8766)
    parser.add_argument(
        "--synthetic-submission",
        action="store_true",
        help="Opt in to local synthetic company creation after confirmation; never real delivery.",
    )
    parser.add_argument(
        "--live",
        action="store_true",
        help="Allow paid model calls with recorded intake usage; no spending limit.",
    )
    parser.add_argument(
        "--usage-ledger",
        type=Path,
        default=ROOT / "WASEL" / "data" / "intake-usage.sqlite3",
        help="Application reservation ledger for intake calls (no spending limit).",
    )
    parser.add_argument(
        "--init-usage-ledger",
        action="store_true",
        help="Explicitly create a new unlimited intake ledger; refuses an existing file.",
    )
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--provider", default=PROVIDER)
    parser.add_argument("--backup-model", default=BACKUP_MODEL)
    parser.add_argument("--backup-provider", default=BACKUP_PROVIDER)
    parser.add_argument("--credentials-file", type=Path, default=ROOT / "WASEL" / ".env")
    parser.add_argument(
        "--bursts",
        action="store_true",
        help="Front door holds text and handles each burst together (7 s wait, 30 s longest).",
    )
    parser.add_argument(
        "--front-door-directory",
        type=Path,
        help="Where the /front-door page keeps its topic memory (default under scratch/).",
    )
    parser.add_argument(
        "--upgrade-front-door",
        action="store_true",
        help="Explicitly upgrade the selected front-door database to the current schema.",
    )
    parser.add_argument(
        "--routing-settings",
        type=Path,
        help="Explicit approved local reference/geographic settings; requires --live.",
    )
    args = parser.parse_args()
    if args.intake_only and not args.background_directory:
        parser.error("--intake-only requires --background-directory and --synthetic-submission")
    if args.background_directory and not (args.intake_only and args.synthetic_submission):
        parser.error("--background-directory requires --intake-only --synthetic-submission")
    if args.routing_settings and not args.live:
        parser.error("--routing-settings requires --live; no geographic fallback is supplied")
    # Parse only the one known key, without executing a shell or printing values.
    key = os.environ.get("OPENROUTER_API_KEY", "")
    if not key and args.credentials_file.is_file():
        for line in args.credentials_file.read_text(encoding="utf-8").splitlines():
            name, sep, value = line.partition("=")
            if sep and name.strip() == "OPENROUTER_API_KEY":
                key = value.strip().strip("\"'")
    if args.init_usage_ledger:
        UsageLedger.initialize(args.usage_ledger, None)
    ledger = UsageLedger(args.usage_ledger, None) if args.live or args.init_usage_ledger else None
    budget = Budget(ROOT / "scratch" / "intake-playground" / "usage.sqlite3", ledger)
    endpoint = Endpoint(
        key,
        budget,
        args.live,
        model=args.model,
        provider=args.provider,
        backup_model=args.backup_model,
        backup_provider=args.backup_provider,
    )
    if args.live:
        if not key:
            raise SystemExit("OpenRouter key missing. No key was printed or sent to the browser.")
        endpoint.verify()
    routing_runtime = None
    if args.routing_settings:
        if args.credentials_file.is_file():
            load_credentials_file(args.credentials_file)
        routing_runtime = IntakeGeography(IntakeGeographySettings.load(args.routing_settings))
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    synthetic = (
        synthetic_submission(
            args.background_directory
            or ROOT / "scratch/intake-playground/submissions" / uuid4().hex,
            resume=bool(args.background_directory),
        )
        if args.synthetic_submission
        else None
    )
    background = None
    if args.background_directory:
        from workflow import background_orders

        background = background_orders(args.background_directory, synthetic, routing_runtime)
    pickup = None
    if synthetic:
        factory, unavailable = None, None
        if args.live:
            if args.credentials_file.is_file():
                load_credentials_file(args.credentials_file)
            factory = live_factory()
            try:
                # Fail at startup, not on the first click, if settings or ledger are unusable.
                factory(None, None)
            except (OSError, ValueError) as error:
                factory, unavailable = None, f"Pickup model unavailable: {error}"
                print(unavailable, flush=True)
        pickup = PlaygroundPickup(synthetic, factory, unavailable=unavailable)
    server.app = App(
        endpoint,
        routing_runtime,
        synthetic=synthetic,
        intake_only=args.intake_only,
        background=background,
        pickup=pickup,
    )
    server.front_door_directory = args.front_door_directory
    from front_door_host import FrontDoorHost

    server.front_door = FrontDoorHost(
        server.app,
        args.front_door_directory or ROOT / "scratch/front-door-playground" / uuid4().hex,
        upgrade=args.upgrade_front_door,
        bursts=BurstTimings() if args.bursts else None,
    )
    server.front_door.runtime.start_timer()
    if background:
        server.front_door.attach_results(background, synthetic)

        def process():
            while True:
                asyncio.run(background.run_pending())
                time.sleep(1)

        threading.Thread(target=process, daemon=True).start()
    if synthetic:
        print(
            "SYNTHETIC SUBMISSION enabled: local simulator only; no real company or WhatsApp.",
            flush=True,
        )
    print(f"WASEL intake experiment: http://127.0.0.1:{args.port}", flush=True)
    print(
        "Live model and geographic resolver enabled; company checks remain simulated."
        if routing_runtime
        else "Live model enabled; geography/company supplied only."
        if args.live
        else "Offline UI only; live model disabled.",
        flush=True,
    )
    try:
        server.serve_forever()
    finally:
        server.front_door.runtime.close()


if __name__ == "__main__":
    main()

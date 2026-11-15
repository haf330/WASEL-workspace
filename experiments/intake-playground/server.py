"""Local experimental conversation server. No transcript or key logging/storage."""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import os
import secrets
import sqlite3
import threading
import time
from decimal import Decimal
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from uuid import uuid4

from core import ROOT, TOOL, Intake, Proposal

# isort: split

import httpx
from pydantic import ValidationError
from wasel_core.domain.submission import SubmissionOutcome
from wasel_core.geography.execution import LimitReached
from wasel_core.intake.replies import submission_reply
from wasel_core.intake.semantic import AuditReport, ReviewUnavailable, audit_schema
from wasel_core.intake.tools import LOOKUP_TOOL, AddressLookup, decode_proposal
from wasel_runtime.geography.settings import load_credentials_file
from wasel_runtime.intake_geography import IntakeGeography, IntakeGeographySettings

from pickup import PlaygroundPickup, live_factory, unavailable_view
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
MODEL = "openai/gpt-6-luna"
PROVIDER = "azure"
BACKUP_MODEL = "openai/gpt-6-luna"
BACKUP_PROVIDER = "azure"
REVIEW_PROMPT = (ROOT / "WASEL/src/wasel_core/intake/semantic_instructions.md").read_text(
    encoding="utf-8"
)
INPUT_PRICE = Decimal("0.75")
OUTPUT_PRICE = Decimal("3.75")
MAX_TOKENS = 2400
MAX_CONTEXT_BYTES = 48000
GEOGRAPHIC_CALLS_PER_TURN = 12
MAX_CALL_SECONDS = 35
CALL_RESERVATION = Decimal("0.06")
LIMIT = Decimal("2")
PROMPT = (ROOT / "WASEL/src/wasel_core/intake/instructions.md").read_text(encoding="utf-8")


def shared_context(value):
    """Losslessly factor repeated audit structures; retain every source/history entry."""
    counts, keys = {}, set()

    def key(item):
        return json.dumps(item, ensure_ascii=False, sort_keys=True, separators=(",", ":"))

    def collect(item):
        if isinstance(item, (dict, list)):
            encoded = key(item)
            if len(encoded.encode()) >= 200:
                counts[encoded] = counts.get(encoded, 0) + 1
            if isinstance(item, dict):
                keys.update(item)
                children = item.values()
            else:
                children = item
            for child in children:
                collect(child)

    collect(value)
    marker = "$shared_context"
    while marker in keys:
        marker += "_"
    references, table = {}, {}

    def encode(item):
        if not isinstance(item, (dict, list)):
            return item
        encoded = key(item)
        if counts.get(encoded, 0) > 1:
            if encoded in references:
                return {marker: references[encoded]}
            reference = "value-" + str(len(references) + 1)
            references[encoded] = reference
            table[reference] = children(item)
            return {marker: reference}
        return children(item)

    def children(item):
        if isinstance(item, dict):
            return {name: encode(child) for name, child in item.items()}
        return [encode(child) for child in item]

    encoded = encode(value)
    return {
        "encoding": "Lossless shared values. Expand each single-key reference object using shared_values. Every source and history entry is retained; references are storage aliases, not new evidence.",
        "reference_key": marker,
        "shared_values": table,
        "request": encoded,
    }


def conversational_state(state):
    """Expose current workflow decisions; full audit history stays with the reviewer."""
    value = {
        k: v
        for k, v in state.items()
        if k not in ("transcript", "trace", "canonical_order", "check_request")
    }
    if "semantic_review" in value:
        review = value["semantic_review"]
        attempts = review.get("attempts", [])
        outstanding = set(review.get("outstanding_fields", []))
        value["semantic_review"] = {k: v for k, v in review.items() if k != "attempts"} | {
            "latest_attempt": attempts[-1] if attempts else None,
            "outstanding_evidence": [
                field
                for attempt in attempts
                for field in (attempt.get("report") or {}).get("fields", [])
                if field["field"] in outstanding and field["verdict"] != "supported"
            ],
        }
    return value


def locating_fingerprint(state):
    """Identify address clues only; unrelated order changes cannot trigger a repeat search."""
    details = state["details"]
    clues = {
        name: details.get(name) for name in ("original_address", "clarified_address", "map_link")
    }
    observations = []
    for item in state.get("address_observations", []):
        clue = {name: item[name] for name in ("excerpt", "question_options") if name in item}
        if clue and clue not in observations:
            observations.append(clue)
    clues["observations"] = observations
    if not any(clues.values()):
        return None
    clues["country"] = state["defaults"].get("delivery_country")
    return hashlib.sha256(json.dumps(clues, sort_keys=True).encode()).hexdigest()


class Budget:
    def __init__(self, path):
        self.path = path
        path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(path) as db:
            db.execute(
                "CREATE TABLE IF NOT EXISTS budget(id INTEGER PRIMARY KEY, ceiling TEXT, reserved TEXT, reported TEXT, calls INTEGER, unknown INTEGER)"
            )
            db.execute("INSERT OR IGNORE INTO budget VALUES(1,'2','0','0',0,0)")
            db.execute(
                "CREATE TABLE IF NOT EXISTS attempts(id INTEGER PRIMARY KEY, status TEXT, model TEXT, provider TEXT, reported TEXT, prompt_tokens INTEGER, completion_tokens INTEGER)"
            )
            rows = db.execute("SELECT reported FROM attempts").fetchall()
            if rows:
                # Reconcile only known provider-reported usage; unknown requests keep their full hold.
                committed = sum(
                    (Decimal(row[0]) if row[0] is not None else CALL_RESERVATION for row in rows),
                    Decimal("0"),
                )
                db.execute("UPDATE budget SET reserved=? WHERE id=1", (str(committed),))
            if db.execute("SELECT ceiling FROM budget WHERE id=1").fetchone()[0] != "2":
                raise ValueError("Intake budget limit mismatch; refusing to reset it.")

    def view(self):
        with sqlite3.connect(self.path) as db:
            ceiling, reserved, reported, calls, unknown = db.execute(
                "SELECT ceiling,reserved,reported,calls,unknown FROM budget WHERE id=1"
            ).fetchone()
        return {
            "ceiling_usd": ceiling,
            "reserved_usd": reserved,
            "reported_usd": reported,
            "remaining_reservation_usd": str(Decimal(ceiling) - Decimal(reserved)),
            "calls": calls,
            "unknown_cost_calls": unknown,
            "per_call_reservation_usd": str(CALL_RESERVATION),
        }

    def reserve(self, model=MODEL, provider=PROVIDER):
        with sqlite3.connect(self.path) as db:
            db.execute("BEGIN IMMEDIATE")
            ceiling, reserved = map(
                Decimal, db.execute("SELECT ceiling,reserved FROM budget WHERE id=1").fetchone()
            )
            if reserved + CALL_RESERVATION > ceiling:
                raise ValueError(
                    "Intake budget exhausted. No call was made. Export your case; the budget is not reset by New conversation."
                )
            db.execute(
                "UPDATE budget SET reserved=?, calls=calls+1, unknown=unknown+1 WHERE id=1",
                (str(reserved + CALL_RESERVATION),),
            )
            cursor = db.execute(
                "INSERT INTO attempts(status,model,provider) VALUES('reserved',?,?)",
                (model, provider),
            )
            return cursor.lastrowid

    def finish(self, attempt, reply):
        usage = reply.get("usage") or {}
        cost = usage.get("cost")
        amount = Decimal(str(cost)) if cost is not None else None
        if amount is not None and (not amount.is_finite() or amount < 0):
            raise ValueError("Invalid usage cost returned by model provider.")
        with sqlite3.connect(self.path) as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT status FROM attempts WHERE id=?", (attempt,)).fetchone()
            if row is None or row[0] != "reserved":
                raise ValueError("Budget attempt is missing or already settled.")
            total = Decimal(db.execute("SELECT reported FROM budget WHERE id=1").fetchone()[0])
            if amount is not None:
                reserved = Decimal(
                    db.execute("SELECT reserved FROM budget WHERE id=1").fetchone()[0]
                )
                db.execute(
                    "UPDATE budget SET reported=?,reserved=?,unknown=unknown-1 WHERE id=1",
                    (str(total + amount), str(reserved - CALL_RESERVATION + amount)),
                )
            db.execute(
                "UPDATE attempts SET status='returned',reported=?,prompt_tokens=?,completion_tokens=? WHERE id=?",
                (
                    str(amount) if amount is not None else None,
                    usage.get("prompt_tokens"),
                    usage.get("completion_tokens"),
                    attempt,
                ),
            )


class TechnicalFailure(ValueError):
    """Unusable remote review attempt; local guard failures are different."""


class Endpoint:
    def __init__(
        self,
        key,
        budget,
        enabled,
        *,
        model=MODEL,
        provider=PROVIDER,
        backup_model=BACKUP_MODEL,
        backup_provider=BACKUP_PROVIDER,
    ):
        self.key = key
        self.budget = budget
        self.enabled = enabled
        self.model, self.provider = model, provider
        self.backup_model, self.backup_provider = backup_model, backup_provider
        self.verified_at = {}
        self.route_names = {}
        self.token_parameters = {}
        self.reasoning_mandatory = {}

    def verify(self, model=None, provider=None, *, audit=False):
        model, provider = model or self.model, provider or self.provider
        # Public metadata request only. No generation and no geographic API.
        with httpx.Client(timeout=15, trust_env=False, follow_redirects=False) as client:
            response = client.get(f"https://openrouter.ai/api/v1/models/{model}/endpoints")
            response.raise_for_status()
            endpoints = response.json()["data"]["endpoints"]
        matches = [e for e in endpoints if e.get("tag") == provider and e.get("status") == 0]
        if not matches:
            raise TechnicalFailure("Selected endpoint is unavailable.")
        if len(matches) != 1:
            raise ValueError("Selected endpoint metadata is ambiguous.")
        endpoint = matches[0]
        required = {"response_format", "structured_outputs"} if audit else {"tools", "tool_choice"}
        supported = set(endpoint["supported_parameters"])
        token_parameter = next(
            (name for name in ("max_tokens", "max_completion_tokens") if name in supported), None
        )
        if token_parameter is None:
            raise ValueError("Selected route lacks a supported output-token bound.")
        if not required <= supported:
            raise ValueError("Selected endpoint does not advertise required tools support.")
        if (
            Decimal(endpoint["pricing"]["prompt"]) * 1_000_000 > INPUT_PRICE
            or Decimal(endpoint["pricing"]["completion"]) * 1_000_000 > OUTPUT_PRICE
        ):
            raise ValueError("Endpoint price exceeds configured ceiling; no model calls allowed.")
        with httpx.Client(timeout=15, trust_env=False, follow_redirects=False) as client:
            response = client.get("https://openrouter.ai/api/v1/endpoints/zdr")
            response.raise_for_status()
            eligible = response.json()["data"]
        if not any(e.get("model_id") == model and e.get("tag") == provider for e in eligible):
            raise ValueError(
                "Selected route is not listed for zero-data-retention; no call allowed."
            )
        with httpx.Client(timeout=15, trust_env=False, follow_redirects=False) as client:
            response = client.get("https://openrouter.ai/api/v1/models")
            response.raise_for_status()
            metadata = next((m for m in response.json()["data"] if m["id"] == model), None)
        if metadata is None:
            raise ValueError("Selected model metadata missing; no inference allowed.")
        self.reasoning_mandatory[model] = bool((metadata.get("reasoning") or {}).get("mandatory"))
        self.route_names[(model, provider)] = endpoint["provider_name"]
        self.token_parameters[(model, provider)] = token_parameter
        self.verified_at[(model, provider, audit)] = time.time()

    def generate(
        self,
        messages,
        *,
        proposal,
        timeout,
        audit=False,
        backup=False,
        lookup=False,
        force_lookup=False,
    ):
        if not self.enabled or not self.key:
            raise ValueError(
                "Live model is disabled or credentials are missing. Restart with --live and an ignored credentials file."
            )
        model = self.backup_model if backup else self.model
        provider = self.backup_provider if backup else self.provider
        verified = self.verified_at.get((model, provider, audit), 0)
        if time.time() - verified > 3600:
            try:
                self.verify(model, provider, audit=audit)
            except httpx.HTTPError as error:
                raise TechnicalFailure("Endpoint metadata service unavailable") from error
        # Repeating identical pricing metadata does not reset/reserve any usage.
        body = {
            "model": model,
            "messages": messages,
            "provider": {
                "only": [provider],
                "allow_fallbacks": False,
                "require_parameters": True,
                "data_collection": "deny",
                "zdr": True,
            },
            "max_tokens": MAX_TOKENS,
            "tools": [LOOKUP_TOOL] if force_lookup else [TOOL, LOOKUP_TOOL] if lookup else [TOOL],
            "tool_choice": {"type": "function", "function": {"name": "lookup_address"}}
            if force_lookup
            else "required"
            if lookup
            else (
                {"type": "function", "function": {"name": "propose_order_changes"}}
                if proposal
                else "none"
            ),
        }
        if getattr(self, "intake_only", False) and proposal:
            import copy

            tool = copy.deepcopy(TOOL)
            fields = tool["function"]["parameters"]["properties"]
            for name in list(fields):
                if name.startswith("address_") or name.startswith("place_"):
                    fields.pop(name)
            tool["function"]["parameters"]["required"] = [
                name
                for name in tool["function"]["parameters"].get("required", [])
                if name in fields
            ]
            body["tools"] = [tool]
        token_parameter = self.token_parameters.get((model, provider), "max_tokens")
        if token_parameter != "max_tokens":
            body[token_parameter] = body.pop("max_tokens")
        if proposal and model == "openai/gpt-6-luna":
            # Luna Chat Completions function calling requires reasoning none.
            body["reasoning"] = {"effort": "none"}
        if not proposal and not audit:
            body.pop("tools")
            body.pop("tool_choice")
            body["messages"] = [dict(item) for item in messages]
            body["messages"][0]["content"] += (
                "\nThis is the FINAL REPLY phase. The proposal tool has finished. "
                "Return one concise merchant-facing reply, with no tool call or JSON. "
                "Read the actual final tool result. Do not mention internal semantic review."
            )
        if audit:
            body.pop("tools")
            body.pop("tool_choice")
            if not self.reasoning_mandatory.get(model, True):
                body["reasoning"] = {"enabled": False}
            body["response_format"] = {
                "type": "json_schema",
                "json_schema": {
                    "name": "order_semantic_audit",
                    "strict": True,
                    "schema": audit_schema(strict_objects=model.startswith("openai/")),
                },
            }
        request_bytes = len(json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode())
        if request_bytes > MAX_CONTEXT_BYTES:
            raise ValueError(
                f"Conversation context limit reached ({request_bytes} bytes; audit={audit}); no silent truncation. Export and start a new conversation."
            )
        attempt = self.budget.reserve(model, provider)
        try:
            with httpx.Client(
                timeout=min(timeout, MAX_CALL_SECONDS), trust_env=False, follow_redirects=False
            ) as client:
                response = client.post(
                    "https://openrouter.ai/api/v1/chat/completions",
                    json=body,
                    headers={
                        "Authorization": "Bearer " + self.key,
                        "X-OpenRouter-Title": "WASEL local intake experiment",
                    },
                )
            if not response.is_success:
                try:
                    reported = response.json().get("error", {})
                    detail = str(reported.get("message", ""))[:350]
                    raw = (reported.get("metadata") or {}).get("raw")
                    if isinstance(raw, str):
                        parsed = json.loads(raw)
                        detail += " " + str((parsed.get("error") or {}).get("message", ""))[:500]
                except (ValueError, AttributeError, TypeError):
                    detail = ""
                failure = ValueError if response.status_code in (401, 403) else TechnicalFailure
                raise failure(
                    f"Model request failed (HTTP {response.status_code}). {detail} No automatic retry or fallback. Reserved cost remains held."
                )
            reply = response.json()
            self.budget.finish(attempt, reply)
        except (httpx.HTTPError, json.JSONDecodeError):
            raise TechnicalFailure(
                "Model connection failed or returned unusable data. No automatic retry. Reserved cost remains held; external usage may be unknown."
            ) from None
        expected_provider = self.route_names.get((model, provider), "").casefold()
        if (
            reply.get("model") != model
            or str(reply.get("provider", "")).casefold() != expected_provider
        ):
            raise ValueError("Unexpected returned model/provider; result not applied.")
        choices = reply.get("choices", [])
        if len(choices) != 1 or choices[0].get("finish_reason") in ("length", "content_filter"):
            raise TechnicalFailure(
                f"Model output unusable ({choices[0].get('finish_reason') if choices else 'no choice'}); no automatic retry."
            )
        message = choices[0]["message"]
        if message.get("refusal"):
            raise TechnicalFailure("Model refused this request; no changes assumed.")
        return message, {
            "finish_reason": choices[0].get("finish_reason"),
            "returned_tool_count": len(message.get("tool_calls") or []),
            "content_type": type(message.get("content")).__name__,
            "attempt": attempt,
            "route": provider,
            "instruction_fingerprint": hashlib.sha256(
                json.dumps(
                    [m.get("content") for m in body["messages"] if m.get("role") == "system"]
                ).encode()
            ).hexdigest(),
            "model": reply["model"],
            "provider": reply["provider"],
            "reported_cost_usd": str((reply.get("usage") or {}).get("cost")),
            "prompt_tokens": (reply.get("usage") or {}).get("prompt_tokens"),
            "completion_tokens": (reply.get("usage") or {}).get("completion_tokens"),
        }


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

    def turn(self, session, text):
        prompt = (
            (ROOT / "WASEL/src/wasel_core/intake/collection_instructions.md").read_text()
            if self.intake_only
            else PROMPT
        )
        flow = conversation(session)
        if flow.submission_started or flow.confirmed_saved:
            # The existing gate refuses further intake; viewing evidence never resends.
            flow.begin_turn("closed", text)
        if session.cancelled:
            raise ValueError("This conversation was cancelled. Start a new conversation.")
        if Decimal(self.endpoint.budget.view()["remaining_reservation_usd"]) < 6 * CALL_RESERVATION:
            raise ValueError(
                "Not enough intake budget remains for the six-call turn ceiling (US$0.36 headroom). Export the conversation; no call was made."
            )
        if len(text.encode()) > 6000 or len(session.transcript) >= 80:
            raise ValueError(
                "Message/conversation limit reached. Export and start a new conversation."
            )
        if len(session.history) and session.last_error:
            # Rebuild the textual context from existing visible turns, avoiding half tool exchanges.
            session.history = []
        message_id = "m" + str(1 + sum(m["role"] == "merchant" for m in session.transcript))
        flow = conversation(session)
        calls_used = 0
        backup_used = False
        session.semantic_calls = getattr(session, "semantic_calls", [])
        session.model_normalizations = []

        def repeated_proposal(count):
            session.model_normalizations.append(
                {"kind": "identical_proposal_copies", "count": count}
            )

        def generate(
            messages,
            *,
            proposal=False,
            audit=False,
            backup=False,
            timeout=MAX_CALL_SECONDS,
            lookup=False,
            force_lookup=False,
        ):
            nonlocal calls_used, backup_used
            if calls_used >= 6:
                raise ValueError("Six-call turn limit reached; no extra call made.")
            calls_used += 1
            session.model_calls_this_turn = calls_used
            kwargs = {"lookup": True} if lookup else {}
            if force_lookup:
                kwargs["force_lookup"] = True
            try:
                return self.endpoint.generate(
                    messages,
                    proposal=proposal,
                    audit=audit,
                    backup=backup,
                    timeout=timeout,
                    **kwargs,
                )
            except TechnicalFailure:
                if not self.intake_only or backup or backup_used or calls_used >= 6:
                    raise
                backup_used = True
                calls_used += 1
                session.model_calls_this_turn = calls_used
                return self.endpoint.generate(
                    messages, proposal=proposal, audit=audit, backup=True, timeout=timeout, **kwargs
                )

        geographic_calls_used = 0

        def geographic_model_guard():
            nonlocal geographic_calls_used
            # The tool-loop resolver searches in several short model steps. It has
            # its own per-turn allowance so the merchant turn's six calls stay intact.
            if geographic_calls_used >= GEOGRAPHIC_CALLS_PER_TURN:
                raise LimitReached("conversation_model_call_limit")
            geographic_calls_used += 1
            session.geographic_model_calls_this_turn = geographic_calls_used

        async def audit(request):
            nonlocal backup_used
            messages = [
                {"role": "system", "content": REVIEW_PROMPT},
                {
                    "role": "user",
                    "content": json.dumps(
                        # The reviewer's own instructions carry the definitions it needs
                        # (2026-11-16); the intake instructions are no longer resent.
                        shared_context(request),
                        ensure_ascii=False,
                        separators=(",", ":"),
                    ),
                },
            ]
            for backup in (False, True):
                if backup and backup_used:
                    break
                if backup:
                    backup_used = True
                try:
                    message, usage = generate(messages, audit=True, backup=backup)
                    session.semantic_calls.append(
                        usage | {"input_fingerprint": request["input_fingerprint"]}
                    )
                    try:
                        report = AuditReport.model_validate_json(message.get("content", ""))
                        return report.check(request)
                    except (ValidationError, ValueError, TypeError) as error:
                        raise TechnicalFailure("Unusable structured semantic review") from error
                except TechnicalFailure:
                    session.semantic_calls.append(
                        {
                            "technical_failure": True,
                            "backup": backup,
                            "input_fingerprint": request["input_fingerprint"],
                        }
                    )
            raise ReviewUnavailable()

        async def repair(request, report):
            messages = [
                {"role": "system", "content": prompt},
                {
                    "role": "user",
                    "content": json.dumps(
                        {
                            "semantic_request": request,
                            "review_findings": report.model_dump(mode="json"),
                            "instruction": "One repair attempt: verify findings against original sources. Correct clear errors using propose_order_changes; retain actual uncertainty for merchant clarification. Do not mention internal review.",
                        },
                        ensure_ascii=False,
                        separators=(",", ":"),
                    ),
                },
            ]
            message, usage = generate(messages, proposal=True)
            session.semantic_calls.append(usage | {"phase": "intake_repair"})
            tool_calls = message.get("tool_calls") or []
            if (
                len(tool_calls) != 1
                or tool_calls[0].get("function", {}).get("name") != "propose_order_changes"
            ):
                raise ValueError("Expected exactly one repair proposal")
            return decode_proposal(
                tool_calls[0]["function"]["arguments"], on_repeated=repeated_proposal
            )

        flow.semantic_reviewer = None if self.intake_only else audit
        flow.repair = repair
        turn = flow.begin_turn(message_id, text)
        before = flow.snapshot()
        # Every invocation gets visible messages plus current state, never hidden future cases.
        visible = [
            {"id": m["id"], "role": m["role"], "text": m["text"]} for m in session.transcript
        ]
        context = {
            "current_state": conversational_state(before),
            "conversation": visible,
        }
        messages = [
            {"role": "system", "content": prompt},
            {
                "role": "user",
                "content": json.dumps(
                    shared_context(context), ensure_ascii=False, separators=(",", ":")
                ),
            },
        ]
        applied = False
        session.model_calls_this_turn = 0
        session.geographic_model_guard = geographic_model_guard
        try:
            planning_corrections = 0
            force_lookup_next = False
            initial_lookups = len(getattr(session, "address_lookups", []))
            required_context = None
            for planning_step in range(3):
                force_lookup = force_lookup_next
                force_lookup_next = False
                allow_lookup = (
                    self.routing_runtime is not None
                    and not self.intake_only
                    and planning_step < 2
                    and not planning_corrections
                )
                allow_lookup = allow_lookup or force_lookup
                message, usage = generate(
                    messages, proposal=True, lookup=allow_lookup, force_lookup=force_lookup
                )
                calls = message.get("tool_calls") or []
                if len(calls) != 1:
                    raise ValueError("Expected one tool action at a time; no state change assumed")
                toolcall = calls[0]
                function = toolcall.get("function", {})
                if force_lookup and function.get("name") != "lookup_address":
                    raise ValueError(
                        "Required geographic lookup was not returned; no proposal applied"
                    )
                if function.get("name") == "propose_order_changes":
                    failure = None
                    preview = None
                    try:
                        proposal = decode_proposal(
                            function["arguments"], on_repeated=repeated_proposal
                        )
                        preview = session.preview(proposal)
                        if preview["rejected"]:
                            failure = preview["rejected"]
                    except (ValueError, ValidationError, KeyError, TypeError) as error:
                        if planning_corrections or planning_step >= 2:
                            raise
                        failure = (
                            [
                                {"field": ".".join(map(str, e["loc"])), "reason": e["type"]}
                                for e in error.errors()
                            ]
                            if isinstance(error, ValidationError)
                            else [{"reason": str(error).split("\n")[0][:350]}]
                        )
                    context_key = locating_fingerprint(preview["state"]) if preview else None
                    searches = getattr(session, "address_lookups", [])
                    needs_search = (
                        self.routing_runtime is not None
                        and not self.intake_only
                        and preview
                        and proposal.intent != "cancel"
                        and (
                            before["address_quality"] == "needs_detail"
                            or preview["state"]["address_quality"] == "needs_detail"
                        )
                        and not preview["state"].get("selected_place")
                        and context_key
                        and len(searches) == initial_lookups
                        and not any(
                            entry.get("address_context_fingerprint") == context_key
                            for entry in searches
                        )
                    )
                    if needs_search:
                        if planning_step != 0:
                            raise ValueError(
                                "Geographic lookup required but planning limit cannot fit lookup and final proposal; no extra call made"
                            )
                        required_context = context_key
                        force_lookup_next = True
                        if failure:
                            planning_corrections += 1
                        session.model_normalizations.append(
                            {"kind": "geographic_lookup_handoff", "count": 1}
                        )
                        messages.extend(
                            [
                                {
                                    "role": "assistant",
                                    "content": message.get("content"),
                                    "tool_calls": calls,
                                },
                                {
                                    "role": "tool",
                                    "tool_call_id": toolcall["id"],
                                    "content": json.dumps(
                                        {
                                            "changes_applied": False,
                                            "geographic_lookup_required": True,
                                            "validation_error": failure or [],
                                            "instruction": "Before asking for more locating detail, investigate the available address/place clues. The next action must be lookup_address. Form a necessary place-only query from original merchant sources and context, preserving uncertainty. No identity, phone, price or weight. After the lookup, return the final source-evidenced proposal with independent valid facts and any corrections. Search results are candidates, not destination selection or completion.",
                                        },
                                        ensure_ascii=False,
                                    ),
                                },
                            ]
                        )
                        continue
                    if failure and not planning_corrections and planning_step < 2:
                        planning_corrections += 1
                        session.model_normalizations.append(
                            {"kind": "local_proposal_validation_feedback", "count": 1}
                        )
                        messages.append(
                            {
                                "role": "assistant",
                                "content": message.get("content"),
                                "tool_calls": calls,
                            }
                        )
                        messages.append(
                            {
                                "role": "tool",
                                "tool_call_id": toolcall["id"],
                                "content": json.dumps(
                                    {
                                        "validation_error": failure,
                                        "changes_applied": False,
                                        "instruction": "No changes have been saved. One local correction remains within the same turn budget. Read the original sources and fix the proposal. Preserve exact numeric tokens, including trailing zeros; do not invent evidence or waive guards. If order_price evidence is an entire message containing unrelated numbers, cite the shortest exact price phrase from the original merchant message, including its currency when supplied; do not cite the full order. A yes to a prior price question refers to that question: reuse the original exact price phrase with its original message ID, not yes as the price. Keep all genuinely conflicting cited prices and currencies unresolved. Missing/code-invalid fields do not need duplicate issue entries with empty evidence.",
                                    },
                                    ensure_ascii=False,
                                    separators=(",", ":"),
                                ),
                            }
                        )
                        continue
                    break
                if function.get("name") != "lookup_address" or not allow_lookup:
                    raise ValueError("Unavailable or out-of-budget conversation tool")
                lookup = AddressLookup.model_validate_json(function["arguments"])
                limit = getattr(
                    getattr(self.routing_runtime, "geography_settings", None), "limits", None
                )
                request = lookup.request(
                    session, result_limit=min(getattr(limit, "findings", 5), 5)
                )
                sources, diagnostics = {}, []
                report = asyncio.run(
                    self.routing_runtime.lookup_evidence(
                        request, diagnostics=diagnostics.append, attribution=sources.update
                    )
                )
                if turn != flow.turn or not report.matches_request(request):
                    raise ValueError("Geographic evidence does not match the current tool request")
                presentation = "places-" + message_id + "-" + str(planning_step + 1)
                if report.findings:
                    session.present_places(report.findings, presentation_reference=presentation)
                    text_parts = ["Google Maps place information:"]
                    for place in report.findings:
                        text_parts += [place.label, str(place.map_link or "")]
                    session.transcript.append(
                        {"id": presentation, "role": "agent", "text": "\n".join(text_parts)}
                    )
                entry = {
                    "required_handoff": force_lookup,
                    "address_context_fingerprint": required_context or locating_fingerprint(before),
                    "request": request.model_dump(mode="json"),
                    "result": report.model_dump(mode="json"),
                    "presentation_reference": presentation if report.findings else None,
                    "diagnostics": diagnostics[-1] if diagnostics else None,
                    "sources": sources.get("sources", []),
                    "usage": usage,
                }
                session.address_lookups = [*getattr(session, "address_lookups", []), entry]
                messages.append(
                    {"role": "assistant", "content": message.get("content"), "tool_calls": calls}
                )
                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": toolcall["id"],
                        "content": json.dumps(
                            {
                                "result": entry["result"],
                                "presentation_reference": entry["presentation_reference"],
                                "instruction": "Evidence was displayed as candidate information. It is not an accepted merchant destination. A selection must refer to a presentation visible BEFORE the current merchant message.",
                            },
                            ensure_ascii=False,
                            separators=(",", ":"),
                        ),
                    }
                )
            else:
                raise ValueError("Conversation planning limit reached before an order proposal")
            session.submission_language = proposal.response_language
            result = asyncio.run(flow.apply(proposal, turn=turn))
            applied = True
            if flow.submission_started or flow.confirmed_saved:
                return self.view(session)
            for entry in getattr(session, "address_lookups", [])[initial_lookups:]:
                entry["address_context_fingerprint"] = locating_fingerprint(result["state"])
            review = flow.review()
            summary_added = False
            if review and review.summary:
                summary_id = "summary-" + str(review.summary.message_reference)
                if not any(item["id"] == summary_id for item in session.transcript):
                    session.transcript.append(
                        {
                            "id": summary_id,
                            "role": "agent",
                            "text": "SIMULATED COMPANY CHECKS · Review this order:\n"
                            + review.summary.text,
                        }
                    )
                    summary_added = True
            session.trace[-1]["proposal_usage"] = usage
            if self.intake_only and summary_added:
                reply = (
                    "يرجى تأكيد الملخص أعلاه أو إخبارنا بما تريد تصحيحه."
                    if proposal.response_language == "ar"
                    else "Please confirm the summary above or tell us what to correct."
                )
                session.transcript.append(
                    {"id": "a" + message_id[1:], "role": "agent", "text": reply}
                )
                return self.view(session)
            # The reply needs the full visible conversation and actual settled result,
            # not duplicate planning exchanges and derived company-check request payloads.
            # No merchant/source message is removed; the same byte ceiling still applies.
            reply_result = {k: v for k, v in result.items() if k not in ("state", "repair")} | {
                "state": conversational_state(result["state"])
            }
            messages = [
                {"role": "system", "content": prompt},
                {
                    "role": "user",
                    "content": json.dumps(
                        {"conversation": session.transcript},
                        ensure_ascii=False,
                        separators=(",", ":"),
                    ),
                },
                {"role": "assistant", "content": message.get("content"), "tool_calls": calls},
                {
                    "role": "tool",
                    "tool_call_id": toolcall["id"],
                    "content": json.dumps(
                        shared_context(reply_result), ensure_ascii=False, separators=(",", ":")
                    ),
                },
            ]
            message, reply_usage = generate(messages, proposal=False)
            reply = message.get("content")
            if message.get("tool_calls"):
                reply = None
            if not isinstance(reply, str) or not reply.strip():
                raise ValueError(
                    "No usable natural reply returned; see the applied state and tool log."
                )
            session.transcript.append({"id": "a" + message_id[1:], "role": "agent", "text": reply})
            session.trace[-1]["reply_usage"] = reply_usage
            if session.address_quality == "needs_detail":
                # This records a returned question opportunity, not proof of semantic quality.
                session.address_challenged = True
        except Exception as error:
            if not flow.submission_started and not isinstance(
                error, (ValueError, ValidationError, KeyError, TypeError)
            ):
                raise
            if not applied and not flow.submission_started:
                flow.fail_turn()
            if flow.submission_started or flow.confirmed_saved:
                safe = "Synthetic submission/reporting interrupted. Review the available outcome evidence; verification may be needed. No resend was attempted."
            elif isinstance(error, ValidationError):
                known = set(Proposal.model_fields) | {
                    "message_id",
                    "excerpt",
                    "field",
                    "value",
                    "kind",
                    "evidence",
                }
                codes = [
                    ".".join(
                        str(part) if isinstance(part, int) or part in known else "unknown_field"
                        for part in item["loc"]
                    )
                    + ":"
                    + item["type"]
                    for item in error.errors()
                ]
                safe = "Invalid model action: " + ", ".join(codes)[:350]
            else:
                safe = str(error).split("\n")[0][:400]
            session.last_error = safe
            session.transcript.append({"id": "error-" + message_id, "role": "system", "text": safe})
        finally:
            session.geographic_model_guard = None
        return self.view(session)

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
        "--live", action="store_true", help="Allow paid model calls under separate intake budget."
    )
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--provider", default=PROVIDER)
    parser.add_argument("--backup-model", default=BACKUP_MODEL)
    parser.add_argument("--backup-provider", default=BACKUP_PROVIDER)
    parser.add_argument("--credentials-file", type=Path, default=ROOT / "WASEL" / ".env")
    parser.add_argument(
        "--front-door-directory",
        type=Path,
        help="Where the /front-door page keeps its topic memory (default under scratch/).",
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
    budget = Budget(ROOT / "scratch" / "intake-playground" / "usage.sqlite3")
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
    if background:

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
    server.serve_forever()


if __name__ == "__main__":
    main()

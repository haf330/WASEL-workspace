"""Local experimental conversation server. No transcript or key logging/storage."""

from __future__ import annotations

import argparse
import json
import os
import secrets
import sqlite3
import threading
import time
from decimal import Decimal
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import httpx
from core import ROOT, TOOL, Intake, Proposal
from pydantic import ValidationError

HERE = Path(__file__).resolve().parent
MODEL = "google/gemini-3.7-flash"
PROVIDER = "google-vertex/global"
INPUT_PRICE = Decimal("0.75")
OUTPUT_PRICE = Decimal("3.75")
MAX_TOKENS = 2400
MAX_CONTEXT_BYTES = 48000
MAX_CALL_SECONDS = 35
CALL_RESERVATION = Decimal("0.06")
LIMIT = Decimal("2")
PROMPT = (HERE / "agent_instructions.md").read_text(encoding="utf-8")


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

    def reserve(self):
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
                (MODEL, PROVIDER),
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


class Endpoint:
    def __init__(self, key, budget, enabled):
        self.key = key
        self.budget = budget
        self.enabled = enabled
        self.verified_at = None

    def verify(self):
        # Public metadata request only. No generation and no geographic API.
        with httpx.Client(timeout=15, trust_env=False, follow_redirects=False) as client:
            response = client.get(f"https://openrouter.ai/api/v1/models/{MODEL}/endpoints")
            response.raise_for_status()
            endpoints = response.json()["data"]["endpoints"]
        matches = [e for e in endpoints if e.get("tag") == PROVIDER and e.get("status") == 0]
        if len(matches) != 1:
            raise ValueError("Selected endpoint is unavailable or metadata is ambiguous.")
        endpoint = matches[0]
        if not {"tools", "tool_choice", "max_tokens"} <= set(endpoint["supported_parameters"]):
            raise ValueError("Selected endpoint does not advertise required tools support.")
        if (
            Decimal(endpoint["pricing"]["prompt"]) * 1_000_000 > INPUT_PRICE
            or Decimal(endpoint["pricing"]["completion"]) * 1_000_000 > OUTPUT_PRICE
        ):
            raise ValueError("Endpoint price exceeds configured ceiling; no model calls allowed.")
        self.verified_at = time.time()

    def generate(self, messages, *, proposal, timeout):
        if not self.enabled or not self.key:
            raise ValueError(
                "Live model is disabled or credentials are missing. Restart with --live and an ignored credentials file."
            )
        if self.verified_at is None or time.time() - self.verified_at > 3600:
            self.verify()
        # Repeating identical pricing metadata does not reset/reserve any usage.
        body = {
            "model": MODEL,
            "messages": messages,
            "provider": {
                "only": [PROVIDER],
                "allow_fallbacks": False,
                "require_parameters": True,
                "data_collection": "deny",
                "zdr": True,
            },
            "max_tokens": MAX_TOKENS,
            "tools": [TOOL],
            "tool_choice": {"type": "function", "function": {"name": "propose_order_changes"}}
            if proposal
            else "none",
        }
        if len(json.dumps(body, ensure_ascii=False).encode()) > MAX_CONTEXT_BYTES:
            raise ValueError(
                "Conversation context limit reached. Export this case and start a new conversation; no silent truncation."
            )
        attempt = self.budget.reserve()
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
                raise ValueError(
                    f"Model request failed (HTTP {response.status_code}). {detail} No automatic retry or fallback. Reserved cost remains held."
                )
            reply = response.json()
            self.budget.finish(attempt, reply)
        except (httpx.HTTPError, json.JSONDecodeError):
            raise ValueError(
                "Model connection failed or returned unusable data. No automatic retry. Reserved cost remains held; external usage may be unknown."
            ) from None
        if reply.get("model") != MODEL or str(reply.get("provider", "")).casefold() != "google":
            raise ValueError("Unexpected returned model/provider; result not applied.")
        choices = reply.get("choices", [])
        if len(choices) != 1 or choices[0].get("finish_reason") in ("length", "content_filter"):
            raise ValueError("Model output was incomplete or refused; no automatic retry.")
        message = choices[0]["message"]
        if message.get("refusal"):
            raise ValueError("Model refused this request; no changes assumed.")
        return message, {
            "attempt": attempt,
            "model": reply["model"],
            "provider": reply["provider"],
            "reported_cost_usd": str((reply.get("usage") or {}).get("cost")),
            "prompt_tokens": (reply.get("usage") or {}).get("prompt_tokens"),
            "completion_tokens": (reply.get("usage") or {}).get("completion_tokens"),
        }


class App:
    def __init__(self, endpoint):
        self.endpoint = endpoint
        self.sessions = {}
        self.lock = threading.Lock()
        self.csrf = secrets.token_urlsafe(24)

    def view(self, session):
        return session.snapshot() | {
            "budget": self.endpoint.budget.view(),
            "model": MODEL,
            "provider": PROVIDER,
            "live": self.endpoint.enabled and bool(self.endpoint.key),
            "prompt": PROMPT,
            "prompt_version": "intake-playground-v1",
            "limits": {
                "model_calls_per_turn": 2,
                "model_seconds_per_call": MAX_CALL_SECONDS,
                "context_bytes": MAX_CONTEXT_BYTES,
            },
            "simulated_integrations": True,
        }

    def turn(self, session, text):
        if session.cancelled:
            raise ValueError("This conversation was cancelled. Start a new conversation.")
        if Decimal(self.endpoint.budget.view()["remaining_reservation_usd"]) < 2 * CALL_RESERVATION:
            raise ValueError(
                "Not enough intake budget remains to reserve both calls for this turn. Export the conversation; no call was made."
            )
        if len(text.encode()) > 6000 or len(session.transcript) >= 80:
            raise ValueError(
                "Message/conversation limit reached. Export and start a new conversation."
            )
        if len(session.history) and session.last_error:
            # Rebuild the textual context from existing visible turns, avoiding half tool exchanges.
            session.history = []
        message_id = "m" + str(1 + sum(m["role"] == "merchant" for m in session.transcript))
        session.transcript.append({"id": message_id, "role": "merchant", "text": text})
        session.last_error = None
        session.interpretation_pending = True
        before = session.snapshot()
        # Every invocation gets visible messages plus current state, never hidden future cases.
        visible = [
            {"id": m["id"], "role": m["role"], "text": m["text"]} for m in session.transcript
        ]
        context = {
            "current_state": {k: v for k, v in before.items() if k not in ("transcript", "trace")},
            "conversation": visible,
        }
        messages = [
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": json.dumps(context, ensure_ascii=False)},
        ]
        start = time.monotonic()
        try:
            message, usage = self.endpoint.generate(
                messages, proposal=True, timeout=MAX_CALL_SECONDS
            )
            calls = message.get("tool_calls") or []
            if (
                len(calls) != 1
                or calls[0].get("function", {}).get("name") != "propose_order_changes"
            ):
                raise ValueError("Expected one proposal tool call; no state changes assumed.")
            toolcall = calls[0]
            proposal = Proposal.model_validate_json(toolcall["function"]["arguments"])
            result = session.apply(proposal)
            session.trace[-1]["proposal_usage"] = usage
            messages.append(
                {"role": "assistant", "content": message.get("content"), "tool_calls": calls}
            )
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": toolcall["id"],
                    "content": json.dumps(result, ensure_ascii=False),
                }
            )
            message, reply_usage = self.endpoint.generate(
                messages, proposal=False, timeout=max(1, 75 - (time.monotonic() - start))
            )
            reply = message.get("content")
            if not isinstance(reply, str) or not reply.strip() or message.get("tool_calls"):
                raise ValueError(
                    "No usable natural reply returned; see the applied state and tool log."
                )
            session.transcript.append({"id": "a" + message_id[1:], "role": "agent", "text": reply})
            session.trace[-1]["reply_usage"] = reply_usage
            if session.address_quality == "needs_detail":
                # This records a returned question opportunity, not proof of semantic quality.
                session.address_challenged = True
        except (ValueError, ValidationError, KeyError, TypeError) as error:
            safe = str(error).split("\n")[0][:400]
            session.last_error = safe
            session.transcript.append({"id": "error-" + message_id, "role": "system", "text": safe})
        return self.view(session)

    def simulate_check(self, session, mode):
        state = session.snapshot()
        if state["status"] != "ready_for_checking" or not session.check_request:
            raise ValueError(
                "Resolve intake issues and finish entry before running supplied checks."
            )
        import asyncio

        from wasel_core.checking import OrderChecker
        from wasel_core.domain.geo import GeoResolution
        from wasel_core.domain.records import utc_now
        from wasel_core.domain.validation import CompanyOrderValidationResult

        request = session.check_request

        class Supplied:
            async def resolve_geography(self, geo_request):
                return GeoResolution(
                    draft_id=geo_request.order.draft_id,
                    input_fingerprint=GeoResolution.fingerprint_for(
                        geo_request.order, country_code=geo_request.country_context
                    ),
                    status="unresolved",
                    reasons=("insufficient_address",)
                    if state["address_review"]
                    else ("missing_mapping",),
                    evaluated_at=utc_now(),
                )

        class Company:
            async def validate_order(self, company_request):
                return CompanyOrderValidationResult(
                    draft_id=company_request.order.draft_id,
                    input_fingerprint=company_request.fingerprint(),
                    evaluated_at=utc_now(),
                    status="completed",
                    issues=(
                        {
                            "code": "simulated_block",
                            "message": "User-selected simulated company validation error.",
                            "severity": "error",
                            "fields": ("order_price",),
                        },
                    )
                    if mode == "blocking"
                    else (),
                )

        result = asyncio.run(OrderChecker(Supplied(), Company()).check_order(request))
        return {
            "simulated": True,
            "source": "locally supplied results; no geographic/company network call",
            "intake_revision": session.revision,
            "matches_request": result.matches_request(request),
            "blocks_submission": result.blocks_submission,
            "needs_operations_review": result.needs_operations_review,
            "result": result.model_dump(mode="json"),
        }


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
            else json.dumps(payload, ensure_ascii=False).encode()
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
        if self.path == "/api/config":
            return self.send(
                200,
                {
                    "csrf": self.app.csrf,
                    "model": MODEL,
                    "provider": PROVIDER,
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
                session = Intake()
                self.app.sessions[session.id] = session
                return self.send(200, self.app.view(session))
            session = self.app.sessions.get(body.get("session_id"))
            if not session:
                raise ValueError("Conversation is not active. Start a new one.")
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
                result = session.export()
                result["budget"] = self.app.endpoint.budget.view()
                result["model"] = MODEL
                result["provider"] = PROVIDER
                result["prompt"] = PROMPT
                return self.send(200, result)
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
    parser.add_argument("--port", type=int, default=8766)
    parser.add_argument(
        "--live", action="store_true", help="Allow paid model calls under separate intake budget."
    )
    parser.add_argument("--credentials-file", type=Path, default=ROOT / "WASEL" / ".env")
    args = parser.parse_args()
    # Parse only the one known key, without executing a shell or printing values.
    key = os.environ.get("OPENROUTER_API_KEY", "")
    if not key and args.credentials_file.is_file():
        for line in args.credentials_file.read_text(encoding="utf-8").splitlines():
            name, sep, value = line.partition("=")
            if sep and name.strip() == "OPENROUTER_API_KEY":
                key = value.strip().strip("\"'")
    budget = Budget(ROOT / "scratch" / "intake-playground" / "usage.sqlite3")
    endpoint = Endpoint(key, budget, args.live)
    if args.live:
        if not key:
            raise SystemExit("OpenRouter key missing. No key was printed or sent to the browser.")
        endpoint.verify()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    server.app = App(endpoint)
    print(f"WASEL intake experiment: http://127.0.0.1:{args.port}", flush=True)
    print(
        "Live model enabled; geography/company supplied only."
        if args.live
        else "Offline UI only; live model disabled.",
        flush=True,
    )
    server.serve_forever()


if __name__ == "__main__":
    main()

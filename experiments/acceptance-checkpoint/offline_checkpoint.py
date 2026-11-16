"""CP1: connected synthetic acceptance in four fresh processes; no live model calls."""

import argparse
import asyncio
import hashlib
import json
import os
import socket
import subprocess
import sys
from contextlib import contextmanager
from html import escape
from http.client import HTTPConnection
from pathlib import Path
from threading import Thread
from uuid import UUID, uuid4

ROOT = Path(__file__).resolve().parents[2]
PLAYGROUND = ROOT / "experiments/intake-playground"
sys.path[:0] = [str(ROOT / "WASEL/src"), str(PLAYGROUND)]

from front_door_host import MERCHANT, FrontDoorHost
from server import App, Budget
from wasel_core.domain.accounts import AccountContextRequest
from wasel_core.domain.order_review import ReviewKey
from wasel_core.memory.history_view import HistoryView
from wasel_core.memory.order_history import SQLiteOrderHistory
from wasel_core.memory.order_reviews import SQLiteOrderReviews
from wasel_core.memory.reconciliations import SQLiteReconciliations
from wasel_core.memory.submissions import SQLiteSubmissions
from wasel_core.reconciliation import OrderReconciler
from wasel_runtime.order_history_viewer import HistoryServer
from workflow import background_orders, conversation, synthetic_submission

DETAILS = {
    "customer_name": "Checkpoint Customer",
    "customer_phone": "+12025550123",
    "original_address": "Invented Area Alpha, building A",
    "order_price": "12.30",
    "parcel_count": "1",
}
INITIAL = (
    "Order for Checkpoint Customer, +12025550123, Invented Area Alpha, building A. "
    "Price 12.30 USD, 1 parcel."
)
FINISH = "That is all the order details."
CORRECT = "Correct the customer name to Revised Checkpoint Customer."
APPROVE = "Yes, I confirm this corrected summary."
PHASES = ("prepare", "confirm", "process", "inspect")


@contextmanager
def loopback_only():
    """Refuse external TCP destinations/DNS before I/O; viewer HTTP stays on loopback."""
    original_connect = socket.socket.connect
    original_connect_ex = socket.socket.connect_ex
    original_resolve = socket.getaddrinfo

    def allowed(address):
        if not isinstance(address, tuple) or address[0] not in (
            "127.0.0.1",
            "::1",
            "localhost",
        ):
            raise RuntimeError("CP1 refuses external network access")

    def connect(sock, address):
        allowed(address)
        return original_connect(sock, address)

    def connect_ex(sock, address):
        allowed(address)
        return original_connect_ex(sock, address)

    def resolve(host, *args, **kwargs):
        if host not in ("127.0.0.1", "::1", "localhost"):
            raise RuntimeError("CP1 refuses external name resolution")
        return original_resolve(host, *args, **kwargs)

    socket.socket.connect, socket.socket.connect_ex, socket.getaddrinfo = (
        connect,
        connect_ex,
        resolve,
    )
    try:
        yield
    finally:
        socket.socket.connect, socket.socket.connect_ex = (
            original_connect,
            original_connect_ex,
        )
        socket.getaddrinfo = original_resolve


class ScriptedEndpoint:
    """Fixed interpretations; no semantic reviewer or language-model reasoning."""

    model = backup_model = "scripted-offline"
    provider = backup_provider = "local-fixture"
    enabled, key = True, "synthetic-placeholder"

    def __init__(self, directory):
        self.budget = Budget(directory / "unused-model-usage.sqlite3")
        self.responses = 0
        self.session = None

    def generate(self, messages, *, proposal=False, audit=False, **_kwargs):
        self.responses += 1
        if audit:
            raise RuntimeError(
                "CP1 background collection profile does not enable semantic review"
            )
        if not proposal:
            return {"content": "Recorded in the synthetic checkpoint."}, {}
        current = self.session.transcript[-1]
        evidence = [{"message_id": current["id"], "excerpt": current["text"]}]
        body = {"changes": [], "response_language": "en"}
        if current["text"] == INITIAL:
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
                                else value,
                            }
                        ],
                    }
                    for field, value in DETAILS.items()
                ],
                address_quality="adequate",
                address_evidence=evidence,
            )
        elif current["text"] == FINISH:
            body.update(intent="finished", intent_evidence=evidence)
        elif current["text"] == CORRECT:
            body.update(
                changes=[
                    {
                        "field": "customer_name",
                        "value": "Revised Checkpoint Customer",
                        "kind": "correction",
                        "evidence": evidence,
                    }
                ],
                intent="finished",
                intent_evidence=evidence,
            )
        elif current["text"] == APPROVE:
            review = conversation(self.session).review()
            body.update(
                review_decision="approve",
                review_reference=str(review.summary.message_reference),
                review_evidence=evidence,
            )
        else:
            raise RuntimeError(
                "Unexpected checkpoint message; no interpretation invented"
            )
        return {
            "tool_calls": [
                {
                    "id": "cp1",
                    "function": {
                        "name": "propose_order_changes",
                        "arguments": json.dumps(body),
                    },
                }
            ]
        }, {}


def composition(directory, scenario, *, initialize=False):
    synthetic = synthetic_submission(
        directory / "data", scenario=scenario, resume=not initialize
    )
    jobs = background_orders(directory / "data", synthetic, None)
    endpoint = ScriptedEndpoint(directory)
    app = App(endpoint, synthetic=synthetic, intake_only=True, background=jobs)
    original = app.new_session

    def new_session():
        session = original()
        endpoint.session = session
        return session

    app.new_session = new_session
    host = FrontDoorHost(app, directory / "topics")
    return app, host, jobs, synthetic, endpoint


def state_write(directory, state):
    (directory / "state.json").write_text(json.dumps(state, indent=2) + "\n")


def company_rows(company):
    with company.state.transaction() as con:
        return con.execute("SELECT * FROM orders").fetchall()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def phase(directory, scenario, name):
    checks = []

    def require(condition, description):
        if not condition:
            raise RuntimeError("Checkpoint failed: " + description)
        checks.append(description)

    app, host, jobs, (database, company), endpoint = composition(
        directory,
        scenario,
        initialize=name == "prepare",
    )
    state = (
        {} if name == "prepare" else json.loads((directory / "state.json").read_text())
    )
    if name == "prepare":
        host.menu("order")
        host.message(INITIAL)
        require(
            not endpoint.session.last_error,
            "initial message processed without a turn error",
        )
        host.message(FINISH)
        require(
            not endpoint.session.last_error, "completion processed without a turn error"
        )
        topic = host.memory.active(MERCHANT)
        payload = json.loads(host.memory.order_state(topic.topic_id))
        key = ReviewKey.model_validate(payload["conversation"]["key"])
        original = SQLiteOrderReviews(database).load(key)
        require(original.summary is not None, "original full summary recorded")
        host.message(CORRECT)
        require(
            not endpoint.session.last_error, "correction processed without a turn error"
        )
        review = SQLiteOrderReviews(database).load(key)
        require(
            review.summary.message_reference != original.summary.message_reference,
            "correction produced a new summary identity",
        )
        require(
            review.request.order.customer_name == "Revised Checkpoint Customer",
            "corrected customer value accepted",
        )
        payload = json.loads(host.memory.order_state(topic.topic_id))
        require(
            payload["conversation"]["semantic_audits"] == [],
            "configured intake-only profile explicitly leaves semantic review disabled",
        )
        require(
            not company_rows(company) and not jobs.jobs(),
            "no creation or job before approval",
        )
        require(
            SQLiteOrderHistory(database).load(key) == (),
            "unconfirmed draft has no permanent archive",
        )
        state = {
            "key": key.model_dump(mode="json"),
            "topic_id": str(topic.topic_id),
            "order_id": str(review.request.order.draft_id),
            "summary_references": [
                str(original.summary.message_reference),
                str(review.summary.message_reference),
            ],
            "summary_texts": [original.summary.text, review.summary.text],
        }
    else:
        key = ReviewKey.model_validate(state["key"])
        topic_id = UUID(state["topic_id"])
        if name == "confirm":
            topic = host.memory.active(MERCHANT)
            require(
                topic is not None and topic.topic_id == topic_id,
                "fresh process restored the same active topic",
            )
            payload = json.loads(host.memory.order_state(topic_id))
            require(
                payload["conversation"]["intake"]["state"]["id"] == state["order_id"],
                "fresh process preserved internal order identity",
            )
            host.message(APPROVE)
            require(
                not endpoint.session.last_error,
                "approval processed without a turn error",
            )
            require(
                host.memory.active(MERCHANT) is None,
                "confirmation closed the merchant task",
            )
            require(
                host.memory.order_state(topic_id) is None,
                "task closure removed active checkpoint",
            )
            require(not app.sessions, "closed order has no cached session")
            require(
                not company_rows(company),
                "confirmation queued without calling company creation",
            )
            require(
                len(jobs.jobs()) == 1 and jobs.jobs()[0]["phase"] == "queued",
                "one durable background job queued",
            )
            (history,) = SQLiteOrderHistory(database).load(key)
            require(history.complete, "confirmation archive is complete")
            require(
                [str(s.message.message_reference) for s in history.summaries]
                == state["summary_references"],
                "both exact summary identities survived restart",
            )
            require(
                [s.message.text for s in history.summaries] == state["summary_texts"],
                "both exact summary texts survived restart",
            )
            name_changes = [c for c in history.changes if c.field == "customer_name"]
            require(
                [(c.before, c.after) for c in name_changes]
                == [
                    (None, "Checkpoint Customer"),
                    ("Checkpoint Customer", "Revised Checkpoint Customer"),
                ],
                "original and corrected values retained",
            )
            require(
                any(s.text == CORRECT for s in history.sources),
                "supporting correction message retained",
            )
            approval = next(
                s
                for s in history.sources
                if s.message_id == history.approval_message_id
            )
            require(approval.text == APPROVE, "exact approval message retained")
            require(
                history.reply.message_reference
                == history.summaries[-1].message.message_reference,
                "approval linked to corrected summary",
            )
            require(
                HistoryView(database.path, key.merchant_id, dataset="synthetic").read(
                    key.draft_id
                )[1]["submission"]
                is None,
                "viewer exposes confirmation before submission evidence",
            )
            state["archive_hash"] = hashlib.sha256(
                history.model_dump_json().encode()
            ).hexdigest()
            state["archive_reference"] = history.reference
        elif name == "process":
            require(
                jobs.jobs()[0]["phase"] == "queued",
                "fresh worker process restored queued job",
            )
            asyncio.run(jobs.run_pending())
            require(
                jobs.jobs()[0]["phase"] == "done",
                "background worker completed processing and local notice",
            )
            execution = SQLiteSubmissions(database).load(key)
            expected = "unknown" if scenario == "lost_reply" else "accepted"
            require(
                execution.result.submission.status == expected,
                "saved initial outcome is " + expected,
            )
            require(
                len(company_rows(company)) == 1,
                "simulator contains exactly one created order",
            )
            require(
                execution.journal.request.order.customer_name
                == "Revised Checkpoint Customer",
                "creation used corrected confirmed business inputs",
            )
            asyncio.run(jobs.run_pending())
            require(
                len(company_rows(company)) == 1,
                "repeated worker tick creates no duplicate",
            )
            require(
                len(jobs.reviewer.messaging.messages) == 1,
                "one local outcome notice recorded",
            )
            state["initial_status"] = expected
        elif name == "inspect":
            require(
                host.memory.order_state(topic_id) is None,
                "closed checkpoint stays absent after restart",
            )
            before_count = len(company_rows(company))
            if scenario == "lost_reply":
                outcome = asyncio.run(
                    OrderReconciler(
                        SQLiteReconciliations(database),
                        company,
                        company,
                    ).reconcile(
                        key,
                        AccountContextRequest(
                            actor_reference="synthetic:merchant",
                            source_channel="whatsapp",
                            merchant_id=key.merchant_id,
                        ),
                    )
                )
                require(
                    outcome.status == "found",
                    "saved lookup found the specific uncertain creation",
                )
                require(
                    outcome.case_application == "applied",
                    "saved lookup applied to local case",
                )
            before = sha(database.path)
            orders, item = HistoryView(
                database.path, key.merchant_id, dataset="synthetic"
            ).read(key.draft_id)
            require(
                len(orders) == 1, "viewer lists the confirmed order after task closure"
            )
            require(
                item["submission_history_reference"] == state["archive_reference"],
                "viewer links initial submission to its archived approval",
            )
            require(
                item["submission"].result.submission.status == state["initial_status"],
                "original creation outcome remains unchanged",
            )
            require(
                [a.kind for a in item["attempts"]]
                == ["prepared", "dispatch_started", "result"],
                "exactly one original dispatch attempt remains recorded",
            )
            (history,) = item["histories"]
            require(
                hashlib.sha256(history.model_dump_json().encode()).hexdigest()
                == state["archive_hash"],
                "confirmation archive unchanged by background processing/reconciliation",
            )
            require(
                all(s.received_at is not None for s in history.sources)
                and all(c.applied_at is not None for c in history.changes),
                "source receipt and change application times retained",
            )
            server = HistoryServer(
                HistoryView(database.path, key.merchant_id, dataset="synthetic")
            )
            worker = Thread(target=server.serve_forever, daemon=True)
            worker.start()
            try:
                connection = HTTPConnection("127.0.0.1", server.server_port, timeout=5)
                try:
                    connection.request("GET", "/?order=" + str(key.draft_id))
                    response = connection.getresponse()
                    html = response.read().decode()
                    require(
                        response.status == 200,
                        "read-only viewer HTTP page rendered successfully",
                    )
                    require(
                        response.getheader("Cache-Control") == "no-store",
                        "viewer response refuses caching",
                    )
                finally:
                    connection.close()
            finally:
                server.shutdown()
                worker.join()
                server.server_close()
            require(
                all(escape(s, quote=True) in html for s in state["summary_texts"]),
                "viewer contains both exact recorded summaries",
            )
            require(
                escape(APPROVE, quote=True) in html
                and escape(CORRECT, quote=True) in html,
                "viewer contains exact approval and correction evidence",
            )
            if scenario == "lost_reply":
                require(
                    "Initial submission: unknown" in html
                    and "Later reconciliation: found" in html,
                    "viewer separates initial unknown from later found",
                )
            else:
                require(
                    "Initial submission: accepted" in html,
                    "viewer shows recorded acceptance",
                )
            require(
                sha(database.path) == before,
                "history and HTTP reads did not change database bytes",
            )
            require(
                HistoryView(
                    database.path, "other-merchant", dataset="synthetic"
                ).read()[0]
                == [],
                "different merchant cannot list this order",
            )
            require(
                len(company_rows(company)) == before_count == 1,
                "lookup and viewer created no order",
            )
            asyncio.run(jobs.run_pending())
            require(
                len(company_rows(company)) == 1
                and not jobs.reviewer.messaging.messages,
                "fresh finished worker resends neither creation nor notification",
            )
    state_write(directory, state)
    with (directory / "transcript.jsonl").open("a", encoding="utf-8") as file:
        for entry in host.log.entries:
            file.write(json.dumps({"phase": name, **entry}, ensure_ascii=False) + "\n")
    evidence = {
        "phase": name,
        "scenario": scenario,
        "process_id": os.getpid(),
        "checks": checks,
        "scripted_responses": endpoint.responses,
        "live_model_calls": 0,
        "company_orders": len(company_rows(company)),
        "state": state,
    }
    (directory / (name + ".json")).write_text(json.dumps(evidence, indent=2) + "\n")
    return evidence


def checkpoint(output):
    output.mkdir(parents=True, exist_ok=False)
    evidence = []
    for scenario in ("normal", "lost_reply"):
        directory = output / scenario
        directory.mkdir()
        for name in PHASES:
            result = subprocess.run(
                [
                    sys.executable,
                    str(Path(__file__).resolve()),
                    "--phase",
                    name,
                    "--scenario",
                    scenario,
                    "--output",
                    str(directory),
                ],
                cwd=ROOT,
                text=True,
                capture_output=True,
                timeout=45,
                check=False,
            )
            if result.returncode:
                (output / "failure.txt").write_text(result.stdout + result.stderr)
                raise RuntimeError(
                    f"{scenario}/{name} failed; see {output / 'failure.txt'}"
                )
            evidence.append(json.loads((directory / (name + ".json")).read_text()))
    if len({row["process_id"] for row in evidence}) != len(evidence):
        raise RuntimeError("Process identities were not distinct")
    summary = {
        "checkpoint": "CP1",
        "result": "passed",
        "scenarios": 2,
        "fresh_processes": len(evidence),
        "named_checks": sum(len(row["checks"]) for row in evidence),
        "scripted_responses": sum(row["scripted_responses"] for row in evidence),
        "live_model_calls": 0,
        "real_company_calls": 0,
        "phases": evidence,
        "limits": "Offline fixed interpretations; intake-only semantic review disabled; supplied unresolved "
        "geography, simulator and "
        "recording messaging. No LLM quality, real delivery, Talabetak compatibility or "
        "production acceptance claim.",
    }
    (output / "result.json").write_text(json.dumps(summary, indent=2) + "\n")
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "scratch/acceptance-checkpoint" / uuid4().hex,
    )
    parser.add_argument("--phase", choices=PHASES, help=argparse.SUPPRESS)
    parser.add_argument(
        "--scenario",
        choices=("normal", "lost_reply"),
        default="normal",
        help=argparse.SUPPRESS,
    )
    args = parser.parse_args(argv)
    with loopback_only():
        result = (
            phase(args.output, args.scenario, args.phase)
            if args.phase
            else checkpoint(args.output)
        )
    if not args.phase:
        print(
            json.dumps(
                {key: value for key, value in result.items() if key != "phases"},
                indent=2,
            )
        )
        print("Evidence: " + str(args.output.resolve() / "result.json"))
    return result


if __name__ == "__main__":
    main()

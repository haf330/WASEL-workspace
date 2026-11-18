"""Launch an archived WASEL revision with local-only, scripted dependencies."""

import argparse
import json
import os
import re
import socket
import sys
import threading
import time
from pathlib import Path

from workload import (
    APPROVAL,
    BURST_WAIT,
    CASE_MERCHANT,
    FINISHED,
    SEED_QUESTION,
    WAKE_QUESTION,
    WORKER_INTERVAL,
    Merchant,
)


def write_json(path, value):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value), encoding="utf-8")
    temporary.replace(path)


def expand(value, shared, key):
    if isinstance(value, dict):
        if set(value) == {key}:
            return expand(shared[value[key]], shared, key)
        return {name: expand(item, shared, key) for name, item in value.items()}
    if isinstance(value, list):
        return [expand(item, shared, key) for item in value]
    return value


class OrderModel:
    def __init__(self, count, delay):
        self.fields = tuple(
            field for index in range(1, count + 1) for field in Merchant(index).fields
        )
        self.delay = delay
        self.first_proposal = None
        self.lock = threading.Lock()

    def generate(self, messages, *, proposal, audit=False, **kwargs):
        from wasel_core.intake.semantic import AUDIT_FIELDS

        if proposal:
            with self.lock:
                if self.first_proposal is not None:
                    self.first_proposal()
                    self.first_proposal = None
        time.sleep(self.delay)
        if not proposal and not audit:
            return {"content": "Noted. Anything else?"}, {}
        raw = json.loads(messages[-1]["content"])
        if audit:
            request = raw.get("request", raw)
            response = {
                "input_fingerprint": request["input_fingerprint"],
                "fields": [
                    {
                        "field": name,
                        "verdict": "supported",
                        "source": "trusted_context",
                        "evidence": [],
                        "explanation": "Scripted fixture verdict",
                    }
                    for name in AUDIT_FIELDS
                ],
                "omissions": [],
            }
            return {"content": json.dumps(response)}, {}
        raw = raw.get("semantic_request", raw)
        context = expand(raw["request"], raw["shared_values"], raw["reference_key"])
        conversation = context["conversation"]
        merchant = [item for item in conversation if item["role"] == "merchant"]
        latest = merchant[-1]
        answer = {"changes": [], "response_language": "en"}
        if latest["text"] == APPROVAL:
            summary = next(
                item["id"] for item in reversed(conversation) if item["id"].startswith("summary-")
            )
            answer.update(
                review_decision="approve",
                review_reference=summary.removeprefix("summary-"),
                review_evidence=[{"message_id": latest["id"], "excerpt": APPROVAL}],
            )
        else:
            for field, value, line, excerpt in self.fields:
                source = next(
                    (item["id"] for item in merchant if line in item["text"].splitlines()), None
                )
                if source:
                    answer["changes"].append(
                        {
                            "field": field,
                            "value": value,
                            "kind": "addition",
                            "evidence": [{"message_id": source, "excerpt": excerpt}],
                        }
                    )
            if FINISHED in latest["text"].splitlines():
                answer.update(
                    intent="finished",
                    intent_evidence=[{"message_id": latest["id"], "excerpt": FINISHED}],
                )
        return {
            "tool_calls": [
                {
                    "id": "load-script",
                    "function": {"name": "propose_order_changes", "arguments": json.dumps(answer)},
                }
            ]
        }, {}


class CaseModel:
    def __init__(self):
        self.armed = threading.Event()
        self.asked = set()

    async def complete(self, messages, context):
        target, question = (
            ("parcel_holder", WAKE_QUESTION) if self.armed.is_set() else ("merchant", SEED_QUESTION)
        )
        step = {
            "notes": [{"text": "Nothing known yet.", "kind": "unknown", "refs": []}],
            "ledger": [],
            "thinking": "Scripted fixture decision.",
            "next": "wait",
        }
        if target not in self.asked:
            self.asked.add(target)
            step.update(
                next="ask",
                ask=[
                    {
                        "to": target,
                        "kind": "question",
                        "about": "what happened",
                        "question": question,
                        "answers": [
                            {
                                "answer": "The customer was away.",
                                "changes": "cause",
                                "how": "Cause.",
                            },
                            {"answer": "I don't know.", "changes": "nothing", "how": "No change."},
                        ],
                    }
                ],
            )
        return json.dumps(step)


class CaseTranslation:
    async def complete(self, messages, context):
        return json.dumps({"arabic_text": "ماذا حدث أثناء محاولة التسليم؟"})


def settings_for(args, port, supports_workers):
    examples = args.source / "examples"
    accounts = json.loads((examples / "accounts.json").read_text(encoding="utf-8"))
    for index in range(1, args.merchants + 1):
        merchant = Merchant(index)
        accounts["merchants"].append(
            {"merchant_id": merchant.merchant_id, "display_name": merchant.name, "defaults": {}}
        )
        accounts["accounts"].append(
            {
                "actor_reference": merchant.sender,
                "actor_id": f"{merchant.merchant_id}-actor",
                "entry_mode": "merchant",
                "merchant_ids": [merchant.merchant_id],
            }
        )
    write_json(args.folder / "accounts.json", accounts)
    paths = {
        "application_database": args.folder / "wasel.sqlite3",
        "simulator_database": args.folder / "simulator.sqlite3",
        "accounts_file": args.folder / "accounts.json",
        "scenarios_file": examples / "scenarios.json",
        "geography_file": examples / "geography.json",
    }
    text = (examples / "simulator.toml").read_text(encoding="utf-8")
    for key, path in paths.items():
        setting = f"{key} = {json.dumps(path.as_posix())}"
        text, found = re.subn(
            rf"^{key} = .*",
            lambda _, setting=setting: setting,
            text,
            flags=re.MULTILINE,
        )
        if found != 1:
            raise ValueError(f"Missing or repeated simulator setting {key}")
    lines = [
        "[service]",
        f"port = {port}",
        f"worker_seconds = {WORKER_INTERVAL}",
        f"coordination_seconds = {WORKER_INTERVAL}",
        'coordination_actor = "fixture-coordination-sender"',
        f"coordination_merchants = [{json.dumps(CASE_MERCHANT)}]",
    ]
    if supports_workers:
        lines += [
            f"max_turn_workers = {args.turn_workers}",
            f"max_coordination_workers = {args.coordination_workers}",
        ]
    lines += ["[service.bursts]", f"wait_seconds = {BURST_WAIT}", "longest_seconds = 3"]
    path = args.folder / "settings.toml"
    path.write_text(text.rstrip() + "\n\n" + "\n".join(lines) + "\n", encoding="utf-8")
    return path


def seed_case(service, channel, folder, model):
    from wasel_core.domain.coordination import CaseDeadline, DeadlineKind
    from wasel_runtime.test_chat import TestChat

    chat = TestChat(service, channel)
    portal = chat.control("website_order", {"merchant": CASE_MERCHANT}).split()[2]
    chat.control("delay", {"number": portal, "reason": "No Answer"})
    store = service.coordinator.store
    (case,) = store.cases_for_order(CASE_MERCHANT, portal)

    def wake():
        model.armed.set()
        now = service.clock()
        due_at = time.time()
        marker, created = store.schedule_deadline(
            CASE_MERCHANT,
            CaseDeadline(
                case_id=case.case_id,
                kind=DeadlineKind.WAKE,
                due_at=now,
                created_at=now,
                note="service_load_fixture",
            ),
        )
        if not created:
            raise RuntimeError("Fixture did not create a new due coordination wake")
        write_json(folder / "wake.json", {"id": str(marker.deadline_id), "due_at": due_at})

    return portal, wake


def create_fixture(args, port, secret):
    sys.path.insert(0, str(args.source / "src"))

    from wasel_core.coordination.investigation.agent import ModelCalls, investigation_coordinator
    from wasel_core.geography.execution import GeographicLimits
    from wasel_core.memory.database import SQLiteDatabase
    from wasel_runtime.channel import LocalChannel
    from wasel_runtime.http import create_app
    from wasel_runtime.service import Service
    from wasel_runtime.settings import ServiceSettings, load_settings
    from wasel_runtime.simulator.state import SimulatorState

    supports_workers = "max_turn_workers" in ServiceSettings.model_fields
    settings = load_settings(settings_for(args, port, supports_workers))
    SQLiteDatabase.initialize(settings.application_database, dataset="synthetic")
    SimulatorState.initialize(settings.simulator_database)
    channel = LocalChannel(SQLiteDatabase(settings.application_database, dataset="synthetic"))
    order_model = OrderModel(args.merchants, args.delay)
    case_model = CaseModel()

    def coordinator(store, messaging, company, policy, clock):
        return investigation_coordinator(
            store,
            messaging,
            company,
            policy,
            clock,
            actor_reference="fixture-coordination-sender",
            calls=ModelCalls({"decide": case_model, "translate": CaseTranslation()}),
            limits=GeographicLimits(model_attempts=50, total_seconds=60),
            allowance=None,
        )

    service = Service(settings, endpoint=order_model, messaging=channel, coordinator=coordinator)
    portal, order_model.first_proposal = seed_case(service, channel, args.folder, case_model)
    launch = {"port": port, "portal_order": portal, "worker_settings_supported": supports_workers}
    return create_app(service, secret=secret, channel=channel), launch


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("merchants", type=int)
    parser.add_argument("delay", type=float)
    parser.add_argument("turn_workers", type=int)
    parser.add_argument("coordination_workers", type=int)
    args = parser.parse_args()

    import uvicorn

    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]
        app, launch = create_fixture(args, port, os.environ["WASEL_LOAD_LOCAL_SECRET"])
        server = uvicorn.Server(
            uvicorn.Config(app, log_level="warning", timeout_graceful_shutdown=5)
        )

        def stop_on_eof():
            sys.stdin.buffer.read()
            server.should_exit = True

        stop = threading.Thread(target=stop_on_eof, daemon=True)
        stop.start()
        write_json(args.folder / "launch.json", launch)
        server.run(sockets=[listener])


if __name__ == "__main__":
    main()

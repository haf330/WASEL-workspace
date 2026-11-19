"""Exercise the SV64 coordination cap and durable reply handoff over local HTTP."""

import argparse
import asyncio
import json
import os
import sys
import tempfile
import threading
import time
import traceback
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path

from check import LOCK_FAILURE, read_json
from offline_service import (
    CaseTranslation,
    OrderModel,
    schedule_wake,
    seed_saturation,
    serve_fixture,
    settings_for,
    write_json,
)
from run import HERE, WORKSPACE, ServiceRun, archive_revision, send_details, wait_for
from workload import (
    APPROVAL,
    CASE_MERCHANT,
    CASE_SENDER,
    GREETING,
    SUMMARY,
    WAKE_NOTE,
    Merchant,
)

SEED = "What happened on the delivery attempt?"
FOLLOW_UP = "When can you try delivery again?"
REPLY_REASON = "reply_from_parcel_holder"
RECEIPT = "Your order is confirmed. Order number: "
SCHEDULED = 5
REPLIES = 3
MERCHANTS = 2


class CaseScript:
    def __init__(self, current):
        self.current = current

    async def complete(self, messages, context):
        from wasel_core.coordination.investigation.agent import case_file_content

        case = case_file_content(messages)
        follow_up = case["wake"]["reason"] in (WAKE_NOTE, REPLY_REASON, "reply")
        question = FOLLOW_UP if follow_up else SEED
        starting_driver = self.current.index > SCHEDULED
        target = "parcel_holder" if follow_up or starting_driver else "merchant"
        asked = any(question in message["text"] and "to" in message for message in case["messages"])
        step = {
            "notes": [{"text": "Timing is unknown.", "kind": "unknown", "refs": []}],
            "ledger": [],
            "thinking": "Scripted fixture decision.",
            "next": "wait",
        }
        if not asked:
            step.update(
                next="ask",
                ask=[
                    {
                        "to": target,
                        "kind": "question",
                        "about": "the next attempt" if follow_up else "what happened",
                        "question": question,
                        "answers": [
                            {
                                "answer": "Tomorrow.",
                                "changes": "report",
                                "how": "Changes timing.",
                            },
                            {
                                "answer": "I don't know.",
                                "changes": "nothing",
                                "how": "No change.",
                            },
                        ],
                    }
                ],
            )
        return json.dumps(step)


class ConfirmationScript:
    async def complete(self, messages, context):
        return '{"status":"not_addressed","corrections":[]}'


class CaseProbe:
    """Observe entry/exit of the real case agent, independently of the worker counters."""

    def __init__(self, args):
        self.args = args
        self.lock = threading.Lock()
        self.active = 0

    def record(self, wake, change):
        with self.lock:
            self.active += change
            with (self.args.folder / "case-execution.jsonl").open("a", encoding="utf-8") as log:
                log.write(
                    json.dumps(
                        {
                            "at": time.time(),
                            "pid": os.getpid(),
                            "case_id": str(wake.case.case_id),
                            "number": wake.case.company_order_number,
                            "reason": wake.reason,
                            "thread": threading.current_thread().name,
                            "change": change,
                            "active": self.active,
                        }
                    )
                    + "\n"
                )

    async def run(self, agent, wake):
        self.record(wake, 1)
        try:
            if not self.args.resume and wake.reason in (
                WAKE_NOTE,
                REPLY_REASON,
                "reply",
            ):
                deadline = time.monotonic() + 90
                while not (self.args.folder / "release").exists():
                    if time.monotonic() >= deadline:
                        raise TimeoutError("Parent did not release the case fixture")
                    await asyncio.sleep(0.02)
            return await agent(wake)
        finally:
            self.record(wake, -1)


def create_fixture(args, port, secret, *, scheduled=True, observe=None):
    sys.path.insert(0, str(args.source / "src"))
    from wasel_core.coordination.investigation.agent import (
        ModelCalls,
        investigation_coordinator,
    )
    from wasel_core.geography.execution import GeographicLimits
    from wasel_core.memory.database import SQLiteDatabase
    from wasel_runtime.channel import LocalChannel
    from wasel_runtime.http import create_app
    from wasel_runtime.service import Service
    from wasel_runtime.settings import load_settings
    from wasel_runtime.simulator.state import SimulatorState

    args.wakes = SCHEDULED  # Let the shared settings fixture exercise the 8/4 defaults.
    path = args.folder / "settings.toml" if args.resume else settings_for(args, port, True)
    settings = load_settings(path)
    if not args.resume:
        SQLiteDatabase.initialize(settings.application_database, dataset="synthetic")
        SimulatorState.initialize(settings.simulator_database)
    channel = LocalChannel(SQLiteDatabase(settings.application_database, dataset="synthetic"))
    probe = CaseProbe(args)
    current = threading.local()

    def coordinator(store, messaging, company, policy, clock):
        result = investigation_coordinator(
            store,
            messaging,
            company,
            policy,
            clock,
            actor_reference="fixture-coordination-sender",
            calls=ModelCalls(
                {
                    "decide": CaseScript(current),
                    "translate": CaseTranslation(),
                    "read_confirmation": ConfirmationScript(),
                }
            ),
            limits=GeographicLimits(model_attempts=20, total_seconds=30),
            allowance=None,
        )
        agent = result.agent.run

        async def run(wake):
            current.index = int(wake.case.company_order_number.rsplit("-", 1)[1])
            return await probe.run(agent, wake)

        result.agent.run = run
        return result

    service = Service(
        settings,
        endpoint=OrderModel(args.merchants, args.delay),
        messaging=channel,
        coordinator=coordinator,
    )
    launch = {
        "port": port,
        "pid": os.getpid(),
        "resumed": args.resume,
        "application_database": str(settings.application_database),
        "simulator_database": str(settings.simulator_database),
    }
    if not args.resume:
        orders = seed_saturation(service, SCHEDULED + REPLIES)
        launch["replies"] = orders[SCHEDULED:]
    if not args.resume and scheduled:
        # Populate the fifth deadline after the pool is full via the first order approval.
        start = service.clock()
        scheduled = [schedule_wake(service, order, start) for order in orders[: SCHEDULED - 1]]
        arm = threading.Lock()

        def schedule_extra():
            with arm:
                if not (args.folder / "extra-wake.json").exists():
                    extra = schedule_wake(service, orders[SCHEDULED - 1], service.clock())
                    write_json(args.folder / "extra-wake.json", extra)

        service.endpoint.on_approval = schedule_extra
        launch.update(scheduled=scheduled, extra=orders[SCHEDULED - 1])
    if observe is not None:
        observe(service)
    return create_app(service, secret=secret, channel=channel), launch


class ReplyRun(ServiceRun):
    fixture_script = HERE / "reply_cap.py"

    def start_phase(self, *, resume=False):
        self.start("--child", *(("--resume",) if resume else ()))
        launch = self.report["launcher"]
        assert launch["pid"] == self.process.pid and launch["resumed"] == resume, launch
        return launch

    def executions(self):
        # A sample can land during the final line's write.
        raw = (self.folder / "case-execution.jsonl").read_text(encoding="utf-8")
        return [json.loads(line) for line in raw.splitlines(keepends=True) if line.endswith("\n")]

    def attribution(self):
        return self.sql(
            "wasel.sqlite3",
            "SELECT m.dedupe_key, t.channel || ':' || t.recipient_reference, "
            "l.case_id, json_extract(m.payload,'$.text') "
            "FROM coordination_messages m JOIN coordination_threads t USING (thread_id) "
            "LEFT JOIN coordination_message_cases l "
            "ON l.message_id=m.message_id WHERE m.direction='inbound' ORDER BY m.dedupe_key",
        )

    def wakes(self):
        return self.sql(
            "wasel.sqlite3",
            "SELECT deadline_id, case_id, due_at, state, json_extract(payload,'$.note'), "
            "json_extract(payload,'$.resolved_at') FROM coordination_deadlines WHERE kind='wake' "
            "ORDER BY due_at, rowid",
        )


def reply_events(orders):
    return [
        {
            "kind": "text",
            "sender": order["recipient"].removeprefix("whatsapp:"),
            "message_id": f"reply-cap-{index}",
            "text": text,
        }
        for index, (order, text) in enumerate(
            zip(
                orders,
                (
                    "The customer was away.",
                    "Nobody answered the door.",
                    "The shop was closed.",
                ),
                strict=True,
            ),
            start=1,
        )
    ]


def exercise(run, *, restart):
    report = run.report
    launch = run.start_phase()
    orders = launch["scheduled"] + [launch["extra"]] + launch["replies"]
    merchants = [Merchant(index) for index in range(1, MERCHANTS + 1)]
    events = reply_events(launch["replies"])
    write_json(
        run.folder / "expected.json",
        {
            "orders": [merchant.expected_order() for merchant in merchants],
            "cases": orders,
            "replies": events,
        },
    )
    original_pid = run.process.pid
    scheduled_ids = {order["case_id"] for order in launch["scheduled"]}

    def full_pool():
        health = run.sample()
        entries = [
            row for row in run.executions() if row["reason"] == WAKE_NOTE and row["change"] == 1
        ]
        if {row["case_id"] for row in entries} == scheduled_ids:
            assert health["max_turn_workers"] == 8 and health["max_coordination_workers"] == 4
            if health["active_coordination_workers"] == 4:
                return health
        return None

    report["initial_saturation"] = wait_for("four executing scheduled cases", 20, full_pool)
    for order in launch["replies"]:
        assert len(run.containing(order["recipient"].removeprefix("whatsapp:"), SEED)) == 1, order
    assert len(run.containing(CASE_SENDER, SEED)) == SCHEDULED
    with ThreadPoolExecutor(max_workers=REPLIES + MERCHANTS) as senders:
        inbound = [senders.submit(run.post_event, event) for event in events]
        for merchant in merchants:
            report["inputs"].append(run.event(merchant, "menu", kind="menu", menu="order"))
            report["inputs"].extend(send_details(run, merchant))
        report["inputs"].extend(future.result() for future in inbound)

    def summarize():
        run.sample()
        return all(run.containing(merchant.sender, SUMMARY) for merchant in merchants) or None

    wait_for("unrelated orders to get summaries while cases are held", 20, summarize)
    for merchant in merchants:
        report["inputs"].append(run.event(merchant, "approve", kind="text", text=APPROVAL))

    def checkpoint():
        health = run.sample()
        attribution = run.attribution()
        extra_file = run.folder / "extra-wake.json"
        if (
            len(attribution) != REPLIES
            or not extra_file.exists()
            or health["jobs"] != {"done": MERCHANTS}
            or any(not run.containing(merchant.sender, RECEIPT) for merchant in merchants)
        ):
            return None
        extra = read_json(extra_file)
        wakes = [row for row in run.wakes() if row[3] == "pending"]
        if len(wakes) != len(orders) or health["pending_coordination_wakes"] != len(wakes):
            return None
        if any(datetime.fromisoformat(row[2]) > datetime.now(UTC) for row in wakes):
            return None
        return {
            "pid": original_pid,
            "at": datetime.now(UTC).isoformat(),
            "health": health,
            "attribution": attribution,
            "due_wakes": wakes,
            "extra_wake": extra,
            "case_entries": [
                row
                for row in run.executions()
                if row["change"] == 1 and row["reason"] in (WAKE_NOTE, REPLY_REASON, "reply")
            ],
            "shipments": run.evidence()["shipments"],
            "accepted_replies": [item for item in report["inputs"] if item["event"] in events],
            "follow_ups": [item for item in report["replies"] if FOLLOW_UP in item["text"]],
        }

    state = wait_for("accepted replies, due wakes and completed orders", 20, checkpoint)
    state["replayed_event"] = events[0]
    (state["replayed_event_attribution"],) = [
        row for row in state["attribution"] if row[0] == events[0]["message_id"]
    ]
    (state["replayed_event_wake"],) = [
        row for row in state["due_wakes"] if row[1] == launch["replies"][0]["case_id"]
    ]
    state["replayed_event_inbound"] = run.sql(
        "wasel.sqlite3",
        "SELECT dedupe_key, person FROM topic_inbound WHERE dedupe_key=?",
        (events[0]["message_id"],),
    )
    report["checkpoint"] = state
    write_json(run.folder / "checkpoint.json", state)
    assert not state["follow_ups"], state
    assert all(item["route"] == "held" for item in state["accepted_replies"]), state
    assert state["replayed_event_inbound"] == [
        (events[0]["message_id"], launch["replies"][0]["recipient"])
    ]
    excess_waited = {row["case_id"] for row in state["case_entries"]} == scheduled_ids
    if restart:
        assert excess_waited, "Reply cases entered while all four slots were held"
        assert state["health"]["active_turn_workers"] == 0, state["health"]
        assert state["replayed_event_wake"][4] == REPLY_REASON
        report["kill_returncode"] = run.close(abrupt=True)
        assert report["kill_returncode"]
        assert run.attribution() == state["attribution"]
        assert [row for row in run.wakes() if row[3] == "pending"] == state["due_wakes"]
        assert run.evidence()["shipments"] == state["shipments"]
        fresh = run.start_phase(resume=True)
        assert fresh["pid"] != original_pid
        for key in ("application_database", "simulator_database"):
            assert fresh[key] == launch[key]
        report["replays"] = [run.post_event(event) for event in events[:1]]
        assert report["replays"][0]["route"] == "duplicate", report["replays"]
    else:
        (run.folder / "release").touch()

    def drained():
        health = run.sample()
        if any(
            health[key]
            for key in (
                "active_coordination_workers",
                "pending_coordination_wakes",
                "active_turn_workers",
                "pending_burst_people",
            )
        ):
            return None
        return health

    report["final_health"] = wait_for("both queues to drain", 25, drained)
    execution_peak = max(row["active"] for row in run.executions())
    health_peak = max(row["active_coordination_workers"] for row in report["worker_samples"])
    report["peaks"] = {"actual": execution_peak, "health": health_peak}
    reconcile(run, orders, merchants, events, state, restart)
    assert excess_waited and execution_peak == health_peak == 4, (
        f"Coordination cap exceeded: actual peak {execution_peak}, /health peak {health_peak}"
    )
    assert all(
        0 <= sample["active_turn_workers"] <= sample["max_turn_workers"] == 8
        for sample in report["worker_samples"]
    )
    assert state["health"]["active_turn_workers"] == 0, state["health"]


def reconcile(run, orders, merchants, events, state, restart):
    expected = [
        (event["message_id"], order["recipient"], order["case_id"], event["text"])
        for order, event in zip(orders[SCHEDULED:], events, strict=True)
    ]
    assert run.attribution() == expected
    wants = {order["recipient"]: [FOLLOW_UP] for order in orders[:SCHEDULED]}
    wants.update({order["recipient"]: [SEED, FOLLOW_UP] for order in orders[SCHEDULED:]})
    wants[f"whatsapp:{CASE_SENDER}"] = [SEED] * SCHEDULED
    wants.update({f"whatsapp:{m.sender}": [GREETING, SUMMARY, RECEIPT] for m in merchants})
    assert run.recipient_messages.keys() == wants.keys()
    for recipient, messages in run.recipient_messages.items():
        assert len(messages) == len(wants[recipient]), (recipient, messages)
        for message, phrase in zip(messages, wants[recipient], strict=True):
            assert phrase in message["text"], (recipient, message)
    for row in state["due_wakes"]:
        (resolved,) = [wake for wake in run.wakes() if wake[0] == row[0]]
        assert resolved[:3] == row[:3] and resolved[3] in ("fired", "cancelled") and resolved[-1]
        (order,) = [item for item in orders if item["case_id"] == row[1]]
        follow_up = run.recipient_messages[order["recipient"]][-1]
        assert datetime.fromisoformat(follow_up["sent_at"]) >= datetime.fromisoformat(row[2])

    saved = run.sql("simulator.sqlite3", "SELECT number, merchant, source, request FROM orders")
    assert Counter((n, m) for n, m, source, _ in saved if source == "portal") == Counter(
        (order["number"], CASE_MERCHANT) for order in orders
    )
    shipments = [
        (n, m, json.loads(request)["order"]) for n, m, source, request in saved if source == "wasel"
    ]
    assert len(shipments) == len(merchants)
    for merchant in merchants:
        (shipment,) = [item for item in shipments if item[1] == merchant.merchant_id]
        receipt = run.containing(merchant.sender, RECEIPT)[0]["text"]
        assert receipt.partition(RECEIPT)[2].split()[0] == shipment[0]
        assert all(
            shipment[2][field] == value
            for field, value in merchant.expected_order()["shipment_fields"].items()
        )
    due = run.sql(
        "wasel.sqlite3",
        "SELECT deadline_id FROM coordination_deadlines WHERE state='pending' AND due_at<=?",
        (datetime.now(UTC).isoformat(timespec="microseconds"),),
    )
    assert not due and not run.evidence()["pending_intake"]
    assert not LOCK_FAILURE.search((run.folder / "service.log").read_text(encoding="utf-8"))
    if restart:
        case_id = orders[SCHEDULED]["case_id"]
        starts = [
            row
            for row in run.executions()
            if row["case_id"] == case_id
            and row["change"] == 1
            and row["reason"] in (REPLY_REASON, "reply")
        ]
        assert len(starts) == 1 and starts[0]["pid"] == run.process.pid, starts
        assert starts[0]["reason"] == REPLY_REASON, starts
    run.report["reconciled"] = {
        "recipients": len(wants),
        "outbound": sum(map(len, wants.values())),
        "attributed_replies": len(expected),
        "shipments": len(shipments),
        "resolved_wakes": len(state["due_wakes"]),
        "unresolved_due": len(due),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--app", default="HEAD", help="Git revision in WASEL to archive")
    parser.add_argument("--working-tree", action="store_true", help="Test uncommitted app changes")
    parser.add_argument("--mode", choices=("control", "restart", "both"), default="both")
    args = parser.parse_args()
    args.merchants, args.turn_workers, args.coordination_workers = MERCHANTS, 8, 4
    args.delay, args.timeout = 0.05, 35
    scratch = WORKSPACE / "scratch" / "service-load"
    scratch.mkdir(parents=True, exist_ok=True)
    root = Path(tempfile.mkdtemp(prefix="reply-cap-", dir=scratch))
    print(f"Evidence: {root}", flush=True)
    if args.working_tree:
        sha, source = "working tree", WORKSPACE / "WASEL"
    else:
        sha, source = archive_revision(WORKSPACE / "WASEL", args.app, root)
    failed = False
    for mode in ("control", "restart") if args.mode == "both" else (args.mode,):
        folder = root / mode
        folder.mkdir()
        report = {
            "app": sha,
            "mode": mode,
            "inputs": [],
            "replies": [],
            "worker_samples": [],
            "errors": [],
        }
        run = ReplyRun(folder, source, args, report)
        try:
            exercise(run, restart=mode == "restart")
        except Exception as error:  # noqa: BLE001 - Preserve evidence even if a check fails.
            report["errors"].append(traceback.format_exc())
            print(f"{mode}: {type(error).__name__}: {str(error)!a}", flush=True)
        finally:
            (folder / "release").touch()
            run.close()
            write_json(folder / "report.json", report)
        failed |= bool(report["errors"])
        print(f"{mode}: peaks={report.get('peaks')} reconciled={report.get('reconciled')}")
    return int(failed)


def child(factory=create_fixture):
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("merchants", type=int)
    parser.add_argument("delay", type=float)
    parser.add_argument("turn_workers", type=int)
    parser.add_argument("coordination_workers", type=int)
    parser.add_argument("--child", action="store_true")
    parser.add_argument("--resume", action="store_true")
    parser.set_defaults(stream=None)
    args = parser.parse_args()
    serve_fixture(args, factory)


if __name__ == "__main__":
    sys.exit(child() if "--child" in sys.argv else main())

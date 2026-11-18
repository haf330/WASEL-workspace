"""Reconcile a stopped run using its manifest, saved observations and read-only SQLite."""

import argparse
import json
import re
import sqlite3
from collections import Counter, defaultdict
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

from workload import (
    ACKNOWLEDGMENT,
    CASE_MERCHANT,
    CASE_SENDER,
    GREETING,
    RECEIPT,
    SEED_QUESTION,
    SUMMARY,
    WAKE_NOTE,
    WAKE_QUESTION,
)

POOLS = (
    ("active_turn_workers", "max_turn_workers", "pending_burst_people", "turn_workers"),
    (
        "active_coordination_workers",
        "max_coordination_workers",
        "pending_coordination_wakes",
        "coordination_workers",
    ),
)
LOCK_FAILURE = re.compile(
    r"database (?:table |schema )?is locked|SQLITE_(?:BUSY|LOCKED)", re.IGNORECASE
)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sql(path, query, values=()):
    with closing(sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True)) as connection:
        return connection.execute(query, values).fetchall()


def reconcile(folder, report):
    expected = read_json(folder / "expected.json")
    app = folder / "wasel.sqlite3"
    simulator = folder / "simulator.sqlite3"
    errors = []
    events = {
        event["message_id"]: (order["recipient"], event)
        for order in expected["orders"]
        for event in order["events"]
    }
    inbound = dict(sql(app, "SELECT dedupe_key, person FROM topic_inbound"))
    if inbound != {key: recipient for key, (recipient, _) in events.items()}:
        errors.append("Durable inbound event IDs or senders differ from the manifest")
    originals = Counter(
        json.dumps(record["event"], sort_keys=True)
        for record in report["inputs"]
        if record["route"] != "duplicate"
    )
    if originals != Counter(json.dumps(event, sort_keys=True) for _, event in events.values()):
        errors.append("Accepted original event payloads differ from the manifest")
    if any(
        record["route"] != "duplicate"
        or events.get(record["event"]["message_id"], (None, None))[1] != record["event"]
        for record in report.get("replays", [])
    ):
        errors.append("Unexpected replay payload or replay accepted as a new event")

    messages = defaultdict(list)
    for recipient, request, sent_at in sql(
        app, "SELECT recipient, request, sent_at FROM channel_sent ORDER BY sequence"
    ):
        messages[recipient].append((json.loads(request)["text"], sent_at))
    shipments = defaultdict(list)
    portal = []
    for number, merchant, source, request in sql(
        simulator, "SELECT number, merchant, source, request FROM orders"
    ):
        if source == "wasel":
            shipments[merchant].append((number, json.loads(request)["order"]))
        else:
            portal.append((number, merchant, source))
    if Counter(portal) != Counter(
        (wake["number"], CASE_MERCHANT, "portal") for wake in expected["wakes"]
    ):
        errors.append("Portal orders differ from the manifest")

    for order in expected["orders"]:
        merchant, recipient = order["merchant"], order["recipient"]
        saved = shipments.pop(merchant, [])
        numbers = [number for number, _ in saved]
        if len(saved) != 1:
            errors.append(f"{merchant}: expected one shipment, found {numbers}")
        elif any(
            saved[0][1].get(field) != value for field, value in order["shipment_fields"].items()
        ):
            errors.append(f"{merchant}: shipment details differ from the expected order")
        texts = [text for text, _ in messages.pop(recipient, [])]
        stages = [GREETING, SUMMARY, ACKNOWLEDGMENT, RECEIPT]
        if len(texts) != len(stages) or any(
            stage not in text for stage, text in zip(stages, texts, strict=True)
        ):
            errors.append(f"{recipient}: expected greeting, summary, acknowledgment and receipt")
        else:
            if not all(excerpt in texts[1] for excerpt in order["summary_excerpts"]):
                errors.append(f"{recipient}: summary does not match the expected order")
            if texts[-1].partition(RECEIPT)[2].split()[:1] != numbers:
                errors.append(f"{recipient}: receipt does not match its shipment")
    if shipments:
        errors.append(f"Unexpected shipments for {sorted(shipments)}")

    questions = [text for text, _ in messages.pop(f"whatsapp:{CASE_SENDER}", [])]
    deadlines = {
        key: (case_id, due_at, state, json.loads(payload)["resolved_at"])
        for key, case_id, due_at, state, payload in sql(
            app,
            "SELECT deadline_id, case_id, due_at, state, payload "
            "FROM coordination_deadlines WHERE kind='wake' AND json_extract(payload,'$.note')=?",
            (WAKE_NOTE,),
        )
    }
    if len(questions) != len(expected["wakes"]):
        errors.append("Wrong number of coordination setup questions")
    for wake in expected["wakes"]:
        number, recipient = wake["number"], wake["recipient"]
        if sum(SEED_QUESTION in text and number in text for text in questions) != 1:
            errors.append(f"{number}: expected one coordination setup question")
        delivered = messages.pop(recipient, [])
        if len(delivered) != 1 or any(
            WAKE_QUESTION not in text or number not in text for text, _ in delivered
        ):
            errors.append(f"{recipient}: expected one wake reply for {number}")
        case_id, due_at, state, resolved = deadlines.pop(wake["id"], (None,) * 4)
        if (
            case_id != wake["case_id"]
            or state not in {"cancelled", "fired"}
            or not resolved
            or (
                "due_at" in wake
                and datetime.fromisoformat(due_at) != datetime.fromisoformat(wake["due_at"])
            )
            or any(
                datetime.fromisoformat(sent_at) < datetime.fromisoformat(due_at)
                for _, sent_at in delivered
            )
        ):
            errors.append(f"{wake['id']}: expected a resolved wake delivered after its due time")
    if deadlines:
        errors.append(f"Unexpected wake markers: {sorted(deadlines)}")
    if messages:
        errors.append(f"Unexpected replies to {sorted(messages)}")
    if sql(app, "SELECT COUNT(*) FROM topic_pending")[0][0]:
        errors.append("Intake messages remain queued")
    samples = report["worker_samples"]
    if (
        samples
        and sql(
            app,
            "SELECT COUNT(*) FROM coordination_deadlines WHERE state='pending' AND due_at<=?",
            (datetime.fromtimestamp(samples[-1]["at"], UTC).isoformat(timespec="microseconds"),),
        )[0][0]
    ):
        errors.append("Due coordination deadlines remain queued")

    if not samples or any(
        sample.get(limit) != expected["limits"][setting]
        or not 0 <= sample.get(active, -1) <= expected["limits"][setting]
        for sample in samples
        for active, limit, _, setting in POOLS
    ):
        errors.append("Worker samples missing or worker limit breached")
    if any(sample.get("lock_wait_failures") != 0 for sample in samples) or LOCK_FAILURE.search(
        (folder / "service.log").read_text(encoding="utf-8", errors="replace")
    ):
        errors.append("Service reported a lock failure or omitted lock counters")
    return {
        "events": len(inbound),
        "messages": sql(app, "SELECT COUNT(*) FROM channel_sent")[0][0],
        "shipments": sql(simulator, "SELECT COUNT(*) FROM orders WHERE source='wasel'")[0][0],
        "expected_wakes": len(expected["wakes"]),
        "worker_samples": len(samples),
        "errors": errors,
    }


def check(folder, report):
    try:
        return reconcile(folder, report)
    except (OSError, sqlite3.Error, KeyError, ValueError) as error:
        return {"errors": [f"Could not reconcile saved evidence: {type(error).__name__}: {error}"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    result = check(args.folder, read_json(args.folder / "result.json"))
    print(json.dumps(result, indent=2))
    return bool(result["errors"])


if __name__ == "__main__":
    raise SystemExit(main())

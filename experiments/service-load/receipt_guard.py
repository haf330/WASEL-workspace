"""Compare paired merchant receipt latency under concurrent reply and scheduled-wake load."""

import argparse
import json
import subprocess
import sys
import tempfile
import time
import traceback
from concurrent.futures import ThreadPoolExecutor
from contextvars import ContextVar
from datetime import datetime
from math import ceil
from pathlib import Path

import reply_cap as cap
import reply_latency as latency
from offline_service import write_json
from run import HERE, WORKSPACE, archive_revision, send_details, timestamp, wait_for
from workload import APPROVAL, SUMMARY, WAKE_NOTE, Merchant

MERCHANTS = 8
MARGIN = 0.250
STAGES = (
    "receipt",
    "burst_wait",
    "approval_processing",
    "completion",
    "worker_queue",
    "job_before_shipment",
    "shipment_create",
    "shipment_to_receipt",
    "summary",
)


class ReceiptRun(cap.ReplyRun):
    fixture_script = HERE / "receipt_guard.py"


def fixture(args, port, secret):
    def observe(service):
        record = latency.instrument(service, args.folder / "spans.jsonl")
        service_approval = service.endpoint.on_approval
        event_context = ContextVar("approval_event", default=None)
        turn = service.door._timed
        enqueue = service.jobs.enqueue
        execute_job = service.jobs._run
        create_order = service.company.create_order

        def release_on_approval():
            service_approval()
            (args.folder / "release").touch()

        async def timed_turn(person, group, received, event):
            if not event.dedupe_key.endswith("-approve"):
                return await turn(person, group, received, event)
            started = time.time()
            token = event_context.set(event.dedupe_key)
            try:
                result = await turn(person, group, received, event)
                record("approval_turn", event.dedupe_key, started, outcome=result.route)
                return result
            finally:
                event_context.reset(token)

        def timed_enqueue(key, language="en"):
            started = time.time()
            enqueue(key, language)
            record("enqueue", event_context.get(), started, draft=str(key.draft_id))

        async def timed_job(job):
            started = time.time()
            try:
                return await execute_job(job)
            finally:
                record("job", job["id"], started, phase=job["phase"])

        async def timed_create(request):
            started = time.time()
            result = await create_order(request)
            record(
                "shipment",
                str(request.submission_reference),
                started,
                number=result.company_order_number,
            )
            return result

        service.endpoint.on_approval = release_on_approval
        service.door._timed = timed_turn
        service.jobs.enqueue = timed_enqueue
        service.jobs._run = timed_job
        service.company.create_order = timed_create

    return cap.create_fixture(args, port, secret, observe=observe)


def exercise(run, merchants):
    launch = run.start_phase()
    scheduled = launch["scheduled"] + [launch["extra"]]
    replies = cap.reply_events(launch["replies"])
    inputs = run.report["inputs"]
    write_json(
        run.folder / "expected.json",
        {
            "orders": [m.expected_order() for m in merchants],
            "replies": replies,
            "scheduled": scheduled,
        },
    )

    def full_pool():
        health = run.sample()
        assert (health["max_turn_workers"], health["max_coordination_workers"]) == (8, 4)
        return health if health["active_coordination_workers"] == 4 else None

    run.report["initial_saturation"] = wait_for("four held due wakes", 30, full_pool)
    for merchant in merchants:
        inputs.append(run.event(merchant, "menu", kind="menu", menu="order"))
    with ThreadPoolExecutor(max_workers=MERCHANTS) as senders:
        for batch in senders.map(lambda merchant: send_details(run, merchant), merchants):
            inputs.extend(batch)

        def summarized():
            run.sample()
            return all(run.containing(m.sender, SUMMARY) for m in merchants) or None

        wait_for("merchant summaries", 30, summarized)
        # Send four approvals alongside reply attribution and held scheduled wakes.
        # The first approval model call adds a fifth due wake and releases the gate.
        for event in replies:
            inputs.append(run.post_event(event))
        approvals = [m.event("approve", kind="text", text=APPROVAL) for m in merchants]
        inputs.extend(senders.map(run.post_event, approvals[: MERCHANTS // 2]))

        def reply_started():
            return next(
                (
                    row
                    for row in run.executions()
                    if row["reason"] == cap.REPLY_REASON and row["change"] == 1
                ),
                None,
            )

        # Start the remaining approvals while the reply case runs, even when the four
        # scheduled wakes take longer than the first merchant receipts.
        run.report["second_wave_trigger"] = wait_for(
            "first reply case execution", 30, reply_started
        )
        inputs.extend(senders.map(run.post_event, approvals[MERCHANTS // 2 :]))

    def drained():
        health = run.sample()
        if health["jobs"] != {"done": len(merchants)} or any(
            health[key]
            for key in (
                "active_turn_workers",
                "pending_burst_people",
                "active_coordination_workers",
                "pending_coordination_wakes",
            )
        ):
            return None
        return health

    run.report["final_health"] = wait_for("receipts and drained queues", 45, drained)
    run.close()
    timings = latency.samples(run)
    wake_ids = {order["id"] for order in scheduled} | {row["wake"] for row in timings}
    wakes = [row for row in run.wakes() if row[0] in wake_ids]
    assert len(wakes) == len(wake_ids) == cap.SCHEDULED + cap.REPLIES
    run.report["wakes"] = wakes
    cap.reconcile(
        run, scheduled + launch["replies"], merchants, replies, {"due_wakes": wakes}, False
    )
    assert max(row["active"] for row in run.executions()) == 4
    assert all(0 <= row["active_turn_workers"] <= 8 for row in run.report["worker_samples"])
    run.report["timings"] = timings


def merchant_samples(run, merchants):
    spans = [
        json.loads(line)
        for line in (run.folder / "spans.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    by_key = {}
    for span in spans:
        by_key.setdefault((span["kind"], span["key"]), []).append(span)
    job_rank = {
        span["key"]: index
        for index, span in enumerate(
            sorted((s for s in spans if s["kind"] == "job"), key=lambda s: s["start"]), 1
        )
    }

    def get(kind, key):
        (span,) = by_key[kind, key]
        return span

    output = []
    for merchant in merchants:
        sender, recipient = merchant.sender, f"whatsapp:{merchant.sender}"
        events = [row for row in run.report["inputs"] if row["event"]["sender"] == sender]
        details = min(row["sent_at"] for row in events if "-details-" in row["event"]["message_id"])
        key = merchant.event("approve")["message_id"]
        (approval,) = [row for row in events if row["event"]["message_id"] == key]
        assert approval["route"] == "held"
        ((person, saved_at),) = run.sql(
            "wasel.sqlite3",
            "SELECT person,recorded_at FROM topic_inbound WHERE dedupe_key=?",
            (key,),
        )
        assert person == recipient
        turn = get("approval_turn", key)
        enqueued = get("enqueue", key)
        draft = enqueued["draft"]
        worker = get("job", draft)
        ((submission,),) = run.sql(
            "wasel.sqlite3",
            "SELECT s.reference FROM submission_executions s JOIN jobs j ON j.id=s.draft_id "
            "WHERE j.id=? AND s.merchant_id=? AND j.merchant=s.merchant_id AND j.phase='done'",
            (draft, merchant.merchant_id),
        )
        ((number,),) = run.sql(
            "simulator.sqlite3",
            "SELECT number FROM orders WHERE reference=? AND merchant=? AND source='wasel'",
            (submission, merchant.merchant_id),
        )
        created = get("shipment", submission)
        assert created["number"] == number
        (summary,) = run.containing(sender, SUMMARY)
        (receipt,) = run.containing(sender, cap.RECEIPT)
        ((stored_recipient, stored_text, stored_at),) = run.sql(
            "wasel.sqlite3",
            "SELECT recipient,json_extract(request,'$.text'),sent_at FROM channel_sent "
            "WHERE provider_reference=?",
            (receipt["reference"],),
        )
        assert stored_recipient == receipt["recipient"] == recipient
        assert stored_text == receipt["text"] and stored_at == receipt["sent_at"]
        assert f"{cap.RECEIPT}{number}" in stored_text.splitlines()
        sent, delivered = approval["sent_at"], timestamp(receipt)
        accepted = datetime.fromisoformat(saved_at).timestamp()
        assert sent <= accepted <= turn["start"] <= enqueued["start"] <= turn["end"] <= delivered
        assert worker["start"] <= created["start"] <= created["end"] <= delivered
        output.append(
            {
                "approval": key,
                "draft": draft,
                "submission": submission,
                "shipment": number,
                "outbound": receipt["reference"],
                "recipient": recipient,
                "sent_at": sent,
                "job_rank": job_rank[draft],
                "delivered_at": delivered,
                "summary": timestamp(summary) - details,
                "receipt": delivered - sent,
                "burst_wait": turn["start"] - sent,
                "ingress": accepted - sent,
                "held_burst": turn["start"] - accepted,
                "approval_processing": turn["end"] - turn["start"],
                "completion": delivered - turn["end"],
                "worker_queue": worker["start"] - enqueued["end"],
                "job_before_shipment": created["start"] - worker["start"],
                "shipment_create": created["end"] - created["start"],
                "shipment_to_receipt": delivered - created["end"],
            }
        )

    def overlaps(span):
        return any(
            span["start"] < row["delivered_at"] and row["sent_at"] < span["end"] for row in output
        )

    reply_invocations = {row["invocation"] for row in run.report["timings"]}
    pressure = {
        kind: sum(overlaps(span) for span in spans if predicate(span))
        for kind, predicate in {
            "reply_attribution": lambda span: span["kind"] == "attribution",
            "reply_wake_details": lambda span: (
                span["kind"] == "company"
                and span["name"] == "read_order_details"
                and span["key"] in reply_invocations
            ),
            "due_wake": lambda span: span["kind"] == "wake" and span["reason"] == WAKE_NOTE,
        }.items()
    }
    run.report["overlap"] = pressure
    return output


def profile(root, args, source, sha, label):
    root.mkdir()
    report = {"app": sha, "inputs": [], "replies": [], "worker_samples": [], "errors": []}
    run = ReceiptRun(root, source, args, report)
    merchants = [Merchant(index) for index in range(1, MERCHANTS + 1)]
    try:
        exercise(run, merchants)
        report["merchant"] = merchant_samples(run, merchants)
        assert all(report["overlap"].values()), report["overlap"]
        for row in report["timings"]:
            assert row["attribution_details_reads"] == int(label == "baseline"), row
            assert row["wake_details_reads"] == 1, row
            assert row["models"] == ["read_confirmation", "decide"], row
    except Exception:
        report["errors"].append(traceback.format_exc())
        print(report["errors"][-1], flush=True)
    finally:
        (root / "release").touch()
        run.close()
        write_json(root / "report.json", report)
    return report


def summarize(rows, fields=STAGES):
    def nearest_rank(field):
        ordered = sorted(row[field] for row in rows)
        return {f"p{p}": ordered[ceil(len(ordered) * p / 100) - 1] for p in (50, 95)}

    return {field: nearest_rank(field) for field in fields} if rows else {}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", required=True)
    parser.add_argument("--candidate", required=True)
    parser.add_argument("--pairs", type=int, default=5, choices=range(5, 101))
    args = parser.parse_args()
    args.merchants, args.turn_workers, args.coordination_workers = MERCHANTS, 8, 4
    args.delay, args.timeout = 0.05, 45
    scratch = WORKSPACE / "scratch" / "service-load"
    scratch.mkdir(parents=True, exist_ok=True)
    root = Path(tempfile.mkdtemp(prefix="receipt-guard-", dir=scratch))
    print(f"Evidence: {root}", flush=True)
    sources = {}
    for label in ("baseline", "candidate"):
        folder = root / label
        folder.mkdir()
        sources[label] = archive_revision(WORKSPACE / "WASEL", getattr(args, label), folder)
    baseline_sha, candidate_sha = (value[0] for value in sources.values())
    parent = subprocess.check_output(
        ["git", "-C", str(WORKSPACE / "WASEL"), "rev-parse", f"{candidate_sha}^"], text=True
    ).strip()
    assert parent == baseline_sha, "Candidate must apply directly to the pinned baseline"
    pooled = {"baseline": [], "candidate": []}
    replies = {"baseline": [], "candidate": []}
    pairs = []
    failures = []
    for index in range(1, args.pairs + 1):
        labels = list(sources) if index % 2 else list(reversed(sources))
        pair = {"pair": index, "order": labels}
        for label in labels:
            sha, source = sources[label]
            report = profile(root / label / f"pair-{index}", args, source, sha, label)
            if report["errors"]:
                failures.append({"pair": index, "arm": label, "errors": report["errors"]})
            rows = report.get("merchant", [])
            pooled[label].extend({"pair": index, **row} for row in rows)
            reply_rows = report.get("timings", [])
            replies[label].extend(reply_rows)
            pair[label] = {
                "n": len(rows),
                **summarize(rows),
                "reply": summarize(reply_rows, ("total", "attribution")),
                "overlap": report.get("overlap"),
            }
            print(
                f"Pair {index} {label}: {len(rows)} receipts, {len(report['errors'])} errors",
                flush=True,
            )
        if pair["baseline"]["n"] and pair["candidate"]["n"]:
            pair["receipt_p95_delta"] = (
                pair["candidate"]["receipt"]["p95"] - pair["baseline"]["receipt"]["p95"]
            )
        pairs.append(pair)
    results = {
        "app": {label: value[0] for label, value in sources.items()},
        "pairs": pairs,
        "failures": failures,
        "margin": MARGIN,
    }
    for label, rows in pooled.items():
        reply_rows = replies[label]
        results[label] = {
            "n": len(rows),
            **summarize(rows),
            "slowest": sorted(rows, key=lambda row: row["receipt"], reverse=True)[:5],
            "replies": {
                "n": len(reply_rows),
                **summarize(reply_rows, ("total", "attribution")),
                "pre_wake_reads": sum(row["attribution_details_reads"] for row in reply_rows),
                "wake_reads": sum(row["wake_details_reads"] for row in reply_rows),
            },
        }
    if all(pooled.values()):
        results["receipt_p95_delta"] = (
            results["candidate"]["receipt"]["p95"] - results["baseline"]["receipt"]["p95"]
        )
    results["pass"] = (
        not failures
        and all(len(rows) == args.pairs * MERCHANTS for rows in pooled.values())
        and results["receipt_p95_delta"] <= MARGIN
    )
    write_json(root / "summary.json", results)
    print(
        f"Receipt p95 delta: {results.get('receipt_p95_delta')}; pass: {results['pass']}",
        flush=True,
    )
    return int(not results["pass"])


if __name__ == "__main__":
    sys.exit(cap.child(fixture) if "--child" in sys.argv else main())

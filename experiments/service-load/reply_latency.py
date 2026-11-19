"""Measure a reply through the offline service, correlating the event, wake and actual send."""

import argparse
import asyncio
import json
import sys
import tempfile
import threading
import time
from contextvars import ContextVar
from datetime import datetime
from math import ceil
from pathlib import Path
from uuid import uuid4

import reply_cap as cap
from offline_service import write_json
from run import HERE, WORKSPACE, archive_revision, timestamp, wait_for
from workload import SUMMARY, Merchant

DETAIL_SECONDS = 0.6
MODEL_SECONDS = 0.12


def instrument(service, path):
    coordinator = service.coordinator
    scope = ContextVar("reply_timing", default=None)
    lock = threading.Lock()

    def record(kind, key, started, **fields):
        with lock, path.open("a", encoding="utf-8") as log:
            log.write(
                json.dumps(
                    {
                        "kind": kind,
                        "key": key,
                        "start": started,
                        "end": time.time(),
                        **fields,
                    }
                )
                + "\n"
            )

    attribute = coordinator.receive_attributed
    wake = coordinator._wake
    channel = service.messaging
    send = channel.send_text

    async def timed_attribution(*args, dedupe_key, **kwargs):
        started = time.time()
        token = scope.set(dedupe_key)
        try:
            result, wakes = await attribute(*args, dedupe_key=dedupe_key, **kwargs)
            record(
                "attribution",
                dedupe_key,
                started,
                status=result.status,
                wakes=[str(item[2].deadline_id) for item in wakes],
            )
            return result, wakes
        finally:
            scope.reset(token)

    async def timed_wake(case, reason, marker):
        started = time.time()
        key = str(uuid4())
        token = scope.set(key)
        try:
            return await wake(case, reason, marker)
        finally:
            record(
                "wake",
                key,
                started,
                case=str(case.case_id),
                reason=reason,
                marker=str(marker.deadline_id),
            )
            scope.reset(token)

    async def timed_send(request):
        started = time.time()
        result = await send(request)
        if key := scope.get():
            record("send", key, started, reference=result.provider_reference)
        return result

    def time_call(target, method, kind, name, delay):
        call = getattr(target, method)

        async def timed(*args, **kwargs):
            key = scope.get()
            if key is None:
                return await call(*args, **kwargs)
            started = time.time()
            try:
                if delay:
                    await asyncio.sleep(delay)
                return await call(*args, **kwargs)
            finally:
                fields = {}
                if name == "read_order_details":
                    fields["order_number"] = args[0].company_order_number
                record(kind, key, started, name=name, **fields)

        setattr(target, method, timed)

    coordinator.receive_attributed = timed_attribution
    coordinator._wake = timed_wake
    channel.send_text = timed_send
    for method in ("resolve_account_context", "read_order_history", "read_order_details"):
        delay = DETAIL_SECONDS if method == "read_order_details" else 0
        time_call(coordinator.company, method, "company", method, delay)
    for name, model in coordinator.agent.calls.models.items():
        time_call(model, "complete", "model", name, MODEL_SECONDS)
    return record


def fixture(args, port, secret):
    return cap.create_fixture(
        args,
        port,
        secret,
        scheduled=args.folder.name == "mixed",
        observe=lambda service: instrument(service, args.folder / "spans.jsonl"),
    )


class LatencyRun(cap.ReplyRun):
    fixture_script = HERE / "reply_latency.py"


def light(run):
    launch = run.start_phase()
    events = cap.reply_events(launch["replies"])
    (run.folder / "release").touch()
    # Use an idle coordination pool for each sample.
    for order, event in zip(launch["replies"], events, strict=True):
        run.report["inputs"].append(run.post_event(event))
        sender = event["sender"]
        assert order["recipient"] == f"whatsapp:{sender}"

        def delivered(sender=sender):
            health = run.sample()
            if health["pending_coordination_wakes"] == 0:
                return run.containing(sender, cap.FOLLOW_UP) or None
            return None

        wait_for("expected driver follow-up", 20, delivered)
        assert [cap.SEED in msg["text"] for msg in run.recipient_messages[order["recipient"]]] == [
            True,
            False,
        ]
    assert len(run.report["replies"]) == 2 * (cap.SCHEDULED + cap.REPLIES) - cap.SCHEDULED


def samples(run):
    spans = [
        json.loads(line)
        for line in (run.folder / "spans.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    expected = cap.reply_events(run.report["launcher"]["replies"])
    saved = dict(run.sql("wasel.sqlite3", "SELECT dedupe_key, recorded_at FROM topic_inbound"))
    orders = run.report["launcher"]["replies"]
    output = []
    for event, order in zip(expected, orders, strict=True):
        key = event["message_id"]
        accepted = next(item for item in run.report["inputs"] if item["event"] == event)
        assert accepted["route"] == "held"
        (attribution,) = [
            row for row in spans if row["kind"] == "attribution" and row["key"] == key
        ]
        (marker,) = attribution["wakes"]
        (outbound,) = run.containing(event["sender"], cap.FOLLOW_UP)
        (delivery,) = [
            row
            for row in spans
            if row["kind"] == "send" and row["reference"] == outbound["reference"]
        ]
        # The pool and the deadline sweep can both try the saved marker. The channel
        # reference identifies the invocation that actually produced the expected send.
        wake_key = delivery["key"]
        (wake,) = [row for row in spans if row["kind"] == "wake" and row["key"] == wake_key]
        assert attribution["status"] == "attached" and wake["case"] == order["case_id"]
        assert wake["marker"] == marker
        assert run.sql(
            "wasel.sqlite3",
            "SELECT closed_at, json_extract(payload,'$.flag_reason') FROM coordination_cases "
            "WHERE case_id=?",
            (wake["case"],),
        ) == [(None, None)]
        assert run.sql(
            "wasel.sqlite3",
            "SELECT json_extract(payload,'$.data.status') FROM coordination_trace "
            "WHERE case_id=? AND json_extract(payload,'$.kind')='wake_finished' "
            "ORDER BY sequence DESC LIMIT 1",
            (wake["case"],),
        ) == [("waiting",)]
        reads = [
            s
            for s in spans
            if s["kind"] == "company"
            and s["key"] in (key, wake_key)
            and s["end"] <= delivery["start"]
        ]
        models = [
            s
            for s in spans
            if s["kind"] == "model" and s["key"] == wake_key and s["end"] <= delivery["start"]
        ]
        assert all(
            s["order_number"] == order["number"] for s in reads if s["name"] == "read_order_details"
        )
        held = datetime.fromisoformat(saved[key]).timestamp()
        output.append(
            {
                "event": key,
                "case": wake["case"],
                "wake": marker,
                "invocation": wake_key,
                "outbound": outbound["reference"],
                "total": timestamp(outbound) - held,
                "burst": attribution["start"] - held,
                "attribution": attribution["end"] - attribution["start"],
                "queue": wake["start"] - attribution["end"],
                "company": sum(s["end"] - s["start"] for s in reads),
                "model": sum(s["end"] - s["start"] for s in models),
                "send": delivery["end"] - delivery["start"],
                "attribution_details_reads": sum(
                    s["key"] == key and s["name"] == "read_order_details" for s in reads
                ),
                "wake_details_reads": sum(
                    s["key"] == wake_key and s["name"] == "read_order_details" for s in reads
                ),
                "models": [s["name"] for s in models],
            }
        )
    assert {(r[0], r[1], r[2], r[3]) for r in run.attribution()} == {
        (event["message_id"], order["recipient"], order["case_id"], event["text"])
        for event, order in zip(expected, orders, strict=True)
    }
    return output


def merchant_samples(run):
    turns = []
    for index in range(1, cap.MERCHANTS + 1):
        merchant = Merchant(index)
        events = [row for row in run.report["inputs"] if row["event"]["sender"] == merchant.sender]
        details = min(row["sent_at"] for row in events if "-details-" in row["event"]["message_id"])
        (approval,) = [row for row in events if row["event"]["message_id"].endswith("-approve")]
        (summary,) = run.containing(merchant.sender, SUMMARY)
        (receipt,) = run.containing(merchant.sender, cap.RECEIPT)
        turns.append(
            {
                "summary": timestamp(summary) - details,
                "receipt": timestamp(receipt) - approval["sent_at"],
            }
        )
    return turns


def profile(root, source, args, name, sha):
    root.mkdir()
    report = {"app": sha, "inputs": [], "replies": [], "worker_samples": [], "errors": []}
    run = LatencyRun(root, source, args, report)
    try:
        if name == "light":
            light(run)
        else:
            cap.exercise(run, restart=False)
            report["merchant"] = merchant_samples(run)
        run.close()  # Let any final trace writer finish before joining the spans.
        report["timings"] = samples(run)
    finally:
        (root / "release").touch()
        run.close()
        write_json(root / "report.json", report)
    assert not report["errors"], report["errors"]
    return report


def percentiles(values):
    ordered = sorted(values)
    return {f"p{pct}": round(ordered[ceil(len(ordered) * pct / 100) - 1], 3) for pct in (50, 95)}


def summarize(reports):
    result = {}
    for name in ("light", "mixed"):
        trials = [r for phase, r in reports if phase == name]
        rows = [row for r in trials for row in r["timings"]]
        result[name] = {
            "n": len(rows),
            **{
                field: percentiles([r[field] for r in rows])
                for field in ("total", "burst", "attribution", "queue", "company", "model", "send")
            },
            "attribution_details_reads": sum(r["attribution_details_reads"] for r in rows),
            "wake_details_reads": sum(r["wake_details_reads"] for r in rows),
            "models_per_reply": percentiles([len(r["models"]) for r in rows]),
        }
        if name == "mixed":
            orders = [row for r in trials for row in r["merchant"]]
            result[name]["merchant"] = {
                field: percentiles([r[field] for r in orders]) for field in ("summary", "receipt")
            }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", default="c8b88fd")
    candidate = parser.add_mutually_exclusive_group()
    candidate.add_argument("--candidate", default="HEAD")
    candidate.add_argument("--working-tree", action="store_true")
    candidate.add_argument("--baseline-only", action="store_true")
    parser.add_argument("--pairs", type=int, default=2, choices=range(1, 6))
    args = parser.parse_args()
    args.merchants, args.turn_workers, args.coordination_workers = cap.MERCHANTS, 8, 4
    args.delay, args.timeout = 0.05, 40
    scratch = WORKSPACE / "scratch" / "service-load"
    scratch.mkdir(parents=True, exist_ok=True)
    root = Path(tempfile.mkdtemp(prefix="reply-latency-", dir=scratch))
    print(f"Evidence: {root}", flush=True)
    revisions = {"baseline": args.baseline}
    if not args.baseline_only:
        revisions["candidate"] = args.candidate
    sources, reports = {}, {}
    for label, revision in revisions.items():
        folder = root / label
        folder.mkdir()
        if label == "candidate" and args.working_tree:
            sources[label] = ("working tree", WORKSPACE / "WASEL")
        else:
            sources[label] = archive_revision(WORKSPACE / "WASEL", revision, folder)
        reports[label] = []
    for index in range(args.pairs):
        labels = list(sources) if index % 2 == 0 else list(reversed(sources))
        for label in labels:
            sha, source = sources[label]
            trial = root / label / f"trial-{index + 1}"
            trial.mkdir()
            for name in ("light", "mixed"):
                reports[label].append((name, profile(trial / name, source, args, name, sha)))
                print(f"{label} trial {index + 1} {name} reconciled", flush=True)
    results = {key: summarize(value) for key, value in reports.items()}
    write_json(root / "summary.json", results)
    print(json.dumps(results), flush=True)
    if "candidate" in results:
        baseline, updated = results["baseline"], results["candidate"]
        for name in ("light", "mixed"):
            before, after = baseline[name], updated[name]
            assert before["attribution_details_reads"] == before["n"]
            assert after["attribution_details_reads"] == 0
            assert after["wake_details_reads"] == before["wake_details_reads"] > 0
            assert after["models_per_reply"] == before["models_per_reply"]
            assert after["attribution"]["p95"] < before["attribution"]["p95"]
        assert updated["light"]["total"]["p95"] < baseline["light"]["total"]["p95"], (
            "Light-load reply-to-delivery p95 did not improve"
        )
        for turn, before in baseline["mixed"]["merchant"].items():
            # Allow local scheduler/SQLite jitter in the small order sample.
            assert updated["mixed"]["merchant"][turn]["p95"] <= before["p95"] + 0.25, (
                f"Merchant {turn} p95 rose by more than 250 ms"
            )


if __name__ == "__main__":
    cap.child(fixture) if "--child" in sys.argv else main()

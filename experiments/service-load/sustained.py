"""Measure scheduled order arrivals and coordination wakes against pinned M139."""

import argparse
import math
import os
import platform
import sqlite3
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from itertools import pairwise
from pathlib import Path
from statistics import median

import httpx
from check import POOLS, check
from offline_service import write_json
from run import WORKSPACE, archive_revision, timestamp
from saturation import SaturationRun
from workload import RECEIPT, SUMMARY, WAKE_QUESTION, Merchant

POLL = 0.2
THINK = 0.15
WAKE_EVERY = 3
WINDOWS = 3


def stats(values):
    values = sorted(values)
    if not values:
        return {"n": 0, "median": None, "p95": None}
    return {
        "n": len(values),
        "median": median(values),
        "p95": values[math.ceil(0.95 * len(values)) - 1],
    }


def send_events(run, events):
    records = []
    for index, event in enumerate(events):
        if index > 1:
            time.sleep(0.05)
        records.append(run.post_event(event))
    return records


def drive(run, expected, end):
    report = run.report
    orders = expected["orders"]
    future_inputs = set()
    awaiting_summary = {}
    next_open = 0
    next_poll = 0
    deadline = end + run.args.timeout
    with ThreadPoolExecutor(max_workers=24) as senders:
        while time.time() < deadline:
            now = time.time()
            while next_open < len(orders) and orders[next_open]["scheduled_at"] <= now:
                order = orders[next_open]
                next_open += 1
                future_inputs.add(senders.submit(send_events, run, order["events"][:-1]))
                awaiting_summary[order["recipient"]] = order["events"][-1]
            for future in {item for item in future_inputs if item.done()}:
                future_inputs.remove(future)
                report["inputs"].extend(future.result())
            if now >= next_poll:
                health = run.sample()
                sampled = report["worker_samples"][-1]
                (sampled["due_wakes"],) = run.sql(
                    "wasel.sqlite3",
                    "SELECT COUNT(*) FROM coordination_deadlines "
                    "WHERE kind='wake' AND state='pending' AND due_at<=?",
                    (
                        datetime.fromtimestamp(sampled["at"], UTC).isoformat(
                            timespec="microseconds"
                        ),
                    ),
                )[0]
                next_poll = now + POLL
                if (
                    now >= end
                    and next_open == len(orders)
                    and not awaiting_summary
                    and not future_inputs
                    and health["jobs"] == {"done": len(orders)}
                    and not any(
                        health[active] or health[pending] for active, _, pending, _ in POOLS
                    )
                ):
                    report["drained_at"] = sampled["at"]
                    return
            for recipient, approval in tuple(awaiting_summary.items()):
                if any(
                    SUMMARY in reply["text"] and timestamp(reply) + THINK <= now
                    for reply in run.recipient_messages.get(recipient, ())
                ):
                    future_inputs.add(senders.submit(send_events, run, [approval]))
                    del awaiting_summary[recipient]
            time.sleep(0.02)
        raise TimeoutError("Scheduled workload did not drain before the timeout")


def measure(run, expected, start, window):
    report = run.report
    sent = {item["event"]["message_id"]: item for item in report["inputs"]}
    replies = {}
    for item in report["replies"]:
        for marker in (SUMMARY, RECEIPT, WAKE_QUESTION):
            if marker in item["text"]:
                replies[(item["recipient"], marker)] = timestamp(item)
    opens, details, approvals, summaries, receipts, dues, delivered = ([] for _ in range(7))
    summary_wait, receipt_wait, wake_wait, send_lag = ([] for _ in range(4))
    due_to_start, start_to_send = [], []
    for order in expected["orders"]:
        menu, detail, *_, approval = [sent[event["message_id"]] for event in order["events"]]
        scheduled = order["scheduled_at"]
        recipient = order["recipient"]
        summary, receipt = (replies[recipient, marker] for marker in (SUMMARY, RECEIPT))
        opens.append((scheduled, menu["sent_at"], menu["accepted_at"]))
        details.append((detail["sent_at"], detail["accepted_at"]))
        approvals.append((approval["sent_at"], approval["accepted_at"]))
        summaries.append(summary)
        receipts.append(receipt)
        if scheduled >= start:
            summary_wait.append(summary - detail["sent_at"])
            receipt_wait.append(receipt - approval["sent_at"])
            send_lag.append(menu["sent_at"] - scheduled)
    wake_starts = dict(
        run.sql(
            "wasel.sqlite3",
            "SELECT json_extract(payload,'$.data.reference'), "
            "MIN(json_extract(payload,'$.recorded_at')) FROM coordination_trace "
            "WHERE json_extract(payload,'$.kind')='wake_started' GROUP BY 1",
        )
    )
    for wake in expected["wakes"]:
        due = datetime.fromisoformat(wake["due_at"]).timestamp()
        delivery = replies[wake["recipient"], WAKE_QUESTION]
        dues.append(due)
        delivered.append(delivery)
        if due >= start:
            wake_wait.append(delivery - due)
            started = datetime.fromisoformat(wake_starts[wake["id"]]).timestamp()
            due_to_start.append(started - due)
            start_to_send.append(delivery - started)

    windows = []
    queues = ("pending_burst_people", "due_wakes")
    for index in range(WINDOWS):
        left, right = start + index * window, start + (index + 1) * window
        samples = [row for row in report["worker_samples"] if left <= row["at"] < right]
        if not samples:
            raise RuntimeError("No worker samples in a measurement window")

        def counts(values, begin=left, end=right):
            return sum(begin <= value < end for value in values)

        windows.append(
            {
                "from": left,
                "to": right,
                "samples": len(samples),
                "starts_scheduled": counts(row[0] for row in opens),
                "menus_sent": counts(row[1] for row in opens),
                "menus_accepted": counts(row[2] for row in opens),
                "details_sent": counts(row[0] for row in details),
                "details_accepted": counts(row[1] for row in details),
                "approvals_sent": counts(row[0] for row in approvals),
                "approvals_accepted": counts(row[1] for row in approvals),
                "summaries": counts(summaries),
                "receipts": counts(receipts),
                "wakes_due": counts(dues),
                "wakes_delivered": counts(delivered),
                "order_backlog_at_end": sum(row[0] < right for row in opens)
                - sum(value < right for value in receipts),
                "wake_backlog_at_end": sum(value < right for value in dues)
                - sum(value < right for value in delivered),
                "queue_medians": {key: median(row[key] for row in samples) for key in queues},
                "queue_peaks": {key: max(row[key] for row in samples) for key in queues},
                "active_peaks": {
                    active: max(row[active] for row in samples) for active, *_ in POOLS
                },
                "full_samples": {
                    active: sum(row[active] == row[limit] for row in samples)
                    for active, limit, _, _ in POOLS
                },
            }
        )

    scheduled = sum(row["starts_scheduled"] for row in windows)
    done = sum(row["receipts"] for row in windows)
    growth = {}
    rising = []
    for queue in queues:
        levels = [row["queue_medians"][queue] for row in windows]
        growth[queue] = levels[-1] - levels[0]
        if all(before < after for before, after in pairwise(levels)) and growth[queue] >= 2:
            rising.append(queue)
    lag = stats(send_lag)
    if lag["p95"] >= report["settings"]["interval"]:
        state = "driver_limited"
    elif rising:
        state = "fell_behind"
    elif done >= 0.95 * scheduled and (
        sum(row["wakes_delivered"] for row in windows)
        >= sum(row["wakes_due"] for row in windows) - 1
    ):
        state = "kept_up"
    else:
        state = "unresolved"
    report["measurement"] = {
        "windows": windows,
        "completed_per_minute": 60 * done / (window * WINDOWS),
        "summary_wait_seconds": stats(summary_wait),
        "approval_to_receipt_seconds": stats(receipt_wait),
        "wake_due_to_delivery_seconds": stats(wake_wait),
        "wake_due_to_start_seconds": stats(due_to_start),
        "wake_start_to_delivery_seconds": stats(start_to_send),
        "scheduled_to_menu_sent_seconds": lag,
        "first_detail_to_first_summary_seconds": min(summaries) - min(row[0] for row in details),
        "queue_median_growth": growth,
        "growing_queues": rising,
        "state": state,
    }


def trial(args, folder, sha, source, rate, limits):
    folder.mkdir()
    interval = 60 / rate
    duration = args.warmup + WINDOWS * args.window
    args = argparse.Namespace(**vars(args))
    args.merchants = math.ceil(duration / interval)
    args.turn_workers, args.coordination_workers = limits
    offsets = [index * interval for index in range(args.merchants)]
    wake_offsets = [offset + 0.1 for offset in offsets[::WAKE_EVERY] if offset + 0.1 < duration]
    args.wakes = len(wake_offsets)
    stream = folder / "wake-offsets.json"
    write_json(stream, wake_offsets)
    report = {
        "app_sha": sha,
        "driver_pid": os.getpid(),
        "settings": {
            "rate": rate,
            "interval": interval,
            "delay": args.delay,
            "warmup": args.warmup,
            "window": args.window,
            "windows": WINDOWS,
            "turn_workers": args.turn_workers,
            "coordination_workers": args.coordination_workers,
        },
        "errors": [],
        "worker_samples": [],
        "inputs": [],
        "replies": [],
    }
    run = SaturationRun(folder, source, args, report)
    expected = None
    try:
        run.start("--wakes", str(args.wakes), "--stream", str(stream))
        launch = report["launcher"]
        start = launch["start_at"]
        expected = {
            "orders": [
                Merchant(index + 1).expected_order() | {"scheduled_at": start + offset}
                for index, offset in enumerate(offsets)
            ],
            "wakes": launch["portal_orders"],
            "limits": {"turn_workers": limits[0], "coordination_workers": limits[1]},
        }
        write_json(folder / "expected.json", expected)
        if time.time() >= start:
            raise RuntimeError("The driver missed the first scheduled start during setup")
        drive(run, expected, start + duration)
        measure(run, expected, start + args.warmup, args.window)
    except (OSError, KeyError, ValueError, RuntimeError, httpx.HTTPError, sqlite3.Error) as error:
        report["errors"].append(f"{type(error).__name__}: {error}")
    finally:
        run.close()
    if expected:
        result = check(folder, report)
        write_json(folder / "check.json", result)
        report["errors"].extend(result["errors"])
    write_json(folder / "result.json", report)
    print(folder.name, report.get("measurement", {}).get("state"), report["errors"], flush=True)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="009ea93")
    parser.add_argument("--repo", type=Path, default=WORKSPACE / "WASEL")
    parser.add_argument("--delay", type=float, default=0.6)
    parser.add_argument("--warmup", type=float, default=12)
    parser.add_argument("--window", type=float, default=12)
    parser.add_argument("--timeout", type=float, default=120)
    sub = parser.add_subparsers(dest="mode", required=True)
    sweep = sub.add_parser("sweep")
    sweep.add_argument("rates", type=int, nargs="+")
    comparison = sub.add_parser("compare")
    comparison.add_argument("--rate", type=int, required=True)
    group = comparison.add_mutually_exclusive_group(required=True)
    group.add_argument("--turn-workers", type=int)
    group.add_argument("--coordination-workers", type=int)
    comparison.add_argument("--pairs", type=int, default=3)
    args = parser.parse_args()
    positive = (args.delay, args.window, args.timeout, args.warmup)
    if not all(math.isfinite(value) and value > 0 for value in positive):
        parser.error("Timings must be positive and finite")
    baseline = (8, 4)
    if args.mode == "sweep":
        if args.rates != sorted(set(args.rates)) or min(args.rates) < 1:
            parser.error("Sweep rates must be positive and increasing")
        trials = [(rate, baseline) for rate in args.rates]
    else:
        changed = (
            8 if args.turn_workers is None else args.turn_workers,
            4 if args.coordination_workers is None else args.coordination_workers,
        )
        if changed == baseline or min(*changed, args.rate) < 1 or args.pairs < 3:
            parser.error(
                "Comparison requires one changed worker limit, a positive rate and 3 pairs"
            )
        trials = [
            (args.rate, limits)
            for pair in range(args.pairs)
            for limits in ((baseline, changed) if pair % 2 == 0 else (changed, baseline))
        ]
    duration = args.warmup + WINDOWS * args.window
    if not all(3 <= math.ceil(rate * duration / 60) <= 800 for rate, _ in trials):
        parser.error("Require between 3 and 800 unique merchants per trial")

    root = WORKSPACE / "scratch" / "service-load"
    root.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix=f"{args.mode}-", dir=root))
    print(folder, flush=True)
    sha, source = archive_revision(args.repo, args.revision, folder)
    suite = {
        "app_sha": sha,
        "command": sys.argv,
        "machine": {
            "platform": platform.platform(),
            "processor": platform.processor(),
            "logical_cpus": os.cpu_count(),
            "python": platform.python_version(),
            "sqlite": sqlite3.sqlite_version,
        },
        "trials": [],
    }
    for index, (rate, limits) in enumerate(trials, 1):
        name = f"{index:02}-{rate}rpm-{limits[0]}-{limits[1]}"
        result = trial(args, folder / name, sha, source, rate, limits)
        suite["trials"].append(
            {
                "folder": name,
                "settings": result["settings"],
                "measurement": result.get("measurement"),
                "errors": result["errors"],
            }
        )
        write_json(folder / "suite.json", suite)
        if result["errors"]:
            return 1
        if args.mode == "sweep" and result["measurement"]["state"] == "fell_behind":
            break
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

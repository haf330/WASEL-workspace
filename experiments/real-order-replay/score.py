"""Score the real-order replay (step 1): the seven checks in latest/real_order_replay_plan.md.

    python -I score.py <results.jsonl> <summary.md> [--total 38322]

The summary holds counts, 95% ranges and anonymized example timelines (hours from the order's
first step, company labels only): no order numbers, names, phones or addresses.
"""

import argparse
import json
import math
import random
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

DELIVERED = ("Delivered", "Delivered & Return")
CANCELLED = ("Cancel Confirmed", "Canceled", "Returned")
TROUBLE = ("Delayed", "Request Cancel")
KNOWN_LABELS = {
    "Request Postpone طلب تأجيل",
    "سيتم توصيله في المرة الثانية",
    "Transfer تحويل لمنطقة اخرى",
    "No Answer لم يرد",
    "لم يرد اكثر من مرة",
    "Wrong Number رقم غلط",
    "Not Ordered مش طالب",
    "No Whatsapp - لا يوجد واتس اب",
    "Numerous Postpone تأجيل أكثر من مرة",
    "Not Available غير موجود",
    "Specific Time طلب توصيل بوقت محدد",
    "Change Address تغيير عنوان",
    "لا يريد الاستلام - Cancel By Customer",
    "Wrong Item الطرد خطأ",
    "Duplicate مكرر",
}


def t(text):
    return datetime.fromisoformat(text)


def hours(a, b):
    return (b - a).total_seconds() / 3600


def wilson(k, n):
    if n == 0:
        return "n/a"
    z, p = 1.96, k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return f"{100 * p:.1f}% ({100 * max(0, centre - half):.1f}–{100 * min(1, centre + half):.1f}%)"


def share(k, n):
    return f"{k:,} of {n:,} — {wilson(k, n)}"


class Order:
    def __init__(self, record):
        self.tags = record["tags"]
        self.events = [dict(e, when=t(e["at"])) for e in record["events"]]
        self.cases = record["cases"]
        self.sent = record.get("messages_sent", 0)
        self.trace = sorted(
            (dict(e, when=t(e["at"])) for c in self.cases for e in c["trace"]),
            key=lambda e: e["when"],
        )
        self.handed = [e for e in self.trace if e["kind"] == "replay_handed"]
        self.first = self.events[0]["when"]

    def outcome(self):
        if any(e["status"] in DELIVERED for e in self.events):
            return "delivered"
        if any(e["status"] in CANCELLED for e in self.events):
            return "cancelled"
        return "unfinished"

    def delivered_at(self, after):
        return next(
            (e["when"] for e in self.events if e["status"] in DELIVERED and e["when"] >= after),
            None,
        )

    def step_at(self, moment):
        """The latest company step at `moment` (steps recorded in the same minute count)."""
        return [e for e in self.events if e["when"] <= moment][-1]

    def handover_kind(self):
        """Why the rules first handed this order to the AI."""
        first = self.handed[0]["when"]
        ended = [e for e in self.trace if e["kind"] == "quiet_watch_ended" and e["when"] <= first]
        if ended and ended[-1]["when"] == first:
            return "quiet watch ended: " + ended[-1].get("why", "?")
        # A new delay during a quiet watch hands over without a `quiet_watch_ended` trace.
        watch = [e for e in self.trace if e["kind"] == "quiet_watch_started" and e["when"] < first]
        stops = [
            e
            for e in self.trace
            if e["kind"] in ("quiet_watch_ended", "quiet_watch_closed") and e["when"] <= first
        ]
        if watch and not stops:
            return "quiet watch ended: new_step"
        opening = [c for c in self.cases if c["triggers"]]
        kinds = [tr["kind"] for c in opening for tr in c["triggers"] if t(tr["at"]) <= first]
        return {
            "delay": "delay, investigated at once",
            "late_limit": "72 h late clock",
            "no_action_limit": "72 h no-action clock",
        }.get(kinds[-1] if kinds else "?", kinds[-1] if kinds else "unknown")


# Details may name people ("Delivered To <name>"): show only company labels known to name none.
SAFE_DETAILS = (
    "In Warehouse",
    "To Be Delivered",
    "In Return",
    "Need Pick Up",
    "Delayed",
    "Cancel Confirmed",
    "Paid In Advance",
    "Returned",
    "In Transit",
    "Request Cancel",
    "Merchant Cancel",
)


def safe_detail(detail):
    return (
        detail
        if detail and detail.startswith(SAFE_DETAILS) and not any(ch.isdigit() for ch in detail)
        else "(detail)"
    )


def label(reason):
    if not reason:
        return ""
    return f" ({reason})" if reason in KNOWN_LABELS else " (other reason)"


def timeline(order, limit=14):
    """Anonymized: hours from the first step, company statuses and labels, WASEL's decisions."""
    lines = []
    for e in order.events:
        detail = f" / {safe_detail(e.get('detail'))}" if e.get("detail") else ""
        lines.append((e["when"], f"company: {e['status']}{detail}{label(e.get('reason'))}"))
    for e in order.trace:
        if e["kind"] in (
            "quiet_watch_started",
            "quiet_watch_extended",
            "quiet_watch_ended",
            "quiet_watch_closed",
        ):
            extra = f" ({e['why']})" if e.get("why") else ""
            lines.append((e["when"], f"WASEL: {e['kind'].replace('_', ' ')}{extra}"))
    if order.handed:
        lines.append(
            (order.handed[0]["when"], "WASEL: hands the case to the AI (would ask people)")
        )
    lines.sort(key=lambda pair: pair[0])
    out = [f"    +{hours(order.first, when):6.1f} h  {text}" for when, text in lines[:limit]]
    if len(lines) > limit:
        out.append(f"    … {len(lines) - limit} more lines")
    return "\n".join(out)


def examples(orders, n=3, seed=7):
    picked = random.Random(seed).sample(orders, min(n, len(orders)))
    return "\n\n".join(timeline(o) for o in picked) if picked else "    (none)"


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("results", type=Path)
    parser.add_argument("summary", type=Path)
    parser.add_argument("--total", type=int, default=38322, help="orders in the export")
    args = parser.parse_args(argv)

    records = [json.loads(line) for line in args.results.open(encoding="utf-8")]
    errors = [r for r in records if "error" in r]
    orders = [Order(r) for r in records if "error" not in r]
    problem = [o for o in orders if "ordinary" not in o.tags]
    ordinary = [o for o in orders if "ordinary" in o.tags]
    handed = [o for o in problem if o.handed]
    out = []
    w = out.append

    w("# Real-order replay, step 1: results\n")
    w(
        f"{len(orders):,} orders replayed ({len(problem):,} with a delay, cancel request or long "
        f"driver gap; {len(ordinary):,} ordinary orders sampled at random), {len(errors)} errors, "
        f"{sum(o.sent for o in orders)} messages sent. Assumed: one branch with 72 h clock limits, "
        "clocks swept the moment they fall due. Ranges are 95% (Wilson).\n"
    )
    tags = Counter(tag for o in problem for tag in o.tags)
    w(
        "Orders by reason for inclusion (an order can have several): "
        + ", ".join(f"{k} {v:,}" for k, v in tags.most_common())
        + ".\n"
    )

    # 7 first: what WASEL does with these orders at all.
    kinds = Counter(o.handover_kind() for o in handed)
    w("## What the rules do\n")
    w(f"- Handed to the AI at least once: {share(len(handed), len(problem))} of problem orders.")
    for kind, n in kinds.most_common():
        w(f"  - first hand-over because of {kind}: {n:,}")
    quiet = [o for o in problem if any(e["kind"] == "quiet_watch_started" for e in o.trace)]
    w(f"- Watched quietly at some point: {len(quiet):,}.")
    w("")

    # 1. Unneeded contact.
    w("## 1. Unneeded contact\n")
    w(
        "The rules hand the order to the AI, and the order is then delivered within the window "
        "with no new delay or cancel request in between.\n"
    )
    w("| Window | Orders | Share of hand-overs |\n| --- | --- | --- |")
    soon = {}
    for window in (2, 6, 24):
        hits = []
        for o in handed:
            start = o.handed[0]["when"]
            done = o.delivered_at(start)
            if done is None or hours(start, done) > window:
                continue
            between = [e for e in o.events if start < e["when"] < done and e["status"] in TROUBLE]
            if not between:
                hits.append(o)
        soon[window] = hits
        w(f"| {window} h | {len(hits):,} | {wilson(len(hits), len(handed))} |")
    w("\nBy why the order was handed over (24 h window):\n")
    by_kind = Counter(o.handover_kind() for o in soon[24])
    for kind, n in kinds.most_common():
        w(f"- {kind}: {share(by_kind[kind], n)}")
    w("\nExamples (24 h):\n\n```\n" + examples(soon[24]) + "\n```\n")

    # 2. Asking what the record already shows.
    w("## 2. Handed over while the record already shows progress\n")
    progress = defaultdict(list)
    for o in handed:
        step = o.step_at(o.handed[0]["when"])
        if step["status"] in DELIVERED:
            progress["delivered"].append(o)
        elif step["status"] == "Picked Up" and step.get("detail") == "To Be Delivered":
            progress["new attempt out with a driver"].append(o)
    for what in ("new attempt out with a driver", "delivered"):
        w(f"- Latest step at hand-over is {what}: {share(len(progress[what]), len(handed))}")
        for kind, n in Counter(o.handover_kind() for o in progress[what]).most_common():
            w(f"  - {kind}: {n:,}")
    w(
        "\nA no-action clock with a new attempt as the latest step means a driver has held the "
        "parcel 72 h with no update; checking then is a fair reason, not ignoring the record."
    )
    w(
        "\nExamples (new attempt):\n\n```\n"
        + examples(progress["new attempt out with a driver"])
        + "\n```\n"
    )

    # 2b. Hand-over after the order is already settled.
    w("## 2b. Handed over after the order was already settled\n")
    settled_steps = ("Delivered", "Delivered & Return", "Cancel Confirmed", "Canceled", "Returned")
    settled = defaultdict(list)
    for o in handed:
        first = o.handed[0]["when"]
        done = [e for e in o.events if e["status"] in settled_steps and e["when"] < first]
        if done:
            settled[(done[0]["status"], o.handover_kind())].append(o)
    total = sum(len(v) for v in settled.values())
    w(f"First hand-over after a settling step: {share(total, len(handed))}\n")
    for (status, kind), group in sorted(settled.items(), key=lambda kv: -len(kv[1])):
        w(f"- after `{status}`, by {kind}: {len(group):,}")
    w(
        "\nThe active-order list (the simulator's today, a real company feed later) ends clocks "
        "only on Delivered, Returned and Canceled, so the 72 h clock still runs on an exchange "
        "already delivered or a cancel already confirmed while the parcel goes back.\n"
    )
    flat = [o for group in settled.values() for o in group]
    w("Examples:\n\n```\n" + examples(flat) + "\n```\n")

    # 3. Missed close.
    w("## 3. Missed close\n")
    missed, handed_open = [], []
    for o in problem:
        if o.outcome() != "delivered":
            continue
        for c in o.cases:
            if c["closed"]:
                continue
            case_kinds = {e["kind"] for e in c["trace"]}
            if "replay_handed" in case_kinds:
                handed_open.append(o)
            else:
                missed.append(o)
            break
    w(f"- Delivered, case left open, rules only (never handed over): {len(missed):,}")
    w(
        f"- Delivered, case open and with the AI (closing is the AI's job, tested in step 2): "
        f"{len(handed_open):,}"
    )
    closed_quiet = sum(any(e["kind"] == "quiet_watch_closed" for e in o.trace) for o in problem)
    w(f"- Closed by the quiet watch on a delivery: {closed_quiet:,}")
    if missed:
        w("\nExamples:\n\n```\n" + examples(missed) + "\n```\n")
    w("")

    # 4. Late attention.
    w("## 4. Attention on orders that ended cancelled\n")
    ended = [
        o
        for o in problem
        if o.outcome() == "cancelled" and any(e["status"] == "Request Cancel" for e in o.events)
    ]
    before, at_or_after, never, leads = [], [], [], []
    for o in ended:
        request = next(e["when"] for e in o.events if e["status"] == "Request Cancel")
        if not o.handed:
            never.append(o)
        elif o.handed[0]["when"] < request:
            before.append(o)
            leads.append(hours(o.handed[0]["when"], request))
        else:
            at_or_after.append(o)
    w(f"Orders with a cancel request that ended cancelled: {len(ended):,}.\n")
    w(f"- Handed to the AI before the cancel request: {share(len(before), len(ended))}")
    if leads:
        leads.sort()
        w(f"  - hours ahead of the request: median {leads[len(leads) // 2]:.1f}")
    w(f"- First handed over at or after the request: {share(len(at_or_after), len(ended))}")
    w(f"- Never handed over: {share(len(never), len(ended))}")
    w("\nExamples (never handed over):\n\n```\n" + examples(never) + "\n```\n")

    # 5. Misread step.
    w("## 5. Misread steps\n")
    misread = 0
    for o in orders:
        for c in o.cases:
            for tr in c["triggers"]:
                if tr["kind"] == "delay" and o.events[tr["step"] - 1]["status"] != "Delayed":
                    misread += 1
    collisions = sum(
        e["status"] == "Picked Up" and e.get("detail") in ("Delayed", "Cancel Confirmed")
        for o in orders
        for e in o.events
    )
    w(
        f"- Delay cases opened on a step that is not `Delayed`: {misread} "
        f"(the replay holds {collisions} `Picked Up` steps whose detail says Delayed or Cancel "
        "Confirmed).\n"
    )

    # 6. Noise on ordinary orders.
    w("## 6. Ordinary orders (no delay, no cancel request, no long driver gap)\n")
    opened = [o for o in ordinary if o.cases]
    w(f"- A case opened: {share(len(opened), len(ordinary))}")
    for kind, n in Counter(c["trigger"] for o in opened for c in o.cases).most_common():
        w(f"  - {kind}: {n:,}")
    w(f"- Handed to the AI: {share(sum(bool(o.handed) for o in ordinary), len(ordinary))}")
    if opened:
        w("\nExamples:\n\n```\n" + examples(opened) + "\n```\n")
    w("")

    # 7. Workload.
    w("## 7. Workload\n")
    scale = (args.total - len(problem)) / max(len(ordinary), 1)
    per_day = Counter(o.handed[0]["when"].date() for o in handed)
    for o in ordinary:
        if o.handed:
            per_day[o.handed[0]["when"].date()] += scale
    september = [v for d, v in per_day.items() if d.year == 2026 and d.month == 9]
    if september:
        september.sort()
        w(
            "- Orders first handed to the AI per September day (ordinary sample scaled "
            f"×{scale:.1f}): median {september[len(september) // 2]:.0f}, "
            f"highest {september[-1]:.0f}."
        )
    wakes = sorted(len(o.handed) for o in handed)
    if wakes:
        w(
            f"- AI wakes per handed order (each new company step wakes the case again): median "
            f"{wakes[len(wakes) // 2]}, 90th percentile {wakes[int(0.9 * (len(wakes) - 1))]}, "
            f"total {sum(wakes):,}."
        )
    w("")

    # Cross-check against the September study.
    w("## Cross-check against the September study\n")
    trace_kinds = Counter(e["kind"] + ":" + e.get("why", "") for o in problem for e in o.trace)
    w("| Measure | Replay (app code) | Study (own rebuild of the rule) |\n| --- | --- | --- |")
    w(f"| Low-risk first delays watched quietly | {len(quiet):,} | 3,198 eligible |")
    w(
        f"| Watch ended at the time limit | {trace_kinds['quiet_watch_ended:timeout']:,} | "
        "1,677 at 48 h before the 24 h extension existed |"
    )
    w(f"| Watch extended 24 h for a new attempt | {trace_kinds['quiet_watch_extended:']:,} | 386 |")
    w(
        f"| Watch closed on a delivery | {trace_kinds['quiet_watch_closed:']:,} | 1,083 Delivered "
        "+ 49 Delivered & Return within 48 h |"
    )
    w(
        "| Watch ended by a new delay or cancel step | "
        f"{kinds['quiet watch ended: new_step']:,} | "
        "316 renewed delays + 73 requests within 48 h |"
    )
    w("")
    if errors:
        w("## Errors\n")
        for kind, n in Counter(r["error"].split(":")[0] for r in errors).most_common():
            w(f"- {kind}: {n}")
    args.summary.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"written: {args.summary}")


if __name__ == "__main__":
    main()

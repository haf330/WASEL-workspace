"""Count post-delay company events from the private Talabetak export. Prints aggregates only."""

import argparse
from collections import Counter, defaultdict
from pathlib import Path

from openpyxl import load_workbook

DELIVERED = {"Delivered", "Delivered & Return"}
CANCEL = {"Request Cancel", "Cancel Confirmed", "Canceled"}
EXCEPTION = CANCEL | {"Delayed"}
WINDOWS = (0, 15, 30, 60, 120, 360, 2880)
REASONS = {
    "Request Postpone طلب تأجيل": "Postpone",
    "سيتم توصيله في المرة الثانية": "Next attempt",
    "Transfer تحويل لمنطقة اخرى": "Transfer",
    "No Answer لم يرد": "No answer",
    "Not Available غير موجود": "Not available",
    "Wrong Number رقم غلط": "Wrong number",
    "لا يريد الاستلام - Cancel By Customer": "Customer refusal",
    "Not Ordered مش طالب": "Not ordered",
    "لم يرد اكثر من مرة": "Repeated no answer",
    "Specific Time طلب توصيل بوقت محدد": "Specific time",
}
QUIET = {"Postpone", "Next attempt", "Transfer"}


def read_events(path):
    book = load_workbook(path, read_only=True, data_only=True)
    try:
        rows = book["order_events"].iter_rows(max_col=10, values_only=True)
        assert next(rows) == (
            "event_id",
            "order_id",
            "step_no",
            "status",
            "detail",
            "actor_role",
            "actor_name",
            "assigned_by",
            "event_at",
            "reason",
        )
        orders = defaultdict(list)
        for _, order, step, status, _, _, _, _, at, reason in rows:
            orders[order].append((step, at, status, reason or ""))
        return orders
    finally:
        book.close()


def aggregate(orders):
    groups = defaultdict(Counter)
    first_delays = prior_disposition = 0
    for events in orders.values():
        events.sort(key=lambda event: event[0])
        start = next((i for i, event in enumerate(events) if event[2] == "Delayed"), None)
        if start is None:
            continue
        first_delays += 1
        if any(status in DELIVERED | CANCEL for _, _, status, _ in events[:start]):
            prior_disposition += 1
            continue
        _, anchor, _, reason = events[start]
        future = events[start + 1 :]
        milestone = next((entry for entry in future if entry[2] in DELIVERED | EXCEPTION), None)
        cancel = next((entry for entry in future if entry[2] in CANCEL), None)
        label = REASONS.get(reason, "Other reasons")
        umbrella = "Existing quiet-watch labels" if label in QUIET else "Other labels combined"
        for bucket in ("All eligible", umbrella, label):
            counts = groups[bucket]
            counts["orders"] += 1
            counts["eventually delivered"] += any(event[2] in DELIVERED for event in future)
            for window in WINDOWS:
                if milestone is not None and minutes_since(anchor, milestone[1]) <= window:
                    category = (
                        "delivery"
                        if milestone[2] in DELIVERED
                        else "repeat delay"
                        if milestone[2] == "Delayed"
                        else "cancel step"
                    )
                    counts[window, category] += 1
                if cancel is not None and minutes_since(anchor, cancel[1]) <= window:
                    counts[window, "any cancel step"] += 1
    return groups, first_delays, prior_disposition


def minutes_since(start, end):
    if isinstance(start, (int, float)):
        return round(end * 1440) - round(start * 1440)
    return round((end - start).total_seconds() / 60)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    args = parser.parse_args()
    orders = read_events(args.workbook)
    groups, first_delays, prior_disposition = aggregate(orders)
    print(f"{len(orders):,} orders, {sum(map(len, orders.values())):,} events")
    print(f"{first_delays:,} first delays, {prior_disposition:,} excluded for prior disposition")
    print("Each window: delivery / repeat delay / cancel step as first milestone; any cancel step")
    print("Group | N | Eventually delivered | " + " | ".join(f"{w}m" for w in WINDOWS))
    for label, counts in sorted(groups.items(), key=lambda row: -row[1]["orders"]):
        cells = []
        for window in WINDOWS:
            first = [counts[window, key] for key in ("delivery", "repeat delay", "cancel step")]
            cells.append("/".join(map(str, first)) + f"; {counts[window, 'any cancel step']}")
        print(
            f"{label} | {counts['orders']} | {counts['eventually delivered']} | "
            + " | ".join(cells)
        )


if __name__ == "__main__":
    main()

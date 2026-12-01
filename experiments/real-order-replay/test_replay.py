"""Invented orders with known answers, run through the real-order replay before any real data.

Run from the app folder:  uv run pytest ../experiments/real-order-replay -q -p no:cacheprovider
"""

import asyncio
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import replay  # noqa: E402

POSTPONE = "Request Postpone طلب تأجيل"
NO_ANSWER = "No Answer لم يرد"


def row(step, at, status, *, detail="", role="Virtual Driver", reason=""):
    return {
        "order_id": "1",
        "step_no": str(step),
        "status": status,
        "detail": detail,
        "actor_role": role,
        "actor_name": "Invented " + role,
        "event_at": at,
        "reason": reason,
    }


def start(day="2026-09-07"):  # a Monday
    return [
        row(1, f"{day} 09:00:00", "New Order", role="Merchant Name"),
        row(2, f"{day} 10:00:00", "Picked Up", detail="In Warehouse Beirut"),
        row(3, f"{day} 12:00:00", "Picked Up", detail="To Be Delivered", role="Driver"),
    ]


@pytest.fixture
def play(tmp_path):
    base = tmp_path / "base"
    folder = replay.template(base)

    def run(rows):
        target = tmp_path / "order"
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(folder, target)
        return asyncio.run(replay.replay(rows, target))

    return run


def kinds(result):
    return [e["kind"] for case in result["cases"] for e in case["trace"]]


def test_postpone_then_delivered_next_day_is_watched_quietly_and_closed(play):
    rows = start() + [
        row(4, "2026-09-07 15:00:00", "Delayed", role="Driver", reason=POSTPONE),
        row(5, "2026-09-07 19:00:00", "Picked Up", detail="In Warehouse Beirut"),
        row(6, "2026-09-08 09:00:00", "Picked Up", detail="To Be Delivered", role="Driver"),
        row(7, "2026-09-08 13:00:00", "Delivered", role="Driver"),
    ]
    result = play(rows)
    (case,) = result["cases"]
    assert "quiet_watch_started" in kinds(result)
    assert "quiet_watch_closed" in kinds(result)
    assert "replay_handed" not in kinds(result)
    assert case["closed"] == "2026-09-08T13:00"
    assert result["messages_sent"] == 0


def test_postpone_then_silence_is_handed_over_at_48_hours(play):
    rows = start() + [
        row(4, "2026-09-07 15:00:00", "Delayed", role="Driver", reason=POSTPONE),
        row(5, "2026-09-07 19:00:00", "Picked Up", detail="In Warehouse Beirut"),
        row(6, "2026-09-10 10:00:00", "Request Cancel", role="Cancellation"),
        row(7, "2026-09-10 12:00:00", "Cancel Confirmed", role="Cancellation"),
        row(8, "2026-09-11 12:00:00", "Canceled", role="Cancellation"),
    ]
    result = play(rows)
    trace = [e for case in result["cases"] for e in case["trace"]]
    ended = next(e for e in trace if e["kind"] == "quiet_watch_ended")
    assert ended["why"] == "timeout"
    handed = [e for e in trace if e["kind"] == "replay_handed"]
    assert handed and handed[0]["at"] == "2026-09-09T15:00"
    assert "quiet_watch_extended" not in kinds(result)


def test_a_high_risk_delay_is_handed_over_at_once(play):
    rows = start() + [
        row(4, "2026-09-07 15:00:00", "Delayed", role="Driver", reason=NO_ANSWER),
        row(5, "2026-09-08 13:00:00", "Delivered", role="Driver"),
    ]
    result = play(rows)
    handed = [e for case in result["cases"] for e in case["trace"] if e["kind"] == "replay_handed"]
    assert handed[0]["at"] == "2026-09-07T15:00"
    assert "quiet_watch_started" not in kinds(result)


def test_picked_up_with_a_delayed_detail_opens_no_case(play):
    rows = start() + [
        row(4, "2026-09-07 15:00:00", "Picked Up", detail="Delayed", role="Driver"),
        row(5, "2026-09-08 13:00:00", "Delivered", role="Driver"),
    ]
    assert play(rows)["cases"] == []


def test_a_plain_transfer_opens_no_case(play):
    rows = [
        row(1, "2026-09-07 09:00:00", "New Order", role="Merchant Name"),
        row(2, "2026-09-07 10:00:00", "Picked Up", detail="In Warehouse Beirut"),
        row(3, "2026-09-07 18:00:00", "Transfer", detail="Transfer Line"),
        row(4, "2026-09-08 09:00:00", "Picked Up", detail="In Warehouse Tripoli"),
        row(5, "2026-09-08 11:00:00", "Picked Up", detail="To Be Delivered", role="Driver"),
        row(6, "2026-09-08 15:00:00", "Delivered", role="Driver"),
    ]
    assert play(rows)["cases"] == []


def test_selection_tags_each_kind_of_order():
    gap = start() + [row(4, "2026-09-11 12:00:00", "Delivered", role="Driver")]
    assert replay.cohort(gap) == ["driver_gap"]
    delayed = start() + [row(4, "2026-09-07 15:00:00", "Delayed", role="Driver", reason=POSTPONE)]
    assert replay.cohort(delayed) == ["delay"]

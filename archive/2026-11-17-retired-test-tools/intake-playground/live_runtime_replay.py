"""One opt-in paid CR-4b runtime replay across three real Python processes.

Invented data, real intake + semantic review, local simulator and recording messages.
No Google. Output belongs in ignored scratch/. No retry run or model-instruction changes.
At most four merchant turns, 24 model calls. Timer interval/clock are accelerated for this
check; product defaults and retention rules are unchanged.
"""

import argparse
import json
import os
import subprocess
import sys
import time
from datetime import UTC, datetime, timedelta
from pathlib import Path
from uuid import UUID

from core import ROOT
from front_door_host import MERCHANT, FrontDoorHost
from server import App, Endpoint, IntakeUsage
from wasel_core.domain.order_review import ReviewKey
from wasel_core.memory.order_reviews import SQLiteOrderReviews
from wasel_core.memory.submissions import SQLiteSubmissions
from wasel_runtime.geography.settings import load_credentials_file
from wasel_runtime.geography.usage import UsageLedger
from workflow import synthetic_submission


class BoundedUsage(IntakeUsage):
    def reserve(self, *args, **kwargs):
        if self.view()["calls"] >= 24:
            raise ValueError("Replay's 24-call allowance reached; no further call made.")
        return super().reserve(*args, **kwargs)


def phase(directory, name, *, continue_after_confirmation=False):
    load_credentials_file(ROOT / "WASEL/.env")
    ledger_path = directory / "reservations.sqlite3"
    if name == "prepare":
        UsageLedger.initialize(ledger_path, None)
    ledger = UsageLedger(ledger_path, None)
    usage = BoundedUsage(directory / "calls.sqlite3", ledger)
    endpoint = Endpoint(os.environ["OPENROUTER_API_KEY"], usage, True)
    if name != "drafts":
        endpoint.verify()
    synthetic = synthetic_submission(directory / "company", resume=name != "prepare")
    app = App(endpoint, synthetic=synthetic)
    host = FrontDoorHost(app, directory / "topics")
    host.runtime.timer_seconds = 0.05
    state_path = directory / "state.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {"merchant_turns": 0}
    host.clock.offset = timedelta(seconds=state.get("clock_offset_seconds", 0))
    shown = 0
    checks = []

    def capture():
        nonlocal shown
        with host.lock:
            entries = host.log.entries[shown:]
            for entry in entries:
                print(entry["who"].upper() + ": " + entry["text"], flush=True)
                with (directory / "transcript.jsonl").open("a", encoding="utf-8") as file:
                    file.write(json.dumps({"phase": name, **entry}, ensure_ascii=False) + "\n")
            shown = len(host.log.entries)

    def message(text):
        if state["merchant_turns"] >= 4:
            raise ValueError("Replay's merchant-turn allowance reached.")
        state["merchant_turns"] += 1
        with host.lock:
            host.message(text)
        capture()
        assert host.runtime.timer_error is None

    def wait_for(predicate):
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline:
            with host.lock:
                if predicate():
                    capture()
                    return
                assert host.runtime.timer_error is None, host.runtime.timer_error
            time.sleep(0.02)
        raise AssertionError("Automatic timer did not reach the expected state.")

    def set_time(target):
        with host.lock:
            host.clock.offset = target - datetime.now(UTC)

    host.runtime.start_timer()
    completed, phase_error = False, None
    try:
        if name == "prepare":
            with host.lock:
                host.menu("order")
            capture()
            message(
                "Order for Synthetic Customer, +12025550123, price 20 USD, 5kg, "
                "Beirut Hotel Dieu, main entrance. That is all the details."
            )
            topic = host.memory.active(MERCHANT)
            assert topic is not None
            saved = json.loads(host.memory.order_state(topic.topic_id))
            conversation = saved["conversation"]
            assert conversation["key"] is not None, "No review summary; stop without retry."
            key = ReviewKey.model_validate(conversation["key"])
            review = SQLiteOrderReviews(synthetic[0]).load(key)
            assert review.summary and review.checks and not review.checks.blocks_submission
            assert conversation["semantic_audits"], "Semantic reviewer was not reached."
            assert not conversation["semantic_hold"]
            state.update(
                topic_id=str(topic.topic_id),
                review_key=conversation["key"],
                order_id=conversation["intake"]["state"]["id"],
            )
            checks.append("real intake and semantic review produced a saved summary/checkpoint")
        elif name == "confirm":
            if continue_after_confirmation:
                # Resume a failed local assertion after the acknowledged company result,
                # without another merchant turn or model/submission call.
                assert host.memory.active(MERCHANT) is None
                assert host.memory.order_state(UUID(state["topic_id"])) is None
                state["merchant_turns"] = 2
                checks.append("continued after local harness error; confirmation was not replayed")
            else:
                topic = host.memory.active(MERCHANT)
                assert str(topic.topic_id) == state["topic_id"]
                saved = json.loads(host.memory.order_state(topic.topic_id))
                assert saved["conversation"]["intake"]["state"]["id"] == state["order_id"]
                checks.append("new process restored the active order and original identity")
                message("Yes, I confirm this order.")
                assert host.memory.active(MERCHANT) is None, (
                    "Order did not finish; stop without retry."
                )
                assert host.memory.order_state(topic.topic_id) is None
            execution = SQLiteSubmissions(synthetic[0]).load(
                ReviewKey.model_validate(state["review_key"])
            )
            assert (
                execution and execution.result and execution.result.submission.status == "accepted"
            )
            with synthetic[0].transaction() as db:
                assert db.execute("SELECT COUNT(*) FROM submission_executions").fetchone()[0] == 1
            checks.append(
                "confirmation created one accepted simulated submission and cleared checkpoint"
            )
            with host.lock:
                host.menu("order")
            capture()
            message("New order for Draft Customer. I will send the remaining details later.")
            draft = host.memory.active(MERCHANT)
            assert draft is not None
            state["draft_id"] = str(draft.topic_id)
            set_time(host.clock() + timedelta(hours=25))
            wait_for(lambda: host.memory.active(MERCHANT) is None)
            assert host.memory.draft(draft.topic_id)["payload"]
            assert host.memory.order_state(draft.topic_id) is None
            checks.append("automatic tick saved the idle second order without an inbound message")
        else:
            topic_id = UUID(state["draft_id"])
            assert host.memory.saved_drafts(MERCHANT)
            with host.lock:
                host.tap("topic:open:" + str(topic_id), "Open draft")
            capture()
            saved = json.loads(host.memory.order_state(topic_id))
            assert (
                saved["conversation"]["intake"]["state"]["details"]["customer_name"]
                == "Draft Customer"
            )
            checks.append("fresh process reopened the saved draft with its real customer details")
            set_time(host.clock() + timedelta(hours=25))
            wait_for(lambda: host.memory.active(MERCHANT) is None)
            changed = datetime.fromisoformat(host.memory.draft(topic_id)["last_change_at"])
            set_time(changed + timedelta(days=6, seconds=1))
            wait_for(lambda: host.memory.draft(topic_id)["reminded_at"] is not None)
            reminders = sum(
                "Finish it or it will be deleted" in e["text"] for e in host.log.entries
            )
            assert reminders == 1
            checks.append("automatic day-6 reminder sent once")
            set_time(changed + timedelta(days=7, seconds=1))
            wait_for(lambda: host.memory.draft(topic_id)["deleted_at"] is not None)
            assert host.memory.draft(topic_id)["payload"] is None
            assert host.memory.order_state(topic_id) is None
            assert app.sessions == {}
            checks.append("automatic day-7 deletion cleared draft/checkpoint payloads")
        state["clock_offset_seconds"] = host.clock.offset.total_seconds()
        state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2))
        completed = True
    except BaseException as error:
        phase_error = f"{type(error).__name__}: {error}"
        raise
    finally:
        host.runtime.close()
        capture()
        result = {
            "phase": name,
            "pid": os.getpid(),
            "completed": completed,
            "error": phase_error,
            "checks": checks,
            "usage": usage.view(),
            "reserved_usd": str(ledger.reserved_usd),
        }
        with (directory / "phases.jsonl").open("a") as file:
            file.write(json.dumps(result) + "\n")
        print("PHASE RESULT: " + json.dumps(result), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--directory", type=Path, required=True)
    parser.add_argument(
        "--continue-after-confirmation",
        action="store_true",
        help="Resume only a failed local assertion after saved confirmation; no resend.",
    )
    parser.add_argument("--phase", choices=("prepare", "confirm", "drafts"), help=argparse.SUPPRESS)
    args = parser.parse_args()
    if not args.live:
        parser.error("--live requires explicit owner authorization for this run")
    directory = args.directory.resolve()
    if not directory.is_relative_to((ROOT / "scratch").resolve()):
        parser.error("runtime output must stay under ignored scratch/")
    if args.continue_after_confirmation and args.phase != "confirm":
        parser.error("--continue-after-confirmation requires --phase confirm")
    if args.phase:
        phase(directory, args.phase, continue_after_confirmation=args.continue_after_confirmation)
        return
    directory.mkdir(parents=True, exist_ok=False)
    for name in ("prepare", "confirm", "drafts"):
        subprocess.run(
            [sys.executable, __file__, "--live", "--directory", str(directory), "--phase", name],
            cwd=ROOT,
            check=True,
        )
    print("PASS: all three process phases completed; see phases.jsonl and transcript.jsonl.")


if __name__ == "__main__":
    main()

"""Real-order replay, step 1 (plan: latest/real_order_replay_plan.md, owner 2026-12-01).

Plays real company order histories, one step at a time at their real times, through WASEL's own
rule code: the coordinator opens cases from delays and clocks, the case agent's quiet watch runs
in code, and due checks fire. Where the rules hand a case to the AI, a stand-in records "would
start asking people" and does nothing else: no model calls, no messages, no cost.

Run from the app folder (it imports the app):
    cd WASEL
    uv run python ../experiments/real-order-replay/replay.py <order_events.csv> <out.jsonl>

Assumptions (labelled in the results): one branch with the demo settings' 72-hour late and
no-action limits (real limits unknown, T009); clocks are swept at the exact moment they fall due;
order times are moved forward by whole weeks so the Beirut weekday and time of day are kept.
"""

import argparse
import asyncio
import csv
import hashlib
import json
import math
import os
import random
import shutil
import sys
import tempfile
from collections import defaultdict
from datetime import datetime, timedelta
from multiprocessing import Pool
from pathlib import Path

from wasel_core.adapters.recording_messaging import RecordingMessagingAdapter
from wasel_core.coordination.case_agent.plug import CaseAgentCoordinator, CaseAgentLoop
from wasel_core.coordination.case_agent.wake import WakeResult
from wasel_core.coordination.clocks import clock_fire_time
from wasel_core.coordination.timing import BEIRUT
from wasel_core.domain.coordination import DeadlineState
from wasel_core.domain.logistics import ParcelHolder, detail_label
from wasel_core.memory.coordination import SQLiteCoordinationStore
from wasel_core.memory.database import SQLiteDatabase
from wasel_runtime.evaluation.session import ACTOR, MERCHANT, simulator_settings
from wasel_runtime.settings import FilePolicy
from wasel_runtime.simulator.company import SimulatedCompany
from wasel_runtime.simulator.state import SimulatorState

BRANCH = "fixture-branch"  # the demo settings' branch: 72 h late and no-action limits
BASE_SETTINGS = Path("examples/demo.toml")
PERSON_ROLES = {"Driver"}
DETAILS = {  # invented: the stand-in never reads them
    "customer_name": "Replay Customer",
    "customer_phone": "03 000000",
    "address": "Replay address",
    "order_price": "10 USD",
}
ENDED = ("Delivered", "Returned", "Canceled")  # the simulator's own end of clocks
KEEP = ("reason", "why", "status", "step", "trigger", "note", "deadline", "hours", "until")
MAX_ROUNDS = 500


class StandInWake:
    """Takes the AI's place: records the hand-over and leaves the case waiting."""

    def __init__(self, *, store, clock, **_):
        self.store, self.clock = store, clock

    async def run(self, case, reason):
        self.store.trace(case, "replay_handed", self.clock(), reason=str(reason))
        return WakeResult(wake="replay", outcome="waiting", steps=0, sent=0)


def read_events(path: Path) -> dict[str, list[dict]]:
    orders = defaultdict(list)
    with path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            orders[row["order_id"]].append(row)
    for rows in orders.values():
        rows.sort(key=lambda r: int(r["step_no"]))
    return orders


def local(text: str) -> datetime:
    return datetime.fromisoformat(text).replace(tzinfo=BEIRUT)


def cohort(rows: list[dict]) -> list[str]:
    """Why an order is in the replay: delay, cancel request, long driver gap."""
    tags = []
    if any(r["status"] == "Delayed" for r in rows):
        tags.append("delay")
    if any(r["status"] == "Request Cancel" for r in rows):
        tags.append("request")
    for a, b in zip(rows, rows[1:], strict=False):
        if a["actor_role"] == "Driver" and local(b["event_at"]) - local(a["event_at"]) >= timedelta(
            hours=72
        ):
            tags.append("driver_gap")
            break
    return tags


def select(orders: dict, sample: int, seed: int) -> list[tuple[str, list[str]]]:
    chosen, ordinary = [], []
    for order_id, rows in orders.items():
        tags = cohort(rows)
        (chosen.append((order_id, tags)) if tags else ordinary.append(order_id))
    random.Random(seed).shuffle(ordinary)
    chosen += [(o, ["ordinary"]) for o in sorted(ordinary[:sample])]
    return chosen


def holder(row) -> ParcelHolder:
    name = row["actor_name"] or row["actor_role"] or "unknown"
    reference = "h-" + hashlib.sha256(name.encode()).hexdigest()[:10]
    kind = "person" if row["actor_role"] in PERSON_ROLES else "virtual"
    return ParcelHolder(kind=kind, reference=reference, display_name=row["actor_role"] or None)


def template(root: Path) -> Path:
    folder = root / "template"
    if not folder.exists():
        settings = simulator_settings(BASE_SETTINGS, folder)
        SimulatorState.initialize(settings.simulator_database)
        SQLiteDatabase.initialize(settings.application_database, dataset="synthetic")
    return folder


class Replay:
    def __init__(self, folder: Path):
        self.settings = simulator_settings(BASE_SETTINGS, folder)
        self.company = SimulatedCompany(self.settings)
        self.policy = FilePolicy(self.settings).get_policy()
        self.store = SQLiteCoordinationStore(
            SQLiteDatabase(self.settings.application_database, dataset="synthetic")
        )
        now = self.company.state.now
        self.messaging = RecordingMessagingAdapter()
        self.coord = CaseAgentCoordinator(
            self.store,
            self.messaging,
            self.company,
            self.policy,
            lambda messenger: CaseAgentLoop(
                self.store, messenger, self.company, self.policy, None, clock=now, wake=StandInWake
            ),
            actor_reference=ACTOR,
            clock=now,
        )
        self.number = self.company.state.add_portal_order(MERCHANT)
        self.company.coordination.set_delivery_branch(self.number, BRANCH)
        self.company.coordination.set_order_details(self.number, DETAILS)
        self.steps: list = []
        self.fired: set[datetime] = set()

    def move(self, moment: datetime) -> None:
        seconds = math.ceil((moment - self.company.state.now()).total_seconds())
        if seconds > 0:
            self.company.state.advance(seconds)

    def clock_times(self) -> list[datetime]:
        """When the 72-hour clocks fall due, worked out by the app's own night rule."""
        if not self.steps:
            return []
        last = next((s.status for s in reversed(self.steps) if s.status != "Paid"), None)
        if last in ENDED:
            return []
        limits = self.policy.coordination_limits_for(BRANCH)
        times = [
            clock_fire_time(
                self.steps[-1].occurred_at + timedelta(hours=limits.no_action_limit_hours)
            )
        ]
        registered = next(
            (
                s
                for s in self.steps
                if s.status == "In Warehouse"
                or (s.status == "Picked Up" and detail_label(s.detail) == "In Warehouse")
            ),
            None,
        )
        if registered is not None:
            times.append(
                clock_fire_time(registered.occurred_at + timedelta(hours=limits.late_limit_hours))
            )
        return [t for t in times if t not in self.fired]

    def pending(self) -> list[datetime]:
        due = []
        for case in self.store.cases_for_order(MERCHANT, self.number):
            for d in self.store.case_deadlines(MERCHANT, case.case_id):
                if d.state == DeadlineState.PENDING:
                    due.append(d.due_at)
        return due

    async def run_until(self, target: datetime) -> None:
        """Fire every due check and clock up to `target`, in time order."""
        for _ in range(MAX_ROUNDS):
            now = self.company.state.now()
            candidates = [t for t in self.pending() + self.clock_times() if t <= target]
            if not candidates:
                break
            nxt = max(min(candidates), now)
            self.move(nxt)
            handled = await self.coord.run_due()
            for t in self.clock_times():
                if t <= self.company.state.now():
                    self.fired.add(t)
                    await self.coord.check_clocks(MERCHANT)
            if not handled and min(candidates) <= now:
                # A due check the coordinator did not take: stop looping on it.
                if all(t <= now for t in candidates):
                    break
        self.move(target)

    async def step(self, row, at: datetime) -> None:
        self.move(at)
        step = self.company.coordination.add_step(
            self.number,
            row["status"],
            holder=holder(row),
            detail=row["detail"] or None,
            reason=row["reason"] or None,
            branch_id=BRANCH,
            at=max(at, self.steps[-1].occurred_at) if self.steps else at,
        )
        self.steps.append(step)
        if row["status"] == "Delayed":
            await self.coord.poll_delays(MERCHANT)
        else:
            await self.coord.wake_for_order_change(MERCHANT, self.number)

    def close(self) -> None:
        pool = getattr(self.coord, "_wake_pool", None)
        if pool is not None:
            pool.shutdown(wait=True)


async def replay(rows: list[dict], folder: Path, tail_hours: float = 96) -> dict:
    r = Replay(folder)
    try:
        first = local(rows[0]["event_at"])
        now = r.company.state.now().astimezone(BEIRUT)
        weeks = math.ceil((now - first).total_seconds() / (7 * 86400)) + 1
        shift = timedelta(weeks=weeks)  # wall-clock arithmetic: keeps weekday and time of day

        def sim(text):
            return local(text) + shift

        for row in rows:
            at = sim(row["event_at"])
            await r.run_until(at)
            await r.step(row, at)
        await r.run_until(sim(rows[-1]["event_at"]) + timedelta(hours=tail_hours))

        def real(moment: datetime) -> str:
            return (
                (moment.astimezone(BEIRUT) - shift)
                .replace(tzinfo=None)
                .isoformat(timespec="minutes")
            )

        cases = []
        for case in r.store.cases_for_order(MERCHANT, r.number):
            triggers = r.store.case_triggers(MERCHANT, case.case_id)
            trace = r.store.case_trace(MERCHANT, case.case_id)
            cases.append(
                {
                    "opened": real(case.opened_at),
                    "trigger": str(case.trigger),
                    "triggers": [
                        {"kind": str(t.trigger), "step": t.step_sequence, "at": real(t.recorded_at)}
                        for t in triggers
                    ],
                    "closed": real(case.closed_at) if case.closed_at else None,
                    "closed_by": case.closed_by,
                    "trace": [
                        {
                            "kind": e.kind,
                            "at": real(e.recorded_at),
                            **{k: str(v) for k, v in (e.data or {}).items() if k in KEEP},
                        }
                        for e in trace
                    ],
                }
            )
        return {"cases": cases, "messages_sent": len(r.messaging.messages)}
    finally:
        r.close()


def events_out(rows):
    return [
        {
            "step": int(r["step_no"]),
            "status": r["status"],
            "detail": detail_label(r["detail"]) if r["detail"] else None,
            "role": r["actor_role"] or None,
            "reason": r["reason"] or None,
            "at": local(r["event_at"]).replace(tzinfo=None).isoformat(timespec="minutes"),
        }
        for r in rows
    ]


_WORK: dict = {}


def _init(events_path: str, root: str) -> None:
    _WORK["orders"] = read_events(Path(events_path))
    _WORK["root"] = Path(root) / f"w{os.getpid()}"
    _WORK["root"].mkdir(parents=True, exist_ok=True)
    _WORK["template"] = template(_WORK["root"])


def _one(item):
    order_id, tags = item
    rows = _WORK["orders"][order_id]
    folder = _WORK["root"] / "order"
    if folder.exists():
        shutil.rmtree(folder)
    shutil.copytree(_WORK["template"], folder)
    try:
        result = asyncio.run(replay(rows, folder))
        return {"order": order_id, "tags": tags, "events": events_out(rows), **result}
    except Exception as error:  # recorded, never hidden
        return {"order": order_id, "tags": tags, "error": f"{type(error).__name__}: {error}"}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("events", type=Path, help="order_events.csv from the export")
    parser.add_argument("out", type=Path, help="per-order results (JSON lines; keep private)")
    parser.add_argument("--sample", type=int, default=1000, help="ordinary orders to include")
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--limit", type=int, default=0, help="first N selected orders only")
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--only", type=Path, help="file of order ids (one per line) to replay")
    args = parser.parse_args(argv)

    chosen = select(read_events(args.events), args.sample, args.seed)
    if args.only:
        wanted = set(args.only.read_text(encoding="utf-8").split())
        chosen = [item for item in chosen if item[0] in wanted]
    if args.limit:
        chosen = chosen[: args.limit]
    print(f"{len(chosen)} orders to replay", flush=True)
    root = Path(tempfile.mkdtemp(prefix="wasel-replay-"))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    done = errors = 0
    try:
        with (
            Pool(args.workers, _init, (str(args.events), str(root))) as pool,
            args.out.open("w", encoding="utf-8") as out,
        ):
            for result in pool.imap_unordered(_one, chosen, chunksize=8):
                out.write(json.dumps(result, ensure_ascii=False) + "\n")
                done += 1
                errors += "error" in result
                if done % 250 == 0:
                    print(f"{done}/{len(chosen)} done, {errors} errors", flush=True)
    finally:
        shutil.rmtree(root, ignore_errors=True)
    print(f"finished: {done} orders, {errors} errors", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

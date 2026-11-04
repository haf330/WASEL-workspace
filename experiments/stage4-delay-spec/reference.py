"""Offline Stage 4 delay oracle. Invented inputs; no application imports or I/O."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

BEIRUT = ZoneInfo("Asia/Beirut")


@dataclass(frozen=True)
class Step:
    sequence: int
    reference: str
    status: str
    at: datetime | None
    branch: str | None


@dataclass(frozen=True)
class Timeline:
    order: str
    steps: tuple[Step, ...]
    registration_at: datetime | None
    registration_reference: str | None
    delivery_branch: str | None


@dataclass(frozen=True)
class Limits:
    late_hours: int = 72
    no_action_hours: int = 72


@dataclass(frozen=True)
class Candidate:
    key: str
    kind: str
    due_at: datetime
    disposition: str  # ready | defer_next_day | needs_rearm_decision


@dataclass(frozen=True)
class Scan:
    candidates: tuple[Candidate, ...]
    issues: tuple[str, ...]


@dataclass
class ReplayState:
    """Caller-owned durable-state stand-in, copied for pure evaluation."""

    seen: set[str] = field(default_factory=set)
    open_case: str | None = None
    serial: int = 0


@dataclass(frozen=True)
class Action:
    kind: str  # open | wake
    case_id: str
    trigger_key: str


def _utc(value: datetime | None) -> datetime | None:
    if value is None or value.tzinfo is None or value.utcoffset() is None:
        return None
    return value.astimezone(timezone.utc)


def _quiet(value: datetime) -> bool:
    local = value.astimezone(BEIRUT)
    return local.hour >= 21 or local.hour < 8


def _clock_disposition(due: datetime, now: datetime, release_next_day: bool) -> str:
    local_due, local_now = due.astimezone(BEIRUT), now.astimezone(BEIRUT)
    if not _quiet(local_due):
        return "ready"
    if release_next_day and local_now.date() > local_due.date() and not _quiet(now):
        return "ready"
    return "defer_next_day"


def scan(
    timeline: Timeline,
    now: datetime,
    limits: dict[str, Limits],
    *,
    seen: frozenset[str] = frozenset(),
    release_next_day: bool = False,
) -> Scan:
    """Return due, unseen candidates. Never infer missing company fields.

    release_next_day is an explicit test input, not a chosen wake-time policy.
    A threshold already seen on an older step blocks a new threshold episode until
    the owner chooses a re-arm policy. Delay steps are unaffected.
    """
    instant = _utc(now)
    if instant is None:
        raise ValueError("now must be timezone-aware")
    issues: list[str] = []
    steps: list[Step] = []
    refs: dict[str, Step] = {}
    seqs: dict[int, Step] = {}
    for step in timeline.steps:
        if not step.reference or step.sequence <= 0 or _utc(step.at) is None:
            issues.append("invalid_step_identity_or_time")
            if step.at is None:
                issues.append("missing_step_time")
            continue
        if step.reference in refs or step.sequence in seqs:
            earlier = refs.get(step.reference) or seqs.get(step.sequence)
            if earlier != step:
                issues.append("conflicting_duplicate_step")
            continue
        refs[step.reference], seqs[step.sequence] = step, step
        steps.append(step)
    if not steps:
        return Scan((), tuple(dict.fromkeys(issues + ["no_valid_steps"])))
    if "conflicting_duplicate_step" in issues or "invalid_step_identity_or_time" in issues:
        return Scan((), tuple(dict.fromkeys(issues)))
    steps.sort(key=lambda s: s.sequence)
    if any(_utc(b.at) < _utc(a.at) for a, b in zip(steps, steps[1:])):
        return Scan((), tuple(dict.fromkeys(issues + ["non_monotone_step_time"])))
    if any(s.at is None for s in timeline.steps):
        # A missing timestamp can conceal an intervening reset or trigger.
        return Scan((), tuple(dict.fromkeys(issues + ["missing_step_time"])))
    candidates: list[Candidate] = []
    for step in steps:
        key = f"{timeline.order}:delay:{step.sequence}:{step.reference}"
        if step.status == "Delay" and key not in seen and _utc(step.at) <= instant:
            candidates.append(Candidate(key, "delay", _utc(step.at), "ready"))
    reg = _utc(timeline.registration_at)
    if reg is None or not timeline.registration_reference or not timeline.delivery_branch:
        issues.append("late_skipped_missing_registration_or_delivery_branch")
    elif reg > instant:
        issues.append("inconsistent_registration_time")
    else:
        due = reg + timedelta(hours=limits.get(timeline.delivery_branch, Limits()).late_hours)
        key = f"{timeline.order}:late:{timeline.registration_reference}:{timeline.delivery_branch}"
        if due <= instant and key not in seen:
            candidates.append(Candidate(key, "late", due, _clock_disposition(due, instant, release_next_day)))
    newest = steps[-1]
    if newest.branch is None:
        issues.append("no_action_skipped_missing_current_branch")
    else:
        due = _utc(newest.at) + timedelta(hours=limits.get(newest.branch, Limits()).no_action_hours)
        key = f"{timeline.order}:no_action:{newest.sequence}:{newest.reference}"
        if due <= instant and key not in seen:
            prior = any(k.startswith(f"{timeline.order}:no_action:") for k in seen)
            disposition = "needs_rearm_decision" if prior else _clock_disposition(due, instant, release_next_day)
            candidates.append(Candidate(key, "no_action", due, disposition))
    return Scan(tuple(candidates), tuple(dict.fromkeys(issues)))


def route(scan_result: Scan, state: ReplayState) -> tuple[tuple[Action, ...], ReplayState]:
    """M41 case routing for ready triggers; returns a new state for replay tests."""
    next_state = ReplayState(set(state.seen), state.open_case, state.serial)
    actions: list[Action] = []
    for candidate in scan_result.candidates:
        if candidate.disposition != "ready" or candidate.key in next_state.seen:
            continue
        next_state.seen.add(candidate.key)
        if next_state.open_case is None:
            next_state.serial += 1
            next_state.open_case = f"case-{next_state.serial}"
            kind = "open"
        else:
            kind = "wake"
        actions.append(Action(kind, next_state.open_case, candidate.key))
    return tuple(actions), next_state

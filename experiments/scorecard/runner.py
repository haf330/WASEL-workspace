"""The coordination scorecard (owner, 2026-11-20; design in latest/scorecard_design_2026-11-20.md).

Each story is played k times (default 3) with model-played people (M145). A try passes when
every gating check passes; a story passes only if every try passes (pass^k), and pass@k is
shown beside it, with how consistently the tries behaved.

    uv run --project WASEL python experiments/scorecard/runner.py --stories quick --tries 1
    uv run --project WASEL python experiments/scorecard/runner.py --stories all --live

Without `--live` nothing is run: it lists what would run and refuses unapproved endings.
`--live` makes PAID model calls (the agent and the people): only on the owner's go-ahead,
except the quick set within its standing allowance (owner, 2026-11-20). Unapproved endings are
refused unless `--allow-draft` (for checking the runner, never for a reported score).
"""

import argparse
import asyncio
import json
import statistics
import sys
from collections import Counter
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/coordination-play"))
sys.path.insert(0, str(HERE))
import checks  # noqa: E402
import people as played  # noqa: E402
import play as tool  # noqa: E402

STORIES = HERE / "stories"
QUICK = HERE / "quick_set.json"
OUTPUT = ROOT / "scratch/scorecard"
MAX_ROUNDS = 30
ROLE = {
    "Merchant": "merchant",
    "Parcel holder": "driver",
    "Branch staff": "branch_staff",
    "Branch Manager": "branch_manager",
}
ASKED = {"parcel_holder": "driver", "merchant": "merchant", "branch_staff": "branch_staff"}


def load_stories(names: str = "all", folder: Path = STORIES) -> list[dict]:
    stories = {
        path.stem: json.loads(path.read_text(encoding="utf-8"))
        for path in sorted(folder.glob("*.json"))
    }
    if names == "all":
        return list(stories.values())
    wanted = json.loads(QUICK.read_text(encoding="utf-8")) if names == "quick" else names.split(",")
    missing = [n for n in wanted if n not in stories]
    if missing:
        raise SystemExit(f"Unknown stories: {', '.join(missing)}")
    return [stories[n] for n in wanted]


def phase(play) -> str:
    if play.case_id is None:
        return "not_opened"
    case = play.store.load_case(play.meta["merchant"], play.case_id)
    proposals = play.store.case_proposals(play.meta["merchant"], play.case_id)
    if case.closed_at:
        return "closed"
    if any(str(p.state) in ("approved", "changed") for p in proposals):
        return "decided"
    if proposals:
        return "reported"
    if case.delay_watch:
        return "watching"
    return "open"


async def _apply(play, sheet, action) -> None:
    if "step" in action:
        step = (
            sheet["company_observation"]
            if action["step"] == "company_observation"
            else action["step"]
        )
        play.company_step(
            step["status"], step["holder"], reason=step.get("reason"), detail=step.get("detail")
        )
    elif "wait_hours" in action:
        await _wait_out(play, action["wait_hours"])
    elif "wait_until" in action:
        started = datetime.fromisoformat(play.meta["started_clock"])
        await _wait_out(
            play, _hours_until(play.company.state.now(), started, **action["wait_until"])
        )
    elif action.get("poll"):
        await play.poll()


def _hours_until(now: datetime, started: datetime, *, day: int, time: str) -> float:
    """Hours from `now` to Beirut `time` (HH:MM) on the story's start day plus `day`, as the
    sheets say it ("tomorrow at 10:00" is day 1). Zero if that moment has passed."""
    hour, minute = (int(part) for part in time.split(":"))
    start_day = started.astimezone(tool.BEIRUT)
    target = start_day.replace(hour=hour, minute=minute, second=0, microsecond=0)
    target += timedelta(days=day)
    return max((target - now).total_seconds() / 3600, 0.0)


async def _wait_out(play, hours: float) -> None:
    """A story's wait runs its full length: `Play.wait` stops early when the agent sends
    something, and a company event scripted after the wait must not come before its time."""
    target = play.company.state.now() + timedelta(hours=hours)
    for _ in range(MAX_ROUNDS):
        left = (target - play.company.state.now()).total_seconds() / 3600
        if left <= 0 or phase(play) == "closed":
            return
        await play.wait(left)


def _stop(expected: dict, now: str) -> bool:
    if now == "closed":
        return True
    if expected["ending"] == "report" and now in ("reported", "decided"):
        return True
    return expected["ending"] == "report_after_watch" and now == "reported"


async def play_story(
    story: dict, folder: Path, *, factory, people_for, records: Path, traced: bool = False
) -> dict:
    """Play one try to its expected stopping point and summarise what happened.
    `people_for(folder)` gives the people once the try's folder exists. Live tries are traced
    in their folder and, with the keys, in Langfuse (tracing 2h)."""
    play = tool.Play.create(
        story["sheet"],
        folder,
        "Scorecard try.",
        factory,
        records,
        played_by="scorecard-model-people",
    )
    people = people_for(folder)
    tracing = tool.start_tracing(folder, scorecard=story["story"]) if traced else None
    try:
        return await _play(play, story, people)
    finally:
        if tracing is not None:
            tracing.stop()


async def _play(play, story: dict, people) -> dict:
    sheet, expected = story["sheet"], story["expected"]
    await play.open_case()
    scripts_done: set[int] = set()
    for _ in range(MAX_ROUNDS):
        now = phase(play)
        if _stop(expected, now):
            break
        if await play.auto(people, until=lambda: _stop(expected, phase(play))):
            continue  # someone answered; the agent may have more to do
        now = phase(play)
        if _stop(expected, now):
            break
        script = next(
            (
                i
                for i, s in enumerate(expected.get("script", ()))
                if i not in scripts_done and s["when"] == now
            ),
            None,
        )
        if script is not None:
            scripts_done.add(script)
            for action in expected["script"][script]["do"]:
                await _apply(play, sheet, action)
            continue
        pending = play._pending()
        if not pending:
            break
        hours = (pending[0].due_at - play.company.state.now()).total_seconds() / 3600
        await play.wait(max(hours, 0) + 0.02)
    play.save()
    return summarise(play)


def summarise(play) -> dict:
    merchant = play.meta["merchant"]
    case = play.store.load_case(merchant, play.case_id) if play.case_id else None
    proposals = play.store.case_proposals(merchant, play.case_id) if case else ()
    trace = play._trace()
    kinds = {e.kind for e in trace}
    messages = [
        {"to": ROLE.get(e["who"][3:], e["who"][3:]), "text": e["text"]}
        for e in play.transcript()
        if e["who"].startswith("To ")
    ]
    asked = [ASKED.get(e.data.get("to"), e.data.get("to")) for e in trace if e.kind == "open_asked"]
    # The question budget is for questions before the first report; later ones (a manager
    # task, a follow-up) are counted apart.
    first_report = min((p.created_at for p in proposals), default=None)
    asked_before_report = [
        ASKED.get(e.data.get("to"), e.data.get("to"))
        for e in trace
        if e.kind == "open_asked" and (first_report is None or e.recorded_at < first_report)
    ]
    started = datetime.fromisoformat(play.meta["started_clock"])
    return {
        "phase": phase(play),
        "reports": len(proposals),
        "watched": "delay_agreed" in kinds,
        "decided": "decision_watch_started" in kinds
        or any(str(p.state) in ("approved", "changed") for p in proposals),
        "closed": bool(case and case.closed_at),
        "closed_on_step": bool(case and "company step" in (case.closure_reason or "")),
        "flag": case.flag_reason if case else None,
        "asked": asked,
        "questions_to": dict(Counter(asked)),
        "questions_before_report": dict(Counter(asked_before_report)),
        "messages_to": dict(Counter(m["to"] for m in messages)),
        "messages": messages,
        "reports_text": [m["text"] for m in messages if m["to"] == "branch_manager"],
        "agent_usd": str(play.cost()),
        "people_usd": play.meta.get("people_cost_usd", "0"),
        "hours": round((play.company.state.now() - started).total_seconds() / 3600, 2),
    }


def _share(values) -> float:
    if not values:
        return 0.0
    return Counter(values).most_common(1)[0][1] / len(values)


def score(story: dict, tries: list[dict]) -> dict:
    """pass^k (every try), pass@k (any try) and consistency across the tries."""
    graded = [{"checks": checks.check_try(story["expected"], t), "summary": t} for t in tries]
    for one in graded:
        one["passed"] = checks.passed(one["checks"])
    same = {
        "ending": _share([t["phase"] for t in tries]),
        "first_asked": _share([t["asked"][0] if t["asked"] else None for t in tries]),
        "contacted": _share([tuple(sorted(t["messages_to"])) for t in tries]),
    }
    questions = [sum(t["questions_to"].values()) for t in tries]
    costs = [Decimal(t["agent_usd"]) + Decimal(t["people_usd"]) for t in tries]
    return {
        "story": story["story"],
        "approved": story.get("approved", False),
        "tries": graded,
        "pass_all": all(g["passed"] for g in graded),
        "pass_any": any(g["passed"] for g in graded),
        "consistency": round(statistics.mean(same.values()), 2),
        "same": same,
        "questions": [min(questions), max(questions)] if questions else [],
        "usd": [str(min(costs)), str(max(costs))] if costs else [],
        "failed_checks": sorted(
            {c["check"] for g in graded for c in g["checks"] if c["gating"] and not c["passed"]}
        ),
    }


def report(results: list[dict], *, draft: bool) -> str:
    lines = ["# Coordination scorecard", ""]
    if draft:
        lines += [
            "**Draft endings (not approved): this run checks the runner, not the agent.**",
            "",
        ]
    passed = sum(r["pass_all"] for r in results)
    lines += [
        f"Stories passing every try: {passed} of {len(results)}; passing at least once: "
        f"{sum(r['pass_any'] for r in results)}.",
        "",
        "| Story | Every try | At least once | Consistency | Questions | USD | Failed checks |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in results:
        every, once = ("yes" if r[key] else "no" for key in ("pass_all", "pass_any"))
        failed = ", ".join(r["failed_checks"])
        lines.append(
            f"| {r['story']} | {every} | {once} | {r['consistency']} | {r['questions']} "
            f"| {r['usd']} | {failed} |"
        )
    return "\n".join(lines) + "\n"


async def run(
    stories, tries: int, output: Path, *, factory, people_for, traced: bool = False
) -> list[dict]:
    results = []
    for story in stories:
        summaries = []
        for n in range(tries):
            folder = output / story["story"] / f"try-{n + 1}"
            summaries.append(
                await play_story(
                    story,
                    folder,
                    factory=factory,
                    people_for=people_for,
                    records=output / "records",
                    traced=traced,
                )
            )
        results.append(score(story, summaries))
        print(f"{story['story']}: every try {results[-1]['pass_all']}", flush=True)
    return results


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--stories", default="quick", help="'quick', 'all' or a comma list")
    parser.add_argument("--tries", type=int, default=3)
    parser.add_argument("--live", action="store_true", help="PAID: run the agent and the people")
    parser.add_argument("--allow-draft", action="store_true", help="score unapproved endings")
    args = parser.parse_args(argv)
    stories = load_stories(args.stories)
    draft = [s["story"] for s in stories if not s.get("approved")]
    if not args.live:
        print(f"{len(stories)} stories × {args.tries} tries would run:")
        for s in stories:
            mark = "" if s.get("approved") else " — draft"
            print(f"  {s['story']} ({s['expected']['ending']}){mark}")
        return 0
    if draft and not args.allow_draft:
        raise SystemExit("Endings not approved by the owner: " + ", ".join(draft))
    output = OUTPUT / datetime.now().strftime("%Y%m%dT%H%M%S")
    output.mkdir(parents=True)

    def people_for(folder):
        tool.prepare_live(folder)
        tool.log_model_errors(folder)
        return played.ModelPeople(tool.agent_settings_in(folder))

    results = asyncio.run(
        run(
            stories,
            args.tries,
            output,
            factory=tool.live_factory,
            people_for=people_for,
            traced=True,
        )
    )
    (output / "results.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=1, default=str)
    )
    (output / "report.md").write_text(report(results, draft=bool(draft)), encoding="utf-8")
    print(f"Report: {output / 'report.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

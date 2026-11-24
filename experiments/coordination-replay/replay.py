"""Replay a saved scorecard try and ask today's points decider what it would do now.

The story is played again on today's code with the try's recorded model answers and people's
replies fed back, so the case reaches the same states without new calls. At the chosen decisions
the live decider is asked once with today's prompts; its answer is reported and the play goes on
with the recorded answer. With no `--live`, no model is called at all and the replay must
reproduce the saved conversation (a free check of the harness).

Where today's rules refuse a recorded answer (for example a question past today's limit), the
replay stops there: that point is reported as the divergence.

    uv run --project WASEL python experiments/coordination-replay/replay.py TRY OUT
    uv run --project WASEL python experiments/coordination-replay/replay.py TRY OUT --live all
    uv run --project WASEL python experiments/coordination-replay/replay.py TRY OUT --live 3,4

TRY is a saved try folder such as WASEL/data/evaluation/<run>/<story>/try-1 (a points run). OUT is
a new folder under the ignored `scratch/`. Live calls cost about USD 0.002 each and need the
owner's go-ahead.
"""

import argparse
import asyncio
import json
import os
import re
import sqlite3
import sys
from datetime import UTC, datetime, time, timedelta
from pathlib import Path

APP = Path(__file__).resolve().parents[2] / "WASEL"
STARTED_IN = Path.cwd()
sys.path.insert(0, str(APP / "src"))
os.chdir(APP)  # the story settings use paths relative to the application

from wasel_core.coordination.investigation.agent import ModelCalls
from wasel_runtime import coordination_agent
from wasel_runtime.evaluation import runner
from wasel_runtime.evaluation.__main__ import ACTOR, _credentials
from wasel_runtime.geography.settings import load_geo_settings
from wasel_runtime.geography.usage import UsageLedger
from wasel_runtime.simulator import state as simulator_state

ORDER = re.compile(r"SIM-[0-9a-f]{32}-\d+")


def same_text(text: str | None) -> str | None:
    """Each play gets a new random order number; the rest of a message must match."""
    return ORDER.sub("SIM-ORDER", text) if text else text


BEIRUT_OFFSET = timedelta(hours=2)
CLOCK = {"real": None, "company": None}


class ReplayClock(datetime):
    """The simulator's real-time base, set by the replay so the case sees the original's times."""

    @classmethod
    def now(cls, tz=None):
        return CLOCK["real"] if CLOCK["real"] is not None else datetime.now(tz)


def pin(at: datetime) -> None:
    """Make the simulated now equal `at`, the time the original made the same call."""
    company = CLOCK["company"]
    if company is None:
        return
    with company.state.transaction() as con:
        offset = int(
            con.execute("SELECT value FROM meta WHERE key='offset'").fetchone()[0]
        )
    CLOCK["real"] = at - timedelta(seconds=offset)


class Diverged(Exception):
    """Today's code refused a recorded answer, or a conversation left the recorded one."""


class Replay:
    def __init__(self, try_folder: Path, live: set | str, call: str = "decide"):
        db = sqlite3.connect(try_folder / "application.sqlite3")
        trace = [
            json.loads(p)
            for (p,) in db.execute(
                "select payload from coordination_trace order by sequence"
            )
        ]
        self.answers: dict[str, list] = {}
        self.times: dict[str, list] = {}
        for event in trace:
            if event["kind"] == "call":
                self.answers.setdefault(event["data"]["name"], []).append(
                    event["data"]["result"]
                )
                self.times.setdefault(event["data"]["name"], []).append(
                    datetime.fromisoformat(event["recorded_at"])
                )
        self.first_event = datetime.fromisoformat(trace[0]["recorded_at"])
        self.recorded_steps = [e["data"] for e in trace if e["kind"] == "open_step"]
        self.threads: dict[str, list] = {}
        for thread, direction, payload in db.execute(
            "select thread_id, direction, payload from coordination_messages order by sequence"
        ):
            data = json.loads(payload)
            text = data.get("text") or (data.get("request") or {}).get("text")
            self.threads.setdefault(thread, []).append(
                (
                    "you_said" if direction.startswith("in") else "wasel_said",
                    same_text(text),
                )
            )
        self.recorded_out = [
            t for msgs in self.threads.values() for d, t in msgs if d == "wasel_said"
        ]
        self.live = live
        self.call = call  # the model call asked live: `decide` or `write_report`
        self.used: dict[str, int] = {}
        self.live_answers: dict[int, dict] = {}
        self.diverged: str | None = None

    def wants_live(self, index: int) -> bool:
        return self.live == "all" or index in self.live


def replay_calls(replay: Replay):
    class Recorded:
        def __init__(self, answer):
            self.answer, self.given = answer, False

        async def complete(self, messages, context):
            if (
                self.given
            ):  # a correction round: today's code refused the recorded answer
                problem = messages[-1]["content"]
                raise Diverged(problem[:600])
            self.given = True
            return json.dumps(self.answer, ensure_ascii=False)

    class ReplayCalls(ModelCalls):
        async def ask(self, name, content, context, trace, check=None, schema=None):
            if replay.diverged:
                raise Diverged(replay.diverged)
            index = replay.used.get(name, 0)
            recorded = replay.answers.get(name, [])
            if index >= len(recorded):
                replay.diverged = f"no recorded `{name}` answer number {index + 1}"
                raise Diverged(replay.diverged)
            replay.used[name] = index + 1
            pin(replay.times[name][index])
            extra = {"check": check} if check is not None else {}
            if schema is not None:
                extra["schema"] = schema
            if name == replay.call and replay.wants_live(index):
                try:
                    found = await ModelCalls(self.models).ask(
                        name, content, context, lambda *a, **k: None, **extra
                    )
                    replay.live_answers[index] = found.model_dump(mode="json")
                except Exception as error:  # noqa: BLE001 (reported, the play goes on)
                    replay.live_answers[index] = {
                        "error": f"{type(error).__name__}: {error}"
                    }
            try:
                return await ModelCalls({name: Recorded(recorded[index])}).ask(
                    name, content, context, trace, **extra
                )
            except Diverged as found:
                replay.diverged = f"{name} {index + 1}: {found}"
                raise

    return ReplayCalls


class ReplayPeople:
    """People answer as they did: the reply that followed the same conversation."""

    max_replies = 40

    def __init__(self, replay: Replay):
        self.replay, self.replies, self.cost = replay, 0, 0

    def can_reply(self) -> bool:
        return not self.replay.diverged

    async def answer(self, role, sheet, conversation, now, known_on=None):
        said = [(k, same_text(v)) for item in conversation for k, v in item.items()]
        for messages in self.replay.threads.values():
            if messages[: len(said)] == said:
                following = messages[len(said)] if len(messages) > len(said) else None
                if following and following[0] == "you_said":
                    self.replies += 1
                    return following[1]
                return None
        self.replay.diverged = f"the conversation with the {role} left the recorded one"
        self.replay.mismatch = {
            "said": said,
            "recorded": list(self.replay.threads.values()),
        }
        return None


async def play(try_folder: Path, out: Path, live, env_file: Path, call="decide") -> dict:
    replay = Replay(try_folder, live, call)
    if live:
        _credentials(env_file)
    else:
        os.environ.setdefault("OPENROUTER_API_KEY", "replay-offline-no-calls")

        async def refuse(self, messages, context):
            raise RuntimeError("offline replay tried to call a model")

        coordination_agent.LiveCoordinationModel.complete = refuse
    coordination_agent.ModelCalls = replay_calls(replay)
    story_name = try_folder.parent.name
    (story,) = runner.load_stories(story_name)
    # Start the simulator on the original's delivery day: the story's first Thursday two days on.
    times = story["sheet"]["times"]
    now_day = int(times["now"].split()[0])
    earliest = min(int(spec.split()[0]) for spec in times["steps"])
    day = (replay.first_event + BEIRUT_OFFSET).date() - timedelta(days=now_day)
    start = day - timedelta(days=2 + max(0, -earliest))
    CLOCK["real"] = datetime.combine(start, time(10, 0), tzinfo=UTC)
    simulator_state.datetime = ReplayClock

    def agent_settings(folder: Path) -> Path:
        path = runner.settings_copy(
            APP / "examples/coordination-decision.toml",
            folder,
            "coordination-decision.toml",
        )
        settings = load_geo_settings(path)
        if not settings.usage_ledger.is_file():
            UsageLedger.initialize(settings.usage_ledger, settings.total_usage_usd)
        return path

    def factory(store, messaging, company, policy, clock):
        CLOCK["company"] = company
        folder = company.settings.application_database.parent
        policy = policy.model_copy(update={"coordination_memory": "points"})
        return coordination_agent.live_coordinator(
            store,
            messaging,
            company,
            policy,
            agent_settings(folder),
            actor_reference=ACTOR,
            clock=clock,
        )

    try:
        summary = await runner.play_story(
            story,
            out,
            factory=factory,
            people_for=lambda folder: ReplayPeople(replay),
            base_settings=APP / "examples/simulator.toml",
        )
    except Diverged:
        summary = {"phase": "stopped at the divergence"}
    db = sqlite3.connect(out / "application.sqlite3")
    replayed_out = []
    for (payload,) in db.execute(
        "select payload from coordination_messages where direction like 'out%' order by sequence"
    ):
        data = json.loads(payload)
        replayed_out.append(
            same_text(data.get("text") or (data.get("request") or {}).get("text"))
        )
    return {
        "story": story_name,
        "phase": summary["phase"],
        "reproduced": not replay.diverged
        and sorted(replayed_out) == sorted(replay.recorded_out),
        "diverged": replay.diverged,
        "decisions_replayed": replay.used.get("decide", 0),
        "recorded_steps": replay.recorded_steps,
        "live": replay.live_answers,
        "call": call,
        "recorded": replay.answers.get(call, []),
        "mismatch": getattr(replay, "mismatch", None),
    }


def short(action: dict) -> str:
    words = action.get("question") or action.get("request") or action.get("note") or ""
    who = action.get("to", "")
    point = action.get("point", "")
    return " ".join(
        x
        for x in (action.get("tool", ""), who, f"[{point}]" if point else "", words)
        if x
    )


REPORT_PARTS = ("cause", "problem_clear", "this_trip", "record_errors", "differences", "suggestion")


def render_reports(found: dict) -> str:
    lines = [f"# Report writer replay of {found['story']}", ""]
    for index, then in enumerate(found["recorded"]):
        now = found["live"].get(index)
        lines.append(f"## Report {index + 1}")
        for part in REPORT_PARTS:
            lines.append(f"- **{part}** then: {then.get(part)}")
            if now is not None:
                lines.append(f"  - now: {now.get(part, now.get('error'))}")
        lines.append("")
    return "\n".join(lines)


def render(found: dict) -> str:
    if found.get("call") == "write_report":
        return render_reports(found)
    lines = [
        f"# Replay of {found['story']}",
        "",
        f"- Reproduced the saved conversation: {'yes' if found['reproduced'] else 'no'}",
        f"- Decisions replayed: {found['decisions_replayed']}",
        f"- Stopped where today's code refused a recorded answer: {found['diverged'] or 'no'}",
        "",
    ]
    for index, step in enumerate(found["recorded_steps"]):
        lines.append(f"## Decision {index + 1}")
        lines.append(f"- Then: {short(step['step'].get('action') or step['step'])}")
        live = found["live"].get(index)
        if live is not None:
            if "error" in live:
                lines.append(f"- Now: {live['error']}")
            else:
                lines.append(f"- Now: {short(live['action'])}")
                lines.append(f"  - thinking: {live['thinking']}")
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("try_folder", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument(
        "--live", default="", help="'all' or decision numbers such as 3,4 (PAID)"
    )
    parser.add_argument("--env-file", type=Path, default=APP / ".env")
    parser.add_argument(
        "--call", default="decide", choices=("decide", "write_report"), help="the call asked live"
    )
    args = parser.parse_args()
    try_folder = (STARTED_IN / args.try_folder).resolve()
    out = (STARTED_IN / args.out).resolve()
    if out.exists():
        raise SystemExit(f"{out} exists; use a new folder")
    live = (
        "all" if args.live == "all" else {int(n) - 1 for n in args.live.split(",") if n}
    )
    out.mkdir(parents=True)
    found = asyncio.run(play(try_folder, out / "play", live, args.env_file, args.call))
    (out / "replay.json").write_text(
        json.dumps(found, ensure_ascii=False, indent=1), "utf-8"
    )
    (out / "replay.md").write_text(render(found), "utf-8")
    print(render(found))


if __name__ == "__main__":
    main()

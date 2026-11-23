"""The owner plays the people in the loop for the application's case investigator (M66).

Each command is a separate process. The case lives in databases under the ignored
scratch/coordination-play/ folder, so nothing is lost between replies, and the clock only moves
when `wait` says so. Delay, clock and rejection entries share the application's investigator.
The agent runs live: start, reply, wait and poll can make paid calls. `step` only records an
explicit simulated company observation and does not wake the agent.

    uv run --project WASEL python experiments/coordination-play/play.py list
    uv run --project WASEL python experiments/coordination-play/play.py start CASE --change "Why."
    (add --save-inputs to keep every model input; `finish` copies them into the run record)
    uv run --project WASEL python experiments/coordination-play/play.py reply merchant "Text."
    uv run --project WASEL python experiments/coordination-play/play.py wait --hours 2
    uv run --project WASEL python experiments/coordination-play/play.py trace
"""

import argparse
import asyncio
import json
import math
import re
import sys
import time
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from uuid import UUID, uuid4

sys.path.insert(
    0, str(Path(__file__).resolve().parents[2] / "experiments/coordination-investigation")
)
import d5_fixtures as d5
import live_probe as probe
import people as played
from live_probe import run_records
from wasel_core.adapters.recording_messaging import RecordingMessagingAdapter
from wasel_core.coordination.investigation import agent as investigation
from wasel_core.coordination.timing import BEIRUT, local_now
from wasel_core.coordination.watching import is_watching
from wasel_core.domain.coordination import DeadlineState, InboundMessage
from wasel_core.memory.coordination import SQLiteCoordinationStore
from wasel_core.memory.database import SQLiteDatabase
from wasel_runtime.coordination_agent import live_coordinator
from wasel_runtime.geography.settings import (
    load_credentials_file,
    load_geo_settings,
)
from wasel_runtime.geography.usage import UsageLedger
from wasel_runtime.settings import FilePolicy
from wasel_runtime.simulator.company import SimulatedCompany
from wasel_runtime.simulator.coordination import STEP_STATUSES

ROOT = Path(__file__).resolve().parents[2]
STATE = ROOT / "scratch/coordination-play"
RECORDS = ROOT / "experiments/coordination-runs"
CASES = ROOT / "experiments/coordination-investigation/cases.json"
# The app's scorecard stories (owner, 2026-11-23: "let me make the plays with the agent like we
# used to do"): their sheets play here too, under the story's name.
STORIES = probe.APP / "src/wasel_runtime/evaluation/stories"
AGENT_SETTINGS = probe.APP / "examples/coordination-decision.toml"
# What the owner types, and the probe's name for that person.
PEOPLE = {
    "merchant": "merchant",
    "holder": "driver",
    "staff": "branch_staff",
    "manager": "branch_manager",
}
LABELS = {
    "merchant": "Merchant",
    "driver": "Parcel holder",
    "branch_staff": "Branch staff",
    "branch_manager": "Branch Manager",
    "other_driver": "Another driver",
}
# Threads shown in transcripts. The other driver only appears after `step --holder other-driver`;
# nobody replies as them, but anything the agent sends them must still be visible.
SHOWN = (*PEOPLE.values(), "other_driver")
MAX_STEPS_PER_WAIT = 50


def load_cases() -> list[dict]:
    cases = json.loads(CASES.read_text(encoding="utf-8"))
    assert cases["synthetic"] is True
    found = cases["cases"] + d5.cases()
    known = {case["id"] for case in found}
    for path in sorted(STORIES.glob("*.json")):
        story = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(story, dict) or "sheet" not in story:
            continue  # quick_set.json
        if story.get("approved") and story["sheet"]["id"] not in known:
            found.append(story["sheet"])
    return found


def unsupported_statuses(case: dict) -> list[str]:
    """M134: R156's sheet named a status the simulator lacks; check before any record or call."""
    named = [step.get("status") for step in case.get("steps", [])]
    observation = case.get("company_observation") or {}
    named.append(observation.get("status"))
    return sorted({status for status in named if status and status not in STEP_STATUSES})


def find_case(case_id: str) -> dict:
    for case in load_cases():
        if case["id"] == case_id:
            return case
    raise SystemExit(f"No scenario called {case_id}. Run `list` to see them.")


def person(role):
    if role == "other_driver":
        return d5.OTHER_DRIVER_CONTACT
    return d5.STAFF if role == "branch_staff" else probe.person(role)


def agent_settings_in(folder: Path) -> Path:
    """Keep play usage/diagnostics in its ignored folder, outside WASEL/data and logs.

    Model, provider, prices, limits and all other settings stay exactly as configured.
    This function neither loads credentials nor initializes a usage ledger.
    """
    path = folder / "coordination-decision.toml"
    if path.exists():
        return path
    text = AGENT_SETTINGS.read_text(encoding="utf-8")
    for key, filename in (
        ("usage_ledger", "coordination-usage.sqlite3"),
        ("diagnostics_file", "coordination-diagnostics.jsonl"),
    ):
        replacement = f"{key} = {json.dumps(str((folder / filename).resolve()))}"
        text, count = re.subn(rf"(?m)^{key}\s*=.*$", lambda _, line=replacement: line, text)
        if count != 1:
            raise ValueError(f"Expected one {key} setting.")
    path.write_text(text, encoding="utf-8")
    # A saved play keeps the exact settings captured at creation.
    return path


def live_factory(store, messaging, company, policy, clock):
    """The application's case investigator on Luna, with its own ledger and diagnostics."""
    return live_coordinator(
        store,
        messaging,
        company,
        policy,
        agent_settings_in(company.settings.application_database.parent),
        actor_reference=probe.ACTOR,
        clock=clock,
    )


# Older plays name the workspace "open" agent; it is now the application's investigator.
open_factory = live_factory
FACTORIES = {"investigation": live_factory, "open": live_factory}


def log_model_errors(folder: Path) -> None:
    """Save provider error bodies in the play's ignored folder; no keys or headers.

    Owner, 2026-11-12: R120/R121 failed without a recorded reason. The application drops the body.
    """
    from wasel_runtime.geography import openrouter

    original = openrouter.OpenRouterModel._content
    if getattr(original, "logs_errors", False):
        return

    def content(self, reply, context, elapsed):
        if isinstance(reply, dict) and "error" in reply:
            with (folder / "model_errors.log").open("a", encoding="utf-8") as log:
                log.write(
                    datetime.now().isoformat()
                    + " "
                    + json.dumps(reply["error"], ensure_ascii=False)[:4000]
                    + "\n"
                )
        return original(self, reply, context, elapsed)

    content.logs_errors = True
    openrouter.OpenRouterModel._content = content


MODEL_INPUTS = "model-inputs.json"


def save_model_inputs(folder: Path, command: str, model_class=None) -> None:
    """Add every model input of this command to the play folder before the call goes out.

    Owner, 2026-11-20: R197 lost its inputs because the plain commands did not save them.
    `start --save-inputs` turns this on for the whole play; `finish` copies the file into the
    run record. System prompts are left out: they are the app's prompt files at the recorded
    commit. Each attempt is saved, including retries, fallbacks and `auto` people.
    """
    if model_class is None:
        from wasel_runtime.geography.openrouter import OpenRouterModel as model_class
    original = model_class.complete
    if getattr(original, "saves_inputs", False):
        return
    path = folder / MODEL_INPUTS

    async def complete(model, messages, context):
        seen = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
        endpoint = getattr(model, "endpoint", None)
        seen.append(
            {
                "command": command,
                "schema": getattr(model, "schema_name", None),
                "model": getattr(endpoint, "model", None),
                "messages": [dict(m) for m in messages if m.get("role") != "system"],
            }
        )
        path.write_text(json.dumps(seen, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        return await original(model, messages, context)

    complete.saves_inputs = True
    model_class.complete = complete


def start_tracing(folder: Path, **labels):
    """Record a live play's steps in its folder (`spans.sqlite3`) and, when the Langfuse keys are
    in WASEL/.env, send them to Langfuse too (tracing 2h). Stop it when the command ends."""
    from wasel_runtime.serve import LANGFUSE_NAMES, _load_names
    from wasel_runtime.tracing import configure, langfuse_exporter, version_stamp

    credentials = probe.APP / ".env"
    if credentials.is_file():
        _load_names(credentials, LANGFUSE_NAMES)
    return configure(
        folder / "spans.sqlite3",
        record_content=True,
        stamp=version_stamp() | {"play": folder.name} | labels,
        export=langfuse_exporter(),
    )


def prepare_live(folder: Path) -> None:
    load_credentials_file(probe.APP / ".env")
    settings = load_geo_settings(agent_settings_in(folder))
    if not settings.usage_ledger.is_file():
        UsageLedger.initialize(settings.usage_ledger, settings.total_usage_usd)


class Play:
    """One scenario's saved state. A new object on the same folder continues the same case."""

    def __init__(self, folder: Path, factory=live_factory):
        self.folder, self.factory = folder, factory
        self.meta = json.loads((folder / "play.json").read_text(encoding="utf-8"))
        self.case = self.meta.get("scenario_sheet") or find_case(self.meta["scenario"])
        second = self.meta.get("second_scenario")
        self.second = (self.meta.get("second_sheet") or find_case(second)) if second else None
        settings = probe.settings_in(folder)
        self.company = SimulatedCompany(settings)
        self.policy = FilePolicy(settings).get_policy()
        memory = self.meta.get("coordination_memory")
        if memory:
            self.policy = self.policy.model_copy(update={"coordination_memory": memory})
        self.store = SQLiteCoordinationStore(
            SQLiteDatabase(settings.application_database, dataset="synthetic")
        )
        self.messaging = RecordingMessagingAdapter()
        self._hold_clock()

    @classmethod
    def create(
        cls,
        case: dict,
        folder: Path,
        change: str,
        factory=live_factory,
        records=RECORDS,
        agent="investigation",
        second: dict | None = None,
        played_by: str = "owner",
        save_inputs: bool = False,
        memory: str = "notes",
    ):
        """Set up the order and the run record. Makes no model calls, and wakes nobody yet.

        With `second`, the same merchant and driver also have that scenario's order open, to test
        how replies are routed between two cases."""
        unsupported = unsupported_statuses(case) + (unsupported_statuses(second) if second else [])
        if unsupported:
            raise ValueError(
                "The sheet names company statuses the simulator does not support: "
                + ", ".join(unsupported)
                + f". Supported: {', '.join(STEP_STATUSES)}."
            )
        if second and ("entry" in case or "entry" in second):
            raise ValueError(
                "D5 drafts are single-order plays; legacy two-order plays stay supported."
            )
        folder.mkdir(parents=True)
        _, company, number = d5.prepare_order(probe, case, folder)
        second_number = probe.add_order(company, second) if second else None
        try:
            output = folder.relative_to(ROOT)
        except ValueError:
            output = folder
        record = run_records.begin(
            probe="play",
            label=f"play-{agent}-{case['id']}" + (f"-and-{second['id']}" if second else ""),
            change=change,
            settings_path=agent_settings_in(folder),
            test_values={"case": case, "manager_sheet": probe.MANAGER_SHEET, "second_case": second},
            runs=1,
            only=[case["id"], *([second["id"]] if second else [])],
            output=output,
            base=records,
            runtime_values=investigation.runtime_identity(),
        )
        record.manifest["scenario_sheets"] = {"primary": case, "second": second}
        record.manifest["entry"] = d5.entry(case)
        record.manifest["played_by"] = played_by
        record.manifest["coordination_memory"] = memory
        record.manifest["simulation"] = {
            key: [value.model_dump(mode="json") for value in getattr(company.settings, key)]
            for key in ("branch_staff", "branch_managers", "coordination_limits")
        } | {"timings": company.settings.coordination_timings.model_dump(mode="json")}
        record._save()
        run_records.explain(
            records,
            record.manifest["id"],
            f"In progress: {played_by} is playing the approved role sheets.",
        )
        meta = {
            "scenario": case["id"],
            "played_by": played_by,
            "scenario_sheet": case,
            "second_sheet": second,
            "company_updates": [],
            "agent": agent,
            "order_number": number,
            "second_scenario": second["id"] if second else None,
            "second_order_number": second_number,
            "merchant": probe.MERCHANT,
            "case_id": None,
            "case_ids": [],
            "started_clock": company.state.now().isoformat(),
            "paused_at": time.time(),
            "shown": [],
            "failures_reported": 0,
            "run_id": record.manifest["id"],
            "records": str(records),
            "save_inputs": save_inputs,
            "coordination_memory": memory,
        }
        (folder / "play.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
        return cls(folder, factory)

    def save(self) -> None:
        self.meta["paused_at"] = time.time()
        (self.folder / "play.json").write_text(json.dumps(self.meta, indent=1), encoding="utf-8")

    def _hold_clock(self) -> None:
        """The simulator's clock follows real time, so take back the time spent between commands."""
        elapsed = int(time.time() - self.meta["paused_at"])
        if elapsed <= 0:
            return
        with self.company.state.transaction(write=True) as con:
            con.execute(
                "UPDATE meta SET value=CAST(value AS INTEGER)-? WHERE key='offset'", (elapsed,)
            )

    def _person(self, role):
        """The contact the agent writes to for this role. Since app fc85ab3 the simulated company
        gives the merchant its chat number for delays, while rejections keep the synthetic contact
        (SV63 runner fix); use whichever thread exists."""
        if role == "merchant":
            for candidate in (
                person(role),
                probe.person(role).model_copy(
                    update={"recipient_reference": "fixture-merchant-sender"}
                ),
            ):
                if self.store.find_thread(candidate) is not None:
                    return candidate
        return person(role)

    def _coordinator(self):
        return self.factory(
            self.store, self.messaging, self.company, self.policy, self.company.state.now
        )

    @property
    def case_id(self):
        return UUID(self.meta["case_id"]) if self.meta["case_id"] else None

    @property
    def case_ids(self):
        values = self.meta.get("case_ids") or (
            [self.meta["case_id"]] if self.meta["case_id"] else []
        )
        return [UUID(value) for value in values]

    # What the owner sees

    def briefing(self) -> str:
        text = self._briefing(self.case, self.meta["order_number"])
        if self.second:
            text += "\n\n--- Second order, same merchant and driver ---\n\n"
            text += self._briefing(self.second, self.meta["second_order_number"])
        return text

    def _briefing(self, case, order_number) -> str:
        lines = [
            f"Scenario: {case['id']} ({case['family']})",
            f"Order: {order_number}",
            "",
            "Company steps:",
        ]
        for step in case["steps"]:
            holder = d5.holders(probe)[step["holder"]].display_name
            extra = ", ".join(step[key] for key in ("reason", "detail") if step.get(key))
            lines.append(
                f"  - {step['status']}, held by {holder}" + (f" ({extra})" if extra else "")
            )
        lines.append(f"Starts from: {d5.entry(case)}")
        if case.get("rejection"):
            lines.append(f'Merchant rejected the cancellation: "{case["rejection"]}"')
        if case.get("times"):
            lines.append(
                f"Story time (Asia/Beirut): {case['times']['now']}; step times: "
                + ", ".join(case["times"]["steps"])
            )
        lines.append("")
        lines.append("Order details:")
        current = probe.BASE_DETAILS | case["current"]
        submitted = probe.BASE_DETAILS | case["submitted"]
        for key, value in current.items():
            differs = (
                f" (originally submitted: {submitted[key]})" if submitted[key] != value else ""
            )
            lines.append(f"  {key}: {value}{differs}")
        lines += ["", "Private sheets, one per person. Reply only from that person's sheet:"]
        for role, sheet in ({"branch_manager": probe.MANAGER_SHEET} | case["people"]).items():
            lines.append(f"  {LABELS[role]}:")
            if sheet.get("silent"):
                lines.append("    Stays silent in this scenario: do not reply as this person.")
                continue
            lines += [
                f"    Language: {sheet['language']}",
                f"    Knows: {sheet['facts']}",
                f"    Behaves: {sheet['behaviour']}",
            ]
        lines += [
            "",
            "The true cause is hidden until you ask with `answer`, "
            "and the agent's thinking until `trace`.",
        ]
        return "\n".join(lines)

    def _threads(self):
        for role in SHOWN:
            thread = self.store.find_thread(self._person(role))
            if thread is not None:
                yield role, self.store.thread_messages(thread.thread_id)

    def _hours(self, moment: datetime) -> str:
        start = datetime.fromisoformat(self.meta["started_clock"])
        return f"+{(moment - start).total_seconds() / 3600:.1f}h"

    def new_messages(self) -> str:
        """The agent's messages not shown yet, per person. Never its thinking."""
        blocks = []
        for role, messages in self._threads():
            for message in messages:
                key = str(message.message_id)
                if isinstance(message, InboundMessage) or key in self.meta["shown"]:
                    continue
                self.meta["shown"].append(key)
                blocks.append(
                    f"[To {LABELS[role]}, {self._hours(message.claimed_at)}]\n"
                    f"{message.request.text}"
                )
        return "\n\n".join(blocks) if blocks else "No new messages from the agent."

    def transcript(self) -> list[dict]:
        entries = []
        for role, messages in self._threads():
            for message in messages:
                if isinstance(message, InboundMessage):
                    at, who, text = message.received_at, f"{LABELS[role]} said", message.text
                else:
                    at, who, text = message.claimed_at, f"To {LABELS[role]}", message.request.text
                entries.append({"at": at.isoformat(), "who": who, "text": text})
        return sorted(entries, key=lambda entry: entry["at"])

    def all_messages(self) -> str:
        return "\n\n".join(
            f"[{entry['who']}, {self._hours(datetime.fromisoformat(entry['at']))}]\n{entry['text']}"
            for entry in self.transcript()
        )

    def _case_state(self) -> str:
        if self.case_id is None:
            return "not opened"
        states = []
        for case_id in self.case_ids:
            case = self.store.load_case(self.meta["merchant"], case_id)
            if not case.is_open:
                state = f"closed ({case.closure_reason})"
            elif case.flagged_at:
                state = f"open, flagged for a person ({case.flag_reason})"
            else:
                state = (
                    "open, watching agreed next step" if is_watching(self.store, case) else "open"
                )
            states.append(
                state if len(self.case_ids) == 1 else f"{case.company_order_number}: {state}"
            )
        return "; ".join(states)

    def _notices(self) -> list[str]:
        """Faults the owner must know about. The rest of the trace stays hidden unless asked."""
        failed = [e for e in self._trace() if e.kind == "wake_failed"]
        notices = [
            f"The agent's wake failed ({event.data['code']}). Nothing is lost. It retries after "
            f"{self.policy.coordination_timings.retry_minutes} simulated minutes: use `wait`."
            for event in failed[self.meta["failures_reported"] :]
        ]
        self.meta["failures_reported"] = len(failed)
        return notices

    def report(self) -> str:
        parts = [self.new_messages(), *self._notices(), f"Case: {self._case_state()}"]
        return "\n\n".join(parts)

    def status(self) -> str:
        now = self.company.state.now()
        lines = [
            f"Scenario: {self.meta['scenario']}",
            f"Case: {self._case_state()}",
            f"Clock: {self._hours(now)} since the start",
        ]
        # A pending deadline means a reply is expected; a message that needs none sets no deadline.
        threads = {deadline.thread_id for deadline in self._pending()}
        waiting = [
            LABELS[role]
            for role in PEOPLE.values()
            if (thread := self.store.find_thread(self._person(role)))
            and thread.thread_id in threads
        ]
        lines.append(f"Agent is waiting on: {', '.join(waiting) or 'nobody'}")
        for deadline in self._pending():
            hours = (deadline.due_at - now).total_seconds() / 3600
            lines.append(f"Next: {deadline.kind} in {hours:.1f}h")
        lines.append(f"Agent reported cost so far: ${self.cost()}")
        if self.meta.get("auto_count"):
            lines.append(
                f"Model-played people: {self.meta['auto_count']} replies, "
                f"${self.meta.get('people_cost_usd', '0')}"
            )
        return "\n".join(lines)

    def answer(self) -> str:
        return "\n".join(
            [
                f"True cause: {self.case['true_cause']}",
                f"Expected conclusion: {self.case['expected_conclusion']}",
                "Wrong causes: " + "; ".join(self.case["wrong_causes"]),
            ]
        )

    def _trace(self):
        events = [
            event
            for case_id in self.case_ids
            for event in self.store.case_trace(self.meta["merchant"], case_id)
        ]
        return sorted(events, key=lambda event: event.recorded_at)

    def cost(self) -> Decimal:
        return sum(
            (
                Decimal(event.data["reported_cost_usd"])
                for event in self._trace()
                if event.kind == "wake_finished"
            ),
            Decimal(0),
        )

    def trace_json(self) -> str:
        events = [event.model_dump(mode="json") for event in self._trace()]
        return json.dumps(events, ensure_ascii=False, indent=1)

    def trace(self) -> str:
        return "\n\n".join(self._trace_line(event) for event in self._trace()) or "Nothing yet."

    def _trace_line(self, event) -> str:
        at, data = self._hours(event.recorded_at), event.data
        if event.kind == "chain_step" and "stage" in data:
            step = data["step"]
            thinking = (
                step.get("thinking")
                or (step.get("situation") or {}).get("means")
                or step.get("means")
            )
            lines = [
                f"STEP {at} ({data['stage']}): {step['next']}",
                f"Thinking: {thinking}",
                f"Why: {step['why']}",
            ]
            if step.get("check"):
                lines.append(f"Check: {step['check']}")
            if step.get("message"):
                m = step["message"]
                share = f" | Share: {m['share']}" if m.get("share") else ""
                lines.append(f"Message to {m['role']} ({m['kind']}): {m['need']}{share}")
            return "\n".join(lines)
        if event.kind == "menu_step":
            thinking = f"\nThinking: {data['thinking']}" if data.get("thinking") else ""
            return (
                f"MOVE {at} ({data['stage']}, picked by {data['picked_by']}): "
                f"{', '.join(data['chosen'])}\n"
                f"Allowed: {', '.join(data['menu'])}\nWhy: {data['why']}{thinking}"
            )
        if event.kind == "open_step":
            step = data["step"]
            lines = [
                f"STEP {at} ({data['stage']}): {step['next']}"
                + (f" {step['check']}" if step.get("check") else ""),
                *[
                    f"Note ({n['kind']}, refs {n.get('refs')}): {n['text']}"
                    for n in step.get("notes") or ()
                ],
                *([f"Record: {step['record']}"] if step.get("record") else []),
                *[
                    f"Ledger {e['question']}: addressed {e['addressed']}, known {e['known']}"
                    + (f", part unknown: {e['part_unknown']}" if e.get("part_unknown") else "")
                    for e in step.get("ledger") or ()
                ],
                f"Thinking: {step['thinking']}",
            ]
            for ask in step.get("ask") or ():
                words = ask.get("question") or " | ".join(ask.get("words") or ())
                if "answers" in ask:
                    reasons = "; ".join(
                        f"{a['answer']} -> {a['changes']}: {a['how']}" for a in ask["answers"]
                    )
                    lines.append(f"Asks {ask['to']} ({ask['kind']}): {words}  [answers: {reasons}]")
                else:  # saved traces from before 2026-11-13 carry `why`
                    lines.append(f"Asks {ask['to']} ({ask['kind']}): {words}  [why: {ask['why']}]")
            if step.get("handoff"):
                lines.append(
                    f"Hands off to {step['handoff']['next_owner']}: {step['handoff']['issue']}"
                )
            if step.get("tell"):
                lines.append(
                    f"Tells {step['tell']['to']} ({step['tell']['kind']}): {step['tell']['note']}"
                )
            return "\n".join(lines)
        if event.kind == "open_result":
            return f"RESULT {at}: {data['result']}"
        if event.kind in ("menu_check", "menu_refused", "menu_result", "open_check"):
            summary = json.dumps(data, ensure_ascii=False, default=str)[:600]
            return f"{event.kind.upper()} {at}: {summary}"
        if event.kind == "call":
            if data["name"] == "decide":
                return f"CALL {at}: decide"
            result = json.dumps(data["result"], ensure_ascii=False)[:700]
            return f"CALL {at}: {data['name']} -> {result}"
        if event.kind in (
            "blocked",
            "held",
            "confirmation_sent",
            "confirmation_read",
            "manager_task",
            "review_failed",
            "reply_read",
            "asked",
            "rule_refused",
        ):
            return f"{event.kind.upper()} {at}: {json.dumps(data, ensure_ascii=False)[:600]}"
        if event.kind == "chain_step":
            step = data["step"]
            lines = [
                f"STEP {at}: {step['next']}",
                f"Learned: {step['learned']}",
                f"Means: {step['means']}",
                f"Still need: {step['still_need']}",
                f"Why: {step['why']}",
            ]
            if step["check"]:
                lines.append("Check: " + json.dumps(step["check"], ensure_ascii=False))
            if step["ask"]:
                lines.append(f"Asks {step['ask']['role']}: {step['ask']['text']}")
            if step["report"]:
                lines.append("Report: " + json.dumps(step["report"], ensure_ascii=False))
            return "\n".join(lines)
        if event.kind == "chain_result":
            result = json.dumps(data["result"], ensure_ascii=False, default=str)[:600]
            refused = f" Refused: {data['refused']}" if data["refused"] else ""
            return f"RESULT {at}: {result}{refused}"
        if event.kind == "decision":
            decision = data["decision"]
            lines = [
                f"AGENT DECISION {at}: {decision['next']}",
                f"Thinking: {decision['thinking']}",
            ]
            for cause in decision["causes"]:
                lines.append(
                    f"Cause ({cause['state']}): {cause['description']} "
                    f"Deciding fact: {cause['deciding_fact']} [{cause['fact_status']}]"
                )
            for question in decision["questions"]:
                lines.append(f"Asks {question['role']}: {question['text']}")
            if decision["proposal"]:
                lines.append("Draft: " + json.dumps(decision["proposal"], ensure_ascii=False))
            if decision["wait_reason"]:
                lines.append(f"Waits because: {decision['wait_reason']}")
            lines += [f"Code refused: {problem}" for problem in data["problems"]]
            return "\n".join(lines)
        if event.kind == "review":
            blind, verdict = data["blind"], data["verdict"]
            lines = [
                f"REVIEWER {at}: {verdict['verdict']}",
                f"Blind view: {blind['conclusion']}: "
                f"{blind.get('cause') or blind.get('why_undetermined')}",
                f"Audit: {verdict['thinking']}",
            ]
            lines += [
                f"Step {step['step']} problem: {step['problem']}"
                for step in verdict["steps"]
                if step["problem"]
            ]
            lines += [f"Finding: {finding}" for finding in verdict["findings"]]
            if verdict["how_to_fix"]:
                lines.append(f"Fix: {verdict['how_to_fix']}")
            return "\n".join(lines)
        if event.kind == "wake_started":
            return f"WAKE {at}: {data['reason']}"
        if event.kind == "wake_finished":
            return (
                f"WAKE ENDED {at}: {data['status']}, {data['model_attempts']} model calls, "
                f"${data['reported_cost_usd']}"
            )
        if event.kind == "tool_call":
            action = data["action"]
            summary = json.dumps(data["result"], ensure_ascii=False, default=str)[:300]
            return f"TOOL {at}: {action['tool']} ({action.get('thought', '')}) -> {summary}"
        return f"{event.kind.upper()} {at}: {json.dumps(data, ensure_ascii=False)[:500]}"

    # What moves the case

    async def open_case(self) -> None:
        coordinator = self._coordinator()
        kinds = {d5.entry(case) for case in (self.case, self.second) if case}
        opened = []
        for kind, method in (
            ("rejection", coordinator.poll_rejections),
            ("delay", coordinator.poll_delays),
            ("clock", coordinator.check_clocks),
        ):
            if kind in kinds:
                opened.extend(await method(self.meta["merchant"]))
        identities = list(dict.fromkeys(str(case.case_id) for case in opened))
        if not identities:
            raise ValueError("The scenario produced no due opening trigger.")
        self.meta["case_id"], self.meta["case_ids"] = identities[0], identities
        self.save()

    def company_step(self, status, holder, *, reason=None, detail=None, second=False):
        """Record only an explicit owner-supplied company observation. Never calls a model."""
        number = self.meta["second_order_number"] if second else self.meta["order_number"]
        if number is None:
            raise ValueError("This play has no second order.")
        self.company.coordination.add_step(
            number,
            status,
            holder=d5.holders(probe)[holder],
            reason=reason,
            detail=detail,
            branch_id=probe.BRANCH,
        )
        self.meta.setdefault("company_updates", []).append(
            {
                "order": number,
                "status": status,
                "holder": holder,
                "reason": reason,
                "detail": detail,
                "at": self.company.state.now().isoformat(),
            }
        )
        self.save()
        return (
            f"Recorded simulated company step {status}. No agent wake; "
            "use wait for a timeline check, or poll for triggers."
        )

    async def poll(self):
        """Explicit simulated event/clock sweep; fresh triggers can make paid model calls."""
        coordinator = self._coordinator()
        for method in (
            coordinator.poll_rejections,
            coordinator.poll_delays,
            coordinator.check_clocks,
        ):
            await method(self.meta["merchant"])
        self.meta["case_ids"] = list(
            dict.fromkeys(
                [
                    *self.meta.get("case_ids", []),
                    *(
                        str(case.case_id)
                        for key in ("order_number", "second_order_number")
                        if self.meta.get(key)
                        for case in self.store.cases_for_order(
                            self.meta["merchant"], self.meta[key]
                        )
                    ),
                ]
            )
        )
        self.save()

    async def reply(self, who: str, text: str) -> str:
        """Returns an explanation if the reply did not reach the case."""
        result = await self._coordinator().receive(
            self._person(PEOPLE[who]), text, dedupe_key=str(uuid4())
        )
        self.save()
        if result.status == "unknown_person":
            return f"The agent has not contacted {LABELS[PEOPLE[who]]} yet, so nothing was saved."
        if result.status == "no_open_case":
            return "The case is closed. The reply was saved on the thread and woke nothing."
        return ""

    def _sheets(self) -> dict:
        """Each person's private sheet, keyed by the probe's role name."""
        return {"branch_manager": probe.MANAGER_SHEET} | self.case["people"]

    def _waiting_for(self):
        """(role, last message) for each person whose latest thread message is WASEL's and not
        yet handled by `auto`, oldest first."""
        handled = set(self.meta.get("auto_handled", []))
        waiting = []
        for role, messages in self._threads():
            if not messages or isinstance(messages[-1], InboundMessage):
                continue
            if str(messages[-1].message_id) in handled:
                continue
            waiting.append((messages[-1].claimed_at, role, messages))
        return [(role, messages) for _, role, messages in sorted(waiting, key=lambda w: w[0])]

    async def auto(self, people=None, until=None) -> list[str]:
        """M145: the model plays each person who owes WASEL a reply, from their sheet only,
        until nobody does. A typed `reply` always comes first; this only fills the gaps.
        `until`, if given, is checked before each reply: once it is true nobody else answers
        (the scorecard stops at a story's stopping point, such as the first report)."""
        people = people or played.ModelPeople(
            agent_settings_in(self.folder), replies_so_far=self.meta.get("auto_count", 0)
        )
        said = []
        for _ in range(played.MAX_REPLIES):
            if until is not None and until():
                break
            waiting = self._waiting_for()
            if not waiting or not people.can_reply():
                break
            role, messages = waiting[0]
            sheet = self._sheets().get(role)
            last = str(messages[-1].message_id)
            if sheet is None or sheet.get("silent"):
                self.meta.setdefault("auto_handled", []).append(last)
                continue
            conversation = [
                {"you_said": m.text}
                if isinstance(m, InboundMessage)
                else {"wasel_said": m.request.text}
                for m in messages
            ]
            text = await people.answer(
                LABELS[role],
                sheet,
                conversation,
                local_now(self.company.state.now()),
                known_on=local_now(datetime.fromisoformat(self.meta["started_clock"])),
            )
            self.meta["auto_count"] = people.replies
            self.meta["people_cost_usd"] = str(
                Decimal(self.meta.get("people_cost_usd", "0")) + people.cost
            )
            people.cost = Decimal(0)
            self.meta.setdefault("auto_handled", []).append(last)
            who = next(key for key, value in PEOPLE.items() if value == role)
            if text is None:
                said.append(f"[{LABELS[role]} (model) did not reply]")
                self.save()
                continue
            self.meta.setdefault("auto_replies", []).append({"role": role, "text": text})
            said.append(f"[{LABELS[role]} (model) said]\n{text}")
            note = await self.reply(who, text)
            if note:
                said.append(note)
        self.save()
        return said

    def _pending(self):
        deadlines = [
            deadline
            for case_id in self.case_ids
            for deadline in self.store.case_deadlines(self.meta["merchant"], case_id)
        ]
        return sorted(
            (d for d in deadlines if d.state == DeadlineState.PENDING), key=lambda d: d.due_at
        )

    def _advance_to(self, moment: datetime) -> None:
        seconds = math.ceil((moment - self.company.state.now()).total_seconds())
        if seconds > 0:
            self.company.state.advance(seconds)

    def _outbound_count(self) -> int:
        return sum(
            not isinstance(message, InboundMessage)
            for _, messages in self._threads()
            for message in messages
        )

    async def wait(self, hours: float) -> str:
        """Nobody replies. Deadlines fire one at a time, and it stops if the agent sends something,
        so a person can answer that message instead of the clock running past it."""
        target = self.company.state.now().timestamp() + hours * 3600
        target = datetime.fromtimestamp(target, self.company.state.now().tzinfo)
        before = self._outbound_count()
        coordinator = self._coordinator()
        stopped = ""
        for _ in range(MAX_STEPS_PER_WAIT):
            if self._case_state().startswith("closed"):
                break
            pending = self._pending()
            if not pending or pending[0].due_at > target:
                self._advance_to(target)
                break
            due = pending[0]
            self._advance_to(due.due_at)
            handled = await coordinator.run_due()
            if self._outbound_count() > before:
                left = (target - self.company.state.now()).total_seconds() / 3600
                if left > 0:
                    stopped = (
                        "Stopped early because the agent sent something. "
                        f"{left:.1f}h of the wait left."
                    )
                break
            if not handled and due.deadline_id in {d.deadline_id for d in self._pending()}:
                stopped = "A deadline could not run, so the clock stopped there."
                break
        self.save()
        return stopped

    def evidence(self) -> dict:
        """The final case state and the order's company record, for the run record."""
        number = self.meta["order_number"]
        with self.company.state.transaction() as con:
            company = {
                table: [
                    dict(row)
                    for row in con.execute(
                        f"SELECT * FROM {table} WHERE number = ?{order}", (number,)
                    )
                ]
                for table, order in (
                    ("orders", ""),
                    ("order_details", ""),
                    ("order_steps", " ORDER BY sequence"),
                )
            }
        args = (self.meta["merchant"], self.case_id)
        case = self.store.load_case(*args) if self.case_id else None
        return {
            "clock_beirut": self.company.state.now().astimezone(BEIRUT).isoformat(),
            "case_state": self._case_state(),
            "case": case.model_dump(mode="json") if case else None,
            "pending": [
                d.model_dump(mode="json") | {"due_beirut": d.due_at.astimezone(BEIRUT).isoformat()}
                for d in self._pending()
            ],
            "proposals": [p.model_dump(mode="json") for p in self.store.case_proposals(*args)]
            if case
            else [],
            "commitments": [c.model_dump(mode="json") for c in self.store.case_commitments(*args)]
            if case
            else [],
            "model_cost_usd": str(self.cost()),
            "company_updates": self.meta.get("company_updates", []),
            "company_record": company,
        }

    def finish(self, result: str) -> str:
        """Close the run record. The case stays as it is."""
        trace = [event.model_dump(mode="json") for event in self._trace()]
        results = [{"trace": trace, "messages": self.transcript()}]
        (self.folder / "results.json").write_text(
            json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8"
        )
        proposals = (
            self.store.case_proposals(self.meta["merchant"], self.case_id) if self.case_id else ()
        )
        kind = None
        if proposals:
            if self.meta["agent"] in ("open", "investigation"):
                reports = [
                    e["data"]["result"]
                    for e in trace
                    if e["kind"] == "call"
                    and e["data"].get("name") == "write_report"
                    and isinstance(e["data"].get("result", {}).get("problem_clear"), bool)
                ]
                if reports:
                    kind = (
                        "best_explanation"
                        if reports[-1]["problem_clear"]
                        else "could_not_determine"
                    )
            else:
                cannot = "Could not determine the cause" in proposals[-1].text
                kind = "could_not_determine" if cannot else "best_explanation"
        summary = {
            "case_runs": 1,
            "entry": d5.entry(self.case),
            "case_state": self._case_state(),
            "played_by": self.meta.get("played_by", "owner"),
            "conclusion_kind": kind,
            "expected_conclusion": self.case["expected_conclusion"],
            "conclusion_as_expected": int(kind == self.case["expected_conclusion"]),
            "went_back": sum(event["kind"] == "review_send_back" for event in trace),
            "agent_cost_usd": str(self.cost()),
        }
        if self.meta.get("auto_count"):
            # M145: replies written by the model-played people, counted apart from the agent.
            summary["model_played_replies"] = len(self.meta.get("auto_replies", []))
            summary["people_cost_usd"] = self.meta.get("people_cost_usd", "0")
        if "entry" in self.case:
            # A structural outcome is not a semantic score for these unplayed drafts.
            summary.pop("conclusion_as_expected")
            current = (
                self.store.load_case(self.meta["merchant"], self.case_id) if self.case_id else None
            )
            summary["handling_outcome"] = (
                "reported"
                if proposals
                else "closed_without_report"
                if current and not current.is_open
                else "watching"
                if current and is_watching(self.store, current)
                else "open"
            )
        base = Path(self.meta["records"])
        [path] = (base / "runs").glob(f"{self.meta['run_id']}-*/manifest.json")
        manifest = json.loads(path.read_text(encoding="utf-8"))
        # The owner's replies cannot be regenerated, and scratch can be lost.
        manifest["transcript"] = self.transcript()
        manifest["company_updates"] = self.meta.get("company_updates", [])
        (path.parent / "evidence.json").write_text(
            json.dumps(self.evidence(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
        )
        inputs = self.folder / MODEL_INPUTS
        if inputs.is_file():
            (path.parent / MODEL_INPUTS).write_text(
                inputs.read_text(encoding="utf-8"), encoding="utf-8"
            )
        manifest["model_inputs_saved"] = inputs.is_file()
        record = run_records.RunRecord(base, path.parent, manifest)
        record.finish(summary, results)
        run_records.explain(base, self.meta["run_id"], result)
        return f"Recorded {self.meta['run_id']}. Commit {path.parent} and log.md."


def current_folder(root: Path = STATE) -> Path:
    pointer = root / "current"
    if not pointer.is_file():
        raise SystemExit("No scenario is running. Use `start`.")
    return root / pointer.read_text(encoding="utf-8").strip()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="List the scenarios.")
    starting = commands.add_parser("start", help="Start a scenario. The first wake is paid.")
    starting.add_argument("scenario")
    starting.add_argument(
        "--change", required=True, help="What changed since the last run, and why."
    )
    starting.add_argument("--agent", choices=sorted(FACTORIES), default="investigation")
    starting.add_argument("--second", help="Also open this scenario's order for the same merchant.")
    starting.add_argument(
        "--played-by",
        default="owner",
        help="Who supplies the role replies, recorded truthfully in the run record.",
    )
    starting.add_argument(
        "--save-inputs",
        action="store_true",
        help="Save every model input of this play; `finish` copies them into the run record.",
    )
    starting.add_argument(
        "--memory",
        choices=("notes", "points"),
        default="notes",
        help="The coordination design to play (M156): notes, or the points design.",
    )
    commands.add_parser("show", help="Scenario, order details and private sheets.")
    every = commands.add_parser("messages", help="The agent's new messages per person.")
    every.add_argument("--all", action="store_true", help="The whole conversation.")
    replying = commands.add_parser("reply", help="Reply as a person. Wakes the agent; paid.")
    replying.add_argument("person", choices=sorted(PEOPLE))
    replying.add_argument("text")
    waiting = commands.add_parser("wait", help="Silence: move the clock. Can wake the agent; paid.")
    waiting.add_argument("--hours", type=float, required=True)
    observation = commands.add_parser(
        "step", help="Record a simulated company step; no wake or paid call."
    )
    observation.add_argument("status")
    observation.add_argument("--holder", choices=sorted(d5.holders(probe)), required=True)
    observation.add_argument("--reason")
    observation.add_argument("--detail")
    observation.add_argument("--second", action="store_true")
    commands.add_parser(
        "poll", help="Sweep rejections/delays/clocks; fresh triggers can make paid calls."
    )
    commands.add_parser(
        "auto", help="M145: the model answers for each person who owes a reply; paid."
    )
    commands.add_parser("status", help="Case state, clock, deadlines and cost.")
    tracing = commands.add_parser("trace", help="The agent's and reviewer's reasoning.")
    tracing.add_argument("--json", action="store_true")
    commands.add_parser("answer", help="The scenario's true cause.")
    finishing = commands.add_parser("finish", help="Close the run record.")
    finishing.add_argument("--result", required=True, help="What the run showed.")
    args = parser.parse_args()

    if args.command == "list":
        for case in load_cases():
            print(f"{case['id']} ({case['family']})")
        return
    if args.command == "start":
        case = find_case(args.scenario)
        stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
        name = f"{stamp}-{case['id']}"
        second = find_case(args.second) if args.second else None
        play = Play.create(
            case,
            STATE / name,
            args.change,
            FACTORIES[args.agent],
            agent=args.agent,
            second=second,
            played_by=args.played_by,
            save_inputs=args.save_inputs,
            memory=args.memory,
        )
        prepare_live(STATE / name)
        log_model_errors(STATE / name)
        if args.save_inputs:
            save_model_inputs(STATE / name, "start")
        traced = start_tracing(STATE / name)
        (STATE / "current").write_text(name, encoding="utf-8")
        print(play.briefing() + "\n\n--- Agent starts ---\n", flush=True)
        try:
            asyncio.run(play.open_case())
            print(play.report())
        finally:
            play.save()
            traced.stop()
        return
    folder = current_folder()
    agent = json.loads((folder / "play.json").read_text(encoding="utf-8")).get(
        "agent", "investigation"
    )
    play = Play(folder, FACTORIES[agent])
    try:
        if args.command == "show":
            print(play.briefing())
        elif args.command == "messages":
            print(play.all_messages() if args.all else play.new_messages())
        elif args.command == "status":
            print(play.status())
        elif args.command == "trace":
            print(play.trace_json() if args.json else play.trace())
        elif args.command == "answer":
            print(play.answer())
        elif args.command == "finish":
            print(play.finish(args.result))
        elif args.command == "step":
            try:
                result = play.company_step(
                    args.status,
                    args.holder,
                    reason=args.reason,
                    detail=args.detail,
                    second=args.second,
                )
            except ValueError as refusal:
                # M134: a plain refusal and a failing exit, so a chained `&&` command stops.
                print(f"Refused: {refusal}. Nothing was recorded.", file=sys.stderr)
                raise SystemExit(2) from None
            print(result)
        else:
            prepare_live(folder)
            log_model_errors(folder)
            if play.meta.get("save_inputs"):
                label = {"reply": f"reply {getattr(args, 'person', '')}"}.get(
                    args.command, args.command
                )
                if args.command == "wait":
                    label = f"wait --hours {args.hours}"
                save_model_inputs(folder, label)
            traced = start_tracing(folder)
            if args.command == "reply":
                note = asyncio.run(play.reply(args.person, args.text))
            elif args.command == "poll":
                asyncio.run(play.poll())
                note = ""
            elif args.command == "auto":
                note = "\n\n".join(asyncio.run(play.auto())) or "Nobody owes a reply."
            else:
                note = asyncio.run(play.wait(args.hours))
            print("\n\n".join(filter(None, [note, play.report()])))
            traced.stop()
    finally:
        play.save()


if __name__ == "__main__":
    main()

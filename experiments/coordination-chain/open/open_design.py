"""The open design, as a test copy (owner, 2026-11-12).

Not product code. A decider with its tools and the checklist as help, a message writer and a report writer, as in the
split, but without code steering its choices: the goals, what it can and cannot do, and the alternatives are stated in
its prompt. Code keeps only safety checks: the application's checks on every message, one message per person per wake,
never the exact same words twice. The split supplies confirmations, sending, the writer, the report layout, reminders
and everything after the report; the menu copy supplies the checklist file.
"""

import json
import sys
from pathlib import Path
from typing import Literal

from pydantic import Field, ValidationError

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "split"))
sys.path.insert(0, str(HERE.parent / "menu"))
import menu
import split
from wasel_core.coordination.agent import WakeOutcome
from wasel_core.coordination.tools import AgentAction
from wasel_core.domain.coordination import CauseState, CoordinationRole, InboundMessage
from wasel_core.domain.records import Record
from wasel_core.geography.execution import DependencyFailure

PROMPT = {**{name: text for name, text in split.PROMPT.items() if name not in ("decide", "read_reply")},
          **{path.stem: path.read_text(encoding="utf-8") for path in (HERE / "prompts").glob("*.md")}}
TOOLS = ("order_steps", "order_details", "earlier_cases", "checklist")


# What the decider returns


class Ask(Record):
    to: Literal["merchant", "parcel_holder"]
    holder_step: int | None = None
    kind: Literal["question", "request"]
    words: tuple[str, ...] = Field(min_length=1, max_length=2)
    why: str = Field(max_length=400)


class Tell(Record):
    to: Literal["merchant", "parcel_holder", "branch_manager"]
    holder_step: int | None = None
    kind: Literal["answer", "result", "manager_update"]
    note: str = Field(max_length=800)


class OpenStep(Record):
    """One step: the case record first, then thinking, then one action (owner, 2026-11-12)."""

    record: str
    thinking: str
    next: Literal["check", "ask", "tell", "report", "wait", "close"]
    check: Literal["order_steps", "order_details", "earlier_cases", "checklist"] | None = None
    ask: tuple[Ask, ...] = Field(default=(), max_length=2)
    tell: Tell | None = None
    closing: split.Closing | None = None


SCHEMAS = {**{name: schema for name, schema in split.SCHEMAS.items() if name not in ("decide", "read_reply")},
           "decide": OpenStep}


class OpenCalls(split.Calls):
    """The split's named calls, with this copy's prompts and schemas."""

    async def ask(self, name, content, context, trace):
        seen = len(context.events)
        messages = [
            {"role": "system", "content": PROMPT[name]},
            {"role": "user", "content": json.dumps(content, ensure_ascii=False, default=str)},
        ]
        for _ in range(3):
            context.start_model()
            raw = await self.models[name].complete(messages, context)
            try:
                result = SCHEMAS[name].model_validate(json.JSONDecoder().raw_decode(raw.strip())[0])
            except (ValueError, ValidationError) as error:
                messages.append({"role": "assistant", "content": raw})
                messages.append(
                    {"role": "user", "content": f"Return one JSON object matching the schema. Problem: {str(error)[:400]}"}
                )
                continue
            cost = [e for e in context.events[seen:] if e.get("kind") == "model"]
            trace("call", name=name, result=result.model_dump(mode="json"), model=cost)
            return result
        raise DependencyFailure("invalid_model_output")


def checklist_for(reason: str | None) -> dict:
    """The checklist as help: what is often worth finding out, common causes, and what a delivery on this trip needs."""
    return {
        "note": "Help, not a script: ask what this case needs, on the list or not. Drafts, not company rules.",
        "recorded_reason": reason,
        "worth_finding_out": [
            {"fact": item["fact"], "who": item["who"], **({"when": menu.when_text(item["when"])} if item.get("when") else {})}
            for item in menu.items_for(reason) if not item.get("tool")
        ],
        "common_causes": [cause["cause"] for cause in menu.causes_for(reason)],
        "a_delivery_on_this_trip_needs": [entry["condition"] for entry in menu.CHECKLISTS["trip"]["conditions"]],
    }


class OpenAgent(split.SplitAgent):
    prompt_version = "coordination-open-test"

    # The decider reads replies itself; code keeps them word for word for the report.

    async def _read_replies(self, tools) -> None:
        return None

    def _facts(self, tools) -> list[dict]:
        participants = tools._participants()
        steps = self._thread_steps(tools)
        facts = []
        for message in tools._messages():
            if not isinstance(message, InboundMessage) or not message.text.strip():
                continue
            role = participants[message.thread_id].role
            if role not in split.PEOPLE_ROLES:
                continue
            facts.append({"id": f"F{len(facts) + 1}", "thread_id": str(message.thread_id), "role": role.value,
                          "holder_step": steps.get(str(message.thread_id)), "of": "self", "text": message.text,
                          "replaced_by": None})
        return facts

    def _said_lines(self, tools) -> tuple:
        """Each person's replies word for word, with the merchant's rejection first on their line."""
        lines = list(super()._said_lines(tools))
        rejection = f'Rejected the cancellation: "{tools._claims()[0].statement.text.strip()}"'
        label = split.ROLE_LABEL["merchant"]
        for number, line in enumerate(lines):
            if line.startswith(f"{label}: "):
                lines[number] = f"{label}: {rejection} " + line[len(label) + 2:]
                return tuple(lines)
        return (f"{label}: {rejection}", *lines)

    # What the decider sees

    def _last(self, tools, key):
        steps = self._events(tools, "open_step")
        return steps[-1].data["step"].get(key) if steps else None

    def _open_file(self, tools, stage, not_done) -> dict:
        view = self._case_file(tools, stage, [])
        for key in ("checklist", "your_chain", "facts", "asked", "open_questions", "ways_forward", "your_last_scenarios",
                    "your_last_thinking", "your_last_cause", "messages_to_people_before_report", "held_for_you",
                    "not_done", "questions_to_you"):
            view.pop(key, None)
        holder = view.pop("holder_on_record", None)
        if holder:
            view["record_shows"] = {"parcel_with": holder, "note": "What the company system shows: true unless "
                                    "something someone says points to a mistake in it."}
        view["tool_results"] = {e.data["tool"]: e.data["result"] for e in self._events(tools, "open_check")}
        view["your_record"] = self._last(tools, "record")
        view["your_last_thinking"] = self._last(tools, "thinking")
        results = [e.data["result"] for e in self._events(tools, "open_result")]
        view["earlier_steps"] = [{"next": e.data["step"]["next"], "result": results[n] if n < len(results) else None}
                                 for n, e in enumerate(self._events(tools, "open_step"))]
        if not_done:
            view["not_done"] = not_done
        return view

    def _report_case(self, tools) -> dict:
        view = self._open_file(tools, "investigating", [])
        for key in ("stage", "your_last_thinking", "earlier_steps"):
            view.pop(key, None)
        view["everything_said"] = [{"role": c.role.value, "words": c.statement.text} for c in tools._claims()]
        return view

    # The loop: the decider acts until it waits, reports or closes; code only refuses what is unsafe.

    async def _steps(self, case, tools, stage) -> WakeOutcome:
        not_done: list[str] = []
        for _ in range(split.MAX_STEPS_PER_WAKE):
            step = await self._call(tools, "decide", self._open_file(tools, stage, not_done))
            # Kept before acting, so a report written in this step uses this step's record.
            self._trace(case, "open_step", step=step.model_dump(mode="json"), stage=stage)
            not_done = await self._act(case, tools, step, stage)
            self._trace(case, "open_result", result="; ".join(not_done) if not_done else "done")
            if tools.finished is not None:
                return WakeOutcome(tools.finished)
            if step.next == "wait" and not not_done:
                return WakeOutcome("stalled", "nothing_to_wait_for")
        return WakeOutcome("stalled", "step_limit")

    async def _act(self, case, tools, step, stage) -> list[str]:
        if stage != "investigating" and step.next not in ("tell", "wait"):
            return [f"The report is with the Branch Manager (stage {stage}): only tell or wait."]
        if step.next == "check":
            if step.check is None:
                return ["next is check, but check is empty."]
            if step.check == "checklist":
                result, refused = checklist_for(self._reason(tools)), []
            else:
                result, refused = await self._run(tools, AgentAction(thought="open", tool=split.CHECK_TOOLS[step.check]))
            self._trace(case, "open_check", tool=step.check, result=result, refused=refused)
            return refused
        if step.next == "ask":
            if not step.ask:
                return ["next is ask, but ask is empty."]
            problems = []
            for ask in step.ask:
                message = split.Message(
                    role=CoordinationRole(ask.to), holder_step=ask.holder_step, kind=ask.kind, need=ask.why,
                    points=tuple(split.Point(text=words[:160], purpose="cause") for words in ask.words))
                problems += await self._deliver(case, tools, message, ask.why)
            return problems
        if step.next == "tell":
            if step.tell is None:
                return ["next is tell, but tell is empty."]
            message = split.Message(role=CoordinationRole(step.tell.to), holder_step=step.tell.holder_step,
                                    kind=step.tell.kind, need=step.tell.note)
            return await self._deliver(case, tools, message, step.tell.note)
        if step.next == "report":
            await self._send_confirmations(case, tools)
            _, refused = await self._report(case, tools)
            return refused
        if step.next == "close":
            if step.closing is None:
                return ["closing is required to close the case."]
            _, refused = await self._run(tools, AgentAction(thought="open", tool="close_case", basis="company_step",
                                                            reason=step.closing.reason,
                                                            step_sequence=step.closing.step_sequence))
            return refused
        await self._send_confirmations(case, tools)
        _, refused = await self._run(tools, AgentAction(thought="open", tool="wait", reason=(step.thinking or "wait")[:500]))
        return refused

    async def _report(self, case, tools):
        """The report, with no checklist gate. The application still refuses it while someone owes a reply."""
        try:
            tools._require_replies_in()
        except split.ToolRefused as refusal:
            return None, [str(refusal)]
        report = await self._call(tools, "write_report", self._report_case(tools))
        tools.report, tools.state_bundle = report, {"open_questions": []}
        tools.said_lines, tools.not_asked = self._said_lines(tools), ()
        causes = tools._causes()
        _, refused = await self._run(tools, AgentAction(
            thought="open", tool="update_theory", cause_number=causes[0].number if causes else None,
            cause_description=report.where_it_stands[:400], cause_state=CauseState.OPEN, evidence_refs=()))
        if refused:
            return None, refused
        return await self._run(tools, AgentAction(
            thought="open", tool="propose_to_manager", what_happened=report.where_it_stands,
            proposed_solution=report.suggestion, claim_numbers=tuple(range(1, len(tools._claims()) + 1)),
            unknowns=(), established=(), cause_tests=(), does_not_fit=()))


def open_coordinator(store, messaging, company, policy, clock, *, actor_reference, calls, limits, allowance,
                     router=None):
    return split.SplitCoordinator(
        store, messaging, company, policy,
        lambda messenger: OpenAgent(store, messenger, company, policy, None, limits=limits, allowance=allowance,
                                    clock=clock, calls=calls),
        actor_reference=actor_reference, router=router, clock=clock, calls=calls, limits=limits, allowance=allowance,
    )


def live_open_coordinator(agent_settings, store, messaging, company, policy, clock, actor_reference):
    """Luna for every call, as in the split."""
    from wasel_core.coordination.routing import ReplyRouter, RoutingDecision
    from wasel_runtime.coordination_agent import LiveCoordinationModel
    from wasel_runtime.geography.settings import load_geo_settings
    from wasel_runtime.geography.usage import UsageLedger

    luna = load_geo_settings(agent_settings)
    ledger = UsageLedger(luna.usage_ledger, luna.total_usage_usd)
    calls = OpenCalls({
        name: LiveCoordinationModel(luna, schema=schema.model_json_schema(), schema_name=f"open_{name}")
        for name, schema in SCHEMAS.items()
    })
    router = ReplyRouter(LiveCoordinationModel(luna, schema=RoutingDecision.model_json_schema(),
                                               schema_name="coordination_reply_route"),
                         limits=luna.limits, allowance=ledger)
    return open_coordinator(store, messaging, company, policy, clock, actor_reference=actor_reference, calls=calls,
                            limits=luna.limits, allowance=ledger, router=router)

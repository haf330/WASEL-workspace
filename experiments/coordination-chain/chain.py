"""A rough test copy of the agent's loop: one chained step at a time, as support staff work.

Not product code. It reuses the application's checked tools, so its safety rules still apply, and
turns off only the rules this idea replaces: ask everyone first, and save causes before asking.
Once a report has gone to the manager, the application's old step loop still runs the case.
"""

import json
from contextlib import contextmanager
from pathlib import Path
from typing import Literal

from pydantic import Field, ValidationError
from wasel_core.coordination import tools as tool_rules
from wasel_core.coordination.agent import CaseCoordinator, ToolLoopAgent, WakeOutcome
from wasel_core.coordination.routing import ReplyRouter, RoutingDecision
from wasel_core.coordination.tools import AgentAction, CaseTools, ToolRefused
from wasel_core.domain.coordination import CauseState, CoordinationRole
from wasel_core.domain.records import Record
from wasel_core.geography.execution import DependencyFailure
from wasel_core.memory.database import MemoryConflict
from wasel_runtime.coordination_agent import LiveCoordinationModel
from wasel_runtime.geography.settings import load_geo_settings
from wasel_runtime.geography.usage import UsageLedger

CHAIN_INSTRUCTIONS = Path(__file__).with_name("chain_instructions.md").read_text(encoding="utf-8")
MAX_STEPS_PER_WAKE = 8
# No limit for now (owner, 2026-11-04): this only stops a runaway test.
MAX_QUESTIONS_PER_PERSON = 50
CHECK_TOOLS = {
    "order_steps": "read_order",
    "order_details": "read_order_details",
    "earlier_cases": "read_earlier_cases",
    "compare_phones": "compare_phones",
}


class Check(Record):
    tool: Literal["order_steps", "order_details", "earlier_cases", "compare_phones"]
    first_value: str | None = Field(default=None, max_length=60)
    second_value: str | None = Field(default=None, max_length=60)


class Ask(Record):
    role: CoordinationRole
    holder_step: int | None = None
    text: str = Field(max_length=1500)
    arabic_text: str | None = Field(default=None, max_length=1500)


class Report(Record):
    problem_clear: bool
    problem: str = Field(max_length=400)
    record_error: str | None = Field(default=None, max_length=500)
    suggestion: str = Field(max_length=800)
    why: str = Field(max_length=800)
    if_no_response: str | None = Field(default=None, max_length=500)
    what_happened: str = Field(max_length=1500)
    key_steps: tuple[str, ...] = ()
    unknowns: tuple[str, ...] = ()


class Closing(Record):
    reason: str = Field(max_length=500)
    step_sequence: int


class ChainStep(Record):
    learned: str
    means: str
    still_need: str | None = None
    next: Literal["check", "ask", "tell", "report", "wait", "close"]
    why: str
    check: Check | None = None
    ask: Ask | None = None
    report: Report | None = None
    closing: Closing | None = None


@contextmanager
def chain_rules():
    """Only this copy drops these two rules, and only while it is working."""
    saved = tool_rules.ASK_EVERYONE_FIRST, tool_rules.MIN_CAUSES_TO_ASK
    tool_rules.ASK_EVERYONE_FIRST, tool_rules.MIN_CAUSES_TO_ASK = False, 0
    try:
        yield
    finally:
        tool_rules.ASK_EVERYONE_FIRST, tool_rules.MIN_CAUSES_TO_ASK = saved


class ChainTools(CaseTools):
    report: Report | None = None
    telling = False
    told: frozenset = frozenset()

    def question_limit(self) -> int:
        return MAX_QUESTIONS_PER_PERSON

    def _schedule_silence(self, role, thread) -> None:
        # A message that expects no reply must not wait for one.
        if self.telling:
            self.told = self.told | {thread.recipient.recipient_reference}
            return
        super()._schedule_silence(role, thread)

    def _unanswered(self):
        return [item for item in super()._unanswered() if item[1] not in self.told]

    def chain(self) -> list[dict]:
        return [
            event.data
            for event in self.store.case_trace(self.merchant_id, self.case.case_id)
            if event.kind == "chain_step"
        ]

    def _render(self, what, solution, claims, conflicts, unknowns, checked, undetermined=None):
        """The manager reads the problem, the suggestion, and the chain that led to them."""
        report = self.report
        lines = ["SIMULATED - no real delivery"] if self.policy.simulated else []
        lines += [
            f"WASEL report for order {self.case.company_order_number}",
            f"Case: {self.case.case_id}",
            "",
            "Where it stands:" if report.problem_clear else "Could not determine the cause:",
            report.problem,
        ]
        if report.record_error:
            lines += ["", "Error on the record:", report.record_error]
        lines += ["", "Suggested next move:", solution, "", "Why:", report.why]
        if report.if_no_response:
            lines += ["", "If they stay silent:", report.if_no_response]
        lines += ["", "How WASEL got here:"]
        steps = report.key_steps or tuple(step["step"]["means"] for step in self.chain())
        lines += [f"{number}. {text}" for number, text in enumerate(steps, start=1)]
        lines += ["", "What happened:", what, "", "Who said what:"]
        lines += [
            f'- {claim.role.label} ({self._display(claim.statement.actor_reference)}): '
            f'"{claim.statement.text}"'
            for _, claim in claims
        ]
        lines += ["", "Not known:"]
        lines += [f"- {item}" for item in unknowns] or ["- Nothing recorded."]
        lines += [
            "",
            (
                "Please reply: approve, change (say how) or decline. You apply any change in the "
                "company system; WASEL changes nothing."
            ),
        ]
        return "\n".join(lines)


class ChainAgent(ToolLoopAgent):
    prompt_version = "coordination-chain-test"

    async def _loop(self, case, tools, context) -> WakeOutcome:
        if tools._proposal() is not None:
            # Later stages are not part of this test.
            return await super()._loop(case, tools, context)
        tools.__class__ = ChainTools
        tools.report = None
        tools.checked_conclusion = True
        # The application refuses questions after silence unless a reviewer sent the case back.
        # Here the agent weighs its options after silence (owner, 2026-11-04).
        tools.sent_back_this_wake = 1
        tools.save_replies_as_claims()
        with chain_rules():
            return await self._steps(case, tools, context)

    async def _steps(self, case, tools, context) -> WakeOutcome:
        not_done: list[str] = []
        for _ in range(MAX_STEPS_PER_WAKE):
            context.start_model()
            seen = len(context.events)
            raw = await self.model.complete(self._messages(tools, not_done), context)
            cost = [e for e in context.events[seen:] if e.get("kind") == "model"]
            try:
                step = ChainStep.model_validate(json.JSONDecoder().raw_decode(raw.strip())[0])
            except (ValueError, ValidationError):
                context.corrections += 1
                self._trace(case, "invalid_model_output", model=cost)
                if context.corrections > context.limits.output_corrections:
                    raise DependencyFailure("invalid_model_output") from None
                not_done = ["Your last reply was not one JSON object matching the schema."]
                continue
            self._trace(case, "chain_step", step=step.model_dump(mode="json"), model=cost)
            result, not_done = await self._carry_out(case, tools, step)
            if result is not None or not_done:
                self._trace(case, "chain_result", result=result, refused=not_done)
            if tools.finished is not None:
                return WakeOutcome(tools.finished)
        return WakeOutcome("stalled", "step_limit")

    def _messages(self, tools, not_done) -> list[dict]:
        view = tools.observation()
        for key in ("your_latest_thinking", "working_theory", "claims", "latest_proposal"):
            view.pop(key, None)
        steps = view["case"]["current_order"]["steps"]
        last = steps[-1]
        merchant = tools._claims()[0].statement.text
        view["opening_messages"] = {
            "from_whoever_asked_to_cancel": " ".join(
                str(last[key]) for key in ("reason", "detail") if last.get(key)
            ),
            "from_the_merchant": merchant,
        }
        view["your_chain"] = self._chain_view(tools)
        if not_done:
            view["not_done"] = not_done
        return [
            {"role": "system", "content": CHAIN_INSTRUCTIONS},
            {"role": "user", "content": json.dumps(view, ensure_ascii=False, default=str)},
        ]

    def _chain_view(self, tools) -> list[dict]:
        """Every earlier step and tool result, so each step can build on the last."""
        chain = []
        for event in tools.store.case_trace(tools.merchant_id, tools.case.case_id):
            if event.kind == "chain_step":
                step = event.data["step"]
                chain.append({key: step[key] for key in ("learned", "means", "next", "why")})
                if step["ask"]:
                    chain[-1]["asked"] = {"who": step["ask"]["role"], "text": step["ask"]["text"]}
            elif event.kind == "chain_result" and chain:
                chain[-1]["result"] = event.data["result"]
                chain[-1]["refused"] = event.data["refused"]
        return chain

    async def _carry_out(self, case, tools, step) -> tuple[dict | None, list[str]]:
        if step.next == "check":
            if step.check is None:
                return None, ["next is check, but check is empty."]
            return await self._run_action(
                tools,
                AgentAction(
                    thought="chain",
                    tool=CHECK_TOOLS[step.check.tool],
                    first_value=step.check.first_value,
                    second_value=step.check.second_value,
                ),
            )
        if step.next == "ask":
            return await self._ask(case, tools, step)
        if step.next == "tell":
            return await self._tell(case, tools, step)
        if step.next == "report":
            return await self._report(tools, step)
        if step.next == "close":
            if step.closing is None:
                return None, ["closing is required to close the case."]
            return await self._run_action(
                tools,
                AgentAction(
                    thought="chain",
                    tool="close_case",
                    basis="company_step",
                    reason=step.closing.reason,
                    step_sequence=step.closing.step_sequence,
                ),
            )
        return await self._run_action(
            tools, AgentAction(thought="chain", tool="wait", reason=step.why[:500])
        )

    async def _run_action(self, tools, action) -> tuple[dict | None, list[str]]:
        try:
            return await tools.dispatch(action), []
        except (ToolRefused, MemoryConflict) as refusal:
            return None, [str(refusal)]

    def _message(self, case, step) -> AgentAction:
        ask = step.ask
        number = case.company_order_number
        return AgentAction(
            thought="chain",
            tool="message_person",
            role=ask.role,
            holder_step=ask.holder_step,
            text=ask.text if number in ask.text else f"Order {number}: {ask.text}",
            arabic_text=ask.arabic_text,
            what_answer_changes=step.why[:400],
            established=(),
            cause_tests=(),
            does_not_fit=(),
        )

    async def _tell(self, case, tools, step) -> tuple[dict | None, list[str]]:
        if step.ask is None:
            return None, ["next is tell, but ask is empty."]
        tools.telling = True
        try:
            return await self._run_action(tools, self._message(case, step))
        finally:
            tools.telling = False

    async def _ask(self, case, tools, step) -> tuple[dict | None, list[str]]:
        if step.ask is None:
            return None, ["next is ask, but ask is empty."]
        result, refused = await self._run_action(tools, self._message(case, step))
        if refused:
            return None, refused
        _, refused = await self._run_action(
            tools, AgentAction(thought="chain", tool="wait", reason="question sent")
        )
        return result, refused

    async def _report(self, tools, step) -> tuple[dict | None, list[str]]:
        report = step.report
        if report is None:
            return None, ["report is required to report."]
        tools.report = report
        # The application's proposal tool needs a saved theory; it is not shown to the manager.
        causes = tools._causes()
        _, refused = await self._run_action(
            tools,
            AgentAction(
                thought="chain",
                tool="update_theory",
                cause_number=causes[0].number if causes else None,
                cause_description=report.problem,
                cause_state=CauseState.OPEN,
                evidence_refs=(),
            ),
        )
        if refused:
            return None, refused
        return await self._run_action(
            tools,
            AgentAction(
                thought="chain",
                tool="propose_to_manager",
                what_happened=report.what_happened,
                proposed_solution=report.suggestion,
                claim_numbers=tuple(range(1, len(tools._claims()) + 1)),
                unknowns=report.unknowns,
                established=(),
                cause_tests=(),
                does_not_fit=(),
            ),
        )


class ChainModel:
    """The chain's schema while investigating; the step loop's schema after the report."""

    def __init__(self, chain_model, step_model):
        self.chain_model, self.step_model = chain_model, step_model

    async def complete(self, messages, context):
        chain = messages[0]["content"] == CHAIN_INSTRUCTIONS
        return await (self.chain_model if chain else self.step_model).complete(messages, context)


def chain_coordinator(settings_path, store, messaging, company, policy, clock, actor_reference):
    """The chain agent on the agent's settings, with no reviewer."""
    settings = load_geo_settings(settings_path)
    ledger = UsageLedger(settings.usage_ledger, settings.total_usage_usd)
    model = ChainModel(
        LiveCoordinationModel(
            settings, schema=ChainStep.model_json_schema(), schema_name="coordination_chain_step"
        ),
        LiveCoordinationModel(settings),
    )
    return CaseCoordinator(
        store,
        messaging,
        company,
        policy,
        lambda messenger: ChainAgent(
            store,
            messenger,
            company,
            policy,
            model,
            limits=settings.limits,
            allowance=ledger,
            clock=clock,
        ),
        actor_reference=actor_reference,
        router=ReplyRouter(
            LiveCoordinationModel(
                settings,
                schema=RoutingDecision.model_json_schema(),
                schema_name="coordination_reply_route",
            ),
            limits=settings.limits,
            allowance=ledger,
        ),
        clock=clock,
    )

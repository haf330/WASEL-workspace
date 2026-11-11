"""The split design, as a test copy: decide, write and send, each with its own prompt.

Not product code. Owner decisions are in `../draft_split_prompts.md`. It reuses the application's
checked tools and stores, so every code check on sending still applies. Model calls are named, so
offline checks can script each one.
"""

import json
import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Literal
from zoneinfo import ZoneInfo

from pydantic import Field, ValidationError, model_validator
from wasel_core.coordination.agent import CaseCoordinator, ToolLoopAgent, WakeOutcome
from wasel_core.coordination.compare import phones_in
from wasel_core.coordination.routing import ReplyRouter, RoutingDecision
from wasel_core.coordination.tools import AgentAction, CaseTools, ToolRefused
from wasel_core.domain.coordination import (
    CaseTraceEvent,
    CauseState,
    CommitmentState,
    CoordinationRole,
    InboundMessage,
    OutboundMessage,
    OutboundState,
    ProposalState,
)
from wasel_core.domain.records import Record
from wasel_core.geography.execution import DependencyFailure, EvaluationContext
from wasel_core.memory.database import MemoryConflict

PROMPTS = Path(__file__).with_name("prompts")
PROMPT = {path.stem: path.read_text(encoding="utf-8") for path in PROMPTS.glob("*.md")}
# What each role may do, a draft (owner, 2026-11-07); company facts stay under T009.
ROLES = json.loads(Path(__file__).with_name("roles.json").read_text(encoding="utf-8"))["limits"]
# Checklists per recorded reason (owner, 2026-11-10): drafts until T009.
CHECKLISTS = json.loads(Path(__file__).with_name("checklists.json").read_text(encoding="utf-8"))
POINT_LIMIT = 90
COVERED = ("answered", "checked", "not needed", "nobody to ask", "asked twice, not answered", "no reply")
LOCAL = ZoneInfo("Asia/Beirut")
MAX_STEPS_PER_WAKE = 8
# No limit for now (owner, 2026-11-04): this only stops a runaway test.
MAX_QUESTIONS_PER_PERSON = 50
CHECK_TOOLS = {
    "order_steps": "read_order",
    "order_details": "read_order_details",
    "earlier_cases": "read_earlier_cases",
}
PEOPLE_ROLES = (CoordinationRole.MERCHANT, CoordinationRole.PARCEL_HOLDER)
EXPECTS_REPLY = ("question", "request", "confirmation")
CONFIRMATION = (
    "Order {number}: please check these details and tell us if anything is wrong. "
    "Customer: {customer_name}. Phone: {customer_phone}. Address: {address}. "
    "Price to collect: {order_price}.\n\n"
    "الطلب {number}: يرجى التحقق من هذه التفاصيل وإخبارنا إن كان فيها أي خطأ. "
    "الزبون: {customer_name}. الهاتف: {customer_phone}. العنوان: {address}. "
    "المبلغ المطلوب: {order_price}."
)


# What each model call returns


class Point(Record):
    """One thing a question or request asks (stage two, owner 2026-11-10): what it is for, and what it asks again."""

    text: str = Field(max_length=160)
    # handover: what the manager needs to arrange the next step, as someone already said it (owner, 2026-11-11, R107).
    purpose: Literal["cause", "way_forward", "handover"]
    # For a way forward: `ability` asks whoever would have to act whether they can; `condition` is anything else it needs.
    step: Literal["ability", "condition"] | None = None
    repeats: str | None = Field(default=None, max_length=12)
    item: str | None = Field(default=None, max_length=8)  # the checklist item it covers

    @model_validator(mode="after")
    def _way_forward_has_a_step(self):
        if self.purpose == "way_forward" and self.step is None:
            raise ValueError("a way_forward point needs step: ability or condition")
        return self


class Message(Record):
    role: CoordinationRole
    holder_step: int | None = None
    kind: Literal["question", "request", "answer", "result", "manager_update"]
    need: str = Field(max_length=800)
    share: str | None = Field(default=None, max_length=800)
    # The one or two things a question or request asks, a few words each; code keeps them and whether they were answered.
    points: tuple[Point, ...] = Field(default=(), max_length=2)


class Closing(Record):
    reason: str = Field(max_length=500)
    step_sequence: int


# Redesign stage one (owner, 2026-11-10): code keeps what people said and what was asked, so the
# deciding call no longer retells the case or rewrites person states each step.


class ContactRef(Record):
    # Factual questions go only to people WASEL can reach; the manager is not a fact source.
    role: Literal["merchant", "parcel_holder"]
    holder_step: int | None = None


class AccountSide(Record):
    source: Literal["merchant", "parcel_holder", "customer", "record"]
    holder_step: int | None = None
    text: str = Field(max_length=200)


class Difference(Record):
    first: AccountSide
    second: AccountSide


class OpenQuestion(Record):
    id: str = Field(max_length=12)
    question: str = Field(max_length=240)
    ask: ContactRef | None = None
    why: str = Field(max_length=160)


ROLE_LABEL = {"merchant": "Merchant", "parcel_holder": "Parcel holder", "customer": "Customer", "record": "Record"}


SIMULATED_PREFIX = "SIMULATED - no real delivery\n"


def _trimmed(view: dict) -> dict:
    """Drop what the case file says twice or that means nothing to the model (2026-11-09 cleanup)."""
    for key in ("now", "not_yet_answered_by"):
        view.pop(key, None)
    if not view.get("follow_through"):
        view.pop("follow_through", None)
    people = view.get("people") or {}
    people.pop("current_holder", None)
    entries = [people.get(role) for role in ("merchant", "branch_manager")]
    entries += list(people.get("people_who_held_the_parcel") or ())
    for entry in entries:
        if isinstance(entry, dict):
            entry.pop("waiting_for_their_reply", None)
            entry.pop("questions_left", None)
    for message in view.get("messages") or ():
        if isinstance(message.get("text"), str) and message["text"].startswith(SIMULATED_PREFIX):
            message["text"] = message["text"][len(SIMULATED_PREFIX):]
    return view


def _sentence(text: str) -> str:
    text = text.strip()
    # A full stop inside a closing quote already ends the sentence (R091: "Customer refused.".).
    return text if text.rstrip("\"'”’)").endswith((".", "!", "?")) else text + "."


def _who(ref: dict) -> str:
    role = ref.get("role") or ref.get("source")
    # No fixed "(through the merchant)" for the customer: the story says who passed each part on (R091).
    return ROLE_LABEL.get(role, role)


# The parcel state was removed on 2026-11-09 (owner): it pushed the agent toward the parcel question.


class WayForward(Record):
    outcome: str = Field(max_length=200)
    has: tuple[str, ...] = ()
    needs: tuple[str, ...] = ()
    missing: tuple[str, ...] = ()  # ids of open_questions in the same step
    blocked_by: str | None = Field(default=None, max_length=300)


class Scenario(Record):
    """One possible story of the whole situation (owner, 2026-11-06: Tree of Thoughts style)."""

    story: str = Field(max_length=400)
    fits: str = Field(max_length=400)
    does_not_fit: str = Field(max_length=400)
    would_show: str = Field(max_length=300)
    plausibility: Literal["high", "medium", "low"]


class Skip(Record):
    item: str = Field(max_length=40)
    because: str = Field(max_length=300)


class Cause(Record):
    state: Literal["open", "found", "cannot_be_found"]
    text: str | None = Field(default=None, max_length=400)


class DecideStep(Record):
    # First and unlimited, so the model reasons before it commits (M56); it replaces the separate thinking field.
    thinking: str
    scenarios: tuple[Scenario, ...] = ()
    most_plausible: str | None = Field(default=None, max_length=600)
    cause: Cause
    # Whether a fix within the same outing is still possible (owner, 2026-11-11: stop rule after R104).
    outing: Literal["possible", "ruled_out", "unknown"] = "unknown"
    skip: tuple[Skip, ...] = ()
    open_questions: tuple[OpenQuestion, ...] = ()
    ways_forward: tuple[WayForward, ...] = ()
    # The chain's learned/means/still_need were removed in the 2026-11-09 cleanup: the situation carries them.
    next: Literal["check", "ask", "tell", "report", "wait", "close"]
    why: str
    check: Literal["order_steps", "order_details", "earlier_cases"] | None = None
    message: Message | None = None
    closing: Closing | None = None

    @model_validator(mode="after")
    def _missing_names_open_questions(self):
        ids = {question.id for question in self.open_questions}
        unknown = sorted({ref for way in self.ways_forward for ref in way.missing} - ids)
        if unknown:
            raise ValueError(f"ways_forward.missing names ids not in open_questions: {', '.join(unknown)}")
        return self


class Written(Record):
    text: str = Field(max_length=1500)
    arabic_text: str | None = Field(default=None, max_length=1500)


class Report(Record):
    problem_clear: bool
    where_it_stands: str = Field(max_length=500)
    record_errors: tuple[str, ...] = ()
    differences: tuple[Difference, ...] = ()
    suggestion: str = Field(max_length=800)
    why: str = Field(max_length=800)
    if_no_response: str | None = Field(default=None, max_length=500)


class Said(Record):
    """One thing a reply says, as the person's own or as passed on from the customer."""

    text: str = Field(max_length=300)
    of: Literal["self", "customer"] = "self"


class PointRead(Record):
    id: str = Field(max_length=12)
    answered: bool


class ReplyRead(Record):
    said: tuple[Said, ...] = ()
    replaces: tuple[str, ...] = ()
    points: tuple[PointRead, ...] = ()
    asks_us: str | None = Field(default=None, max_length=300)
    # Whether this reply says the parcel is, or is not, physically with this person (owner, 2026-11-11).
    parcel_with_them: Literal["yes", "no"] | None = None


class Correction(Record):
    field: Literal["customer_name", "customer_phone", "address", "order_price"]
    their_value: str | None = None


class ConfirmationRead(Record):
    status: Literal["confirmed", "corrected", "not_addressed"]
    corrections: tuple[Correction, ...] = ()


class DecisionRead(Record):
    kind: Literal["approve", "change", "decline", "task", "unclear"]
    quote: str | None = None
    what_happens: str | None = None
    who_must_act: tuple[Literal["merchant", "parcel_holder"], ...] = ()
    task: str | None = None
    question_to_manager: str | None = None


class FollowThroughRead(Record):
    answer: Literal["will_apply", "will_not", "unclear"]
    quote: str | None = None


SCHEMAS = {
    "decide": DecideStep,
    "write_message": Written,
    "write_report": Report,
    "read_confirmation": ConfirmationRead,
    "read_reply": ReplyRead,
    "read_decision": DecisionRead,
    "read_follow_through": FollowThroughRead,
}


@dataclass
class Calls:
    """One model per named call. Live: Luna for all (owner removed the reviewers, 2026-11-06)."""

    models: dict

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


class SplitTools(CaseTools):
    report: Report | None = None
    state_bundle: dict | None = None
    said_lines: tuple = ()
    not_asked: tuple = ()
    telling = False
    told: frozenset = frozenset()

    def question_limit(self) -> int:
        return MAX_QUESTIONS_PER_PERSON

    def _schedule_silence(self, role, thread) -> None:
        if self.telling:
            self.told = self.told | {thread.recipient.recipient_reference}
            return
        super()._schedule_silence(role, thread)

    def _unanswered(self):
        return [item for item in super()._unanswered() if item[1] not in self.told]

    def _render(self, what, solution, claims, conflicts, unknowns, checked, undetermined=None):
        # Shape from the judged state redesign (owner-approved 2026-11-08): the suggestion,
        # one line per person, the differences and the open questions; exact words stay in the case record.
        report = self.report
        bundle = getattr(self, "state_bundle", None) or {}
        lines = ["SIMULATED - no real delivery"] if self.policy.simulated else []
        lines += [
            f"WASEL report for order {self.case.company_order_number}",
            f"Case: {self.case.case_id}",
            "",
            "Where it stands:" if report.problem_clear else "Could not determine the cause:",
            report.where_it_stands,
        ]
        if report.record_errors:
            lines += ["", "Errors on the record:", *[f"- {item}" for item in report.record_errors]]
        lines += ["", "Suggested next move:", solution, "", "Why:", report.why]
        if report.if_no_response:
            lines += ["", "If they stay silent:", report.if_no_response]
        if self.said_lines:
            lines += ["", "What each person said:", *[f"- {line}" for line in self.said_lines]]
        differences = [item.model_dump(mode="json") for item in report.differences]
        if differences:
            lines += ["", "Where accounts differ:"]
            for item in differences:
                first, second = item["first"], item["second"]
                lines.append(f"- {_who(first)}: {_sentence(first['text'])} {_who(second)}: {_sentence(second['text'])}")
        questions = bundle.get("open_questions") or []
        if questions:
            lines += ["", "Still open:", *[f"- {item['question']}" for item in questions]]
        if self.not_asked:
            lines += ["", "Not asked, as not needed:", *[f"- {line}" for line in self.not_asked]]
        lines += ["", "Reply with what should happen."]
        return "\n".join(lines)


class SplitAgent(ToolLoopAgent):
    prompt_version = "coordination-split-test"

    def __init__(self, *args, calls: Calls, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.calls = calls

    # Memory kept in the case trace

    def _events(self, tools, kind):
        return [e for e in tools.store.case_trace(tools.merchant_id, tools.case.case_id) if e.kind == kind]

    async def _call(self, tools, name, content):
        trace = lambda kind, **data: self._trace(tools.case, kind, **data)
        return await self.calls.ask(name, content, tools.model_context, trace)

    # The wake

    async def _loop(self, case, tools, context) -> WakeOutcome:
        tools.__class__ = SplitTools
        tools.report, tools.telling, tools.told = None, False, frozenset()
        tools.state_bundle = None
        tools.said_lines = ()
        tools.not_asked = ()
        tools.checked_conclusion = True
        tools.model_context = context
        tools.confirm_values = None
        tools.save_replies_as_claims()
        await self._load_confirm_values(tools)
        await self._read_confirmations(tools)
        await self._read_replies(tools)
        proposal = tools._proposal()
        if proposal is not None and proposal.state == ProposalState.PENDING:
            if tools.wake.reason == f"reply_from_{CoordinationRole.BRANCH_MANAGER.value}":
                return await self._after_report(case, tools)
            return await self._steps(case, tools, "report_with_manager")
        if proposal is not None and not self._manager_task(tools):
            if await self._follow_through(case, tools) and tools.finished is not None:
                return WakeOutcome(tools.finished)
            return await self._steps(case, tools, "decided")
        return await self._steps(case, tools, "investigating")

    def _manager_task(self, tools) -> str | None:
        proposal = tools._proposal()
        for event in reversed(self._events(tools, "manager_task")):
            if proposal is not None and event.data["proposal_id"] == str(proposal.proposal_id):
                return event.data["task"]
        return None

    async def _steps(self, case, tools, stage) -> WakeOutcome:
        not_done: list[str] = []
        for _ in range(MAX_STEPS_PER_WAKE):
            step = await self._call(tools, "decide", self._case_file(tools, stage, not_done))
            self._trace(case, "chain_step", step=step.model_dump(mode="json"), stage=stage)
            result, not_done = await self._carry_out(case, tools, step, stage)
            if result is not None or not_done:
                self._trace(case, "chain_result", result=result, refused=not_done)
            if tools.finished is not None:
                return WakeOutcome(tools.finished)
        return WakeOutcome("stalled", "step_limit")

    async def _carry_out(self, case, tools, step, stage):
        unread = self._unread_skips(tools, step)
        if unread:
            return None, [(f"skip names {', '.join(unread)}, which match no checklist id. Give one id per skip, "
                           "such as \"N2\", and say why in because.")]
        allowed = ("tell", "wait") if stage != "investigating" else None
        if allowed and step.next not in allowed:
            return None, [f"At stage {stage} only tell and wait are allowed."]
        if step.next == "check":
            if step.check is None:
                return None, ["next is check, but check is empty."]
            return await self._run(tools, AgentAction(thought="split", tool=CHECK_TOOLS[step.check]))
        if step.next in ("ask", "tell"):
            message = step.message
            if message is None:
                return None, [f"next is {step.next}, but message is empty."]
            expects = message.kind in ("question", "request")
            if expects != (step.next == "ask"):
                return None, ["ask is for question or request; tell is for answer, result or manager_update."]
            if message.kind == "manager_update" and message.role != CoordinationRole.BRANCH_MANAGER:
                return None, ["A manager_update goes to the branch_manager."]
            if message.kind == "answer" and not self._has_written(tools, message):
                return None, [f"{message.role.value} has not written anything to answer. Tell them nothing."]
            asks_person = expects and message.role in PEOPLE_ROLES
            if asks_person and not message.points:
                return None, ["Give the one or two things you ask in message.points, a few words each."]
            if asks_person:
                broken = self._rules_broken(tools, step, message)
                if broken:
                    self._trace(case, "rule_refused", message=message.model_dump(mode="json"), problems=broken)
                    return None, broken
            if expects and stage == "investigating":
                waiting = self._open_question_elsewhere(tools, message)
                if waiting:
                    # Owner: one by one as evidence arrives. Silence past the deadline frees it.
                    refusal = (
                        f"Your question to {waiting} is still unanswered, and their answer may change "
                        "what to ask next. Wait for it."
                    )
                    return None, [refusal]
            problems = await self._deliver(case, tools, message, step.why)
            if problems:
                return None, problems
            if asks_person:
                self._note_asked(tools, message)
            if step.next == "ask":
                await self._send_confirmations(case, tools)
                return await self._run(tools, AgentAction(thought="split", tool="wait", reason="question sent"))
            return {"sent": True}, []
        if step.next == "report":
            await self._send_confirmations(case, tools)
            return await self._report(case, tools)
        if step.next == "close":
            if step.closing is None:
                return None, ["closing is required to close the case."]
            return await self._run(
                tools,
                AgentAction(
                    thought="split",
                    tool="close_case",
                    basis="company_step",
                    reason=step.closing.reason,
                    step_sequence=step.closing.step_sequence,
                ),
            )
        await self._send_confirmations(case, tools)
        return await self._run(tools, AgentAction(thought="split", tool="wait", reason=step.why[:500]))

    def _unconfirmed(self, tools, thread) -> bool:
        """They were sent the details to confirm and have not confirmed or corrected them."""
        if thread is None:
            return False
        key = str(thread.thread_id)
        if key not in {e.data["thread_id"] for e in self._events(tools, "confirmation_sent")}:
            return False
        reads = [e.data["read"]["status"] for e in self._events(tools, "confirmation_read")
                 if e.data["thread_id"] == key]
        return not any(status in ("confirmed", "corrected") for status in reads)

    def _has_written(self, tools, message) -> bool:
        """An answer needs something they wrote; the merchant's rejection counts."""
        if message.role == CoordinationRole.MERCHANT:
            return True
        contact = tools._contact(message.role, message.holder_step)
        thread = tools.store.find_thread(contact) if contact else None
        return thread is not None and any(
            isinstance(m, InboundMessage) for m in tools.store.thread_messages(thread.thread_id)
        )

    def _open_question_elsewhere(self, tools, message) -> str | None:
        """Someone else who has the agent's own question, not just a confirmation, unanswered."""
        target = tools._contact(message.role, message.holder_step)
        participants = tools._participants()
        for thread_id, participant in participants.items():
            thread = tools.store.load_thread(thread_id)
            if target is not None and thread.recipient == target:
                continue
            if not tools._awaiting_reply(thread_id):
                continue
            last = [m for m in tools.store.thread_messages(thread_id) if isinstance(m, OutboundMessage)]
            if last and last[-1].dedupe_key.startswith("wake:") and not last[-1].dedupe_key.startswith(
                "wake:confirm:"
            ):
                return participant.role.value
        return None

    async def _run(self, tools, action):
        try:
            return await tools.dispatch(action), []
        except (ToolRefused, MemoryConflict) as refusal:
            return None, [str(refusal)]

    # What the deciding call sees

    def _local(self, moment) -> str:
        value = datetime.fromisoformat(str(moment)) if not isinstance(moment, datetime) else moment
        return value.astimezone(LOCAL).strftime("%A %d %B, %H:%M")

    def _case_file(self, tools, stage, not_done) -> dict:
        view = tools.observation()
        for key in ("your_latest_thinking", "working_theory", "claims", "latest_proposal", "evidence"):
            view.pop(key, None)
        view["now_local"] = self._local(tools.clock())
        for message in view["messages"]:
            message["at"] = self._local(message["at"])
        steps = view["case"]["current_order"]["steps"]
        for step in steps:
            step["recorded_at_local"] = self._local(step.pop("occurred_at"))
        last = steps[-1]
        view["opening_messages"] = {
            "from_whoever_asked_to_cancel": " ".join(
                str(last[key]) for key in ("reason", "detail") if last.get(key)
            ),
            "from_the_merchant": tools._claims()[0].statement.text,
        }
        holder = tools.history.current_step.holder
        view["holder_on_record"] = {
            "kind": holder.kind,
            "name": holder.display_name or holder.reference,
        }
        view["role_limits"] = ROLES
        view["confirmations"] = self._confirmations_view(tools)
        view["waiting_for"] = self._waiting_view(tools)
        view["held_for_you"] = self._held_view(tools)
        view["your_chain"] = self._chain_view(tools)
        view["facts"] = self._facts_view(tools)
        view["asked"] = [
            {key: point[key] for key in ("id", "to", "holder_step", "point", "purpose", "step", "kind", "state")
             if point.get(key) is not None}
            for point in self._asked(tools)
        ]
        view["messages_to_people_before_report"] = self._messages_before_report(tools)
        view["checklist"] = {"reason": self._reason(tools), "items": [
            {key: item[key] for key in ("id", "fact", "who", "stage", "required", "skip_when", "status", "because")
             if key in item}
            for item in self._checklist(tools)]}
        cause = self._last_cause(tools)
        if cause:
            view["your_last_cause"] = cause
        asking = self._questions_to_us(tools)
        if asking:
            view["questions_to_you"] = asking
        bundle = self._bundle(tools)
        view["open_questions"] = bundle.get("open_questions", [])
        view["ways_forward"] = bundle.get("ways_forward", [])
        view["your_last_scenarios"] = self._scenarios(tools)
        view["your_last_thinking"] = self._last_thinking(tools)
        view["stage"] = stage
        task = self._manager_task(tools)
        if task:
            view["manager_instruction"] = task
        if not_done:
            view["not_done"] = not_done
        return _trimmed(view)

    STATE_KEYS = ("open_questions", "ways_forward")

    def _bundle(self, tools) -> dict:
        """The open questions and ways forward of the latest step, taken together so ids match."""
        steps = self._events(tools, "chain_step")
        return {key: steps[-1].data["step"].get(key) for key in self.STATE_KEYS} if steps else {}

    # Checklists (stage three, owner 2026-11-10)

    def _reason(self, tools) -> str | None:
        steps = tools._order_view()["steps"]
        return steps[-1].get("reason") if steps else None

    def _checklist(self, tools) -> list[dict]:
        """The items for this case's recorded reason, the general ones and the way-forward ones, each with its status."""
        items = list(CHECKLISTS["general"]) + list(CHECKLISTS["reasons"].get(self._reason(tools) or "", ()))
        items += list(CHECKLISTS["way_forward"])
        asked = self._asked(tools)
        checked = {event.data["step"].get("check") for event in self._events(tools, "chain_step")
                   if event.data["step"].get("next") == "check"}
        skips = {}
        known = {item["id"] for item in items}
        for event in self._events(tools, "chain_step"):
            for skip in event.data["step"].get("skip") or ():
                for item_id in self._skip_ids(skip["item"], known):
                    skips[item_id] = skip["because"]
        result = []
        for item in items:
            status = "open"
            points = [p for p in asked if p.get("item") == item["id"]]
            never = item["skip_when"].startswith("never")
            if item.get("tool"):
                status = "checked" if item["tool"] in checked else "open"
            elif any(p["state"] == "answered" for p in points):
                status = "answered"
            elif any(p["state"] == "waiting" for p in points):
                status = "asked, waiting"
            elif item["who"] in ("merchant", "parcel_holder") and tools._contact(CoordinationRole(item["who"])) is None:
                status = "nobody to ask"
            elif any(p["state"] == "no reply" for p in points):
                status = "no reply"
            elif len(points) >= 2:
                status = "asked twice, not answered"
            elif points:
                status = "asked once, not answered"
            # A reasoned skip covers any item not yet answered, asked before or not (R106 stalled on this).
            if status in ("open", "asked once, not answered") and item["id"] in skips and not never:
                status = "not needed"
            entry = {**item, "status": status}
            if status == "not needed":
                entry["because"] = skips[item["id"]]
            result.append(entry)
        return result

    def _parcel_not_with_holder(self, tools) -> bool:
        """The latest thing any parcel holder said about having the parcel, if anything, is that they do not."""
        latest = None
        for event in self._events(tools, "reply_read"):
            if event.data["role"] == CoordinationRole.PARCEL_HOLDER.value and event.data["read"].get("parcel_with_them"):
                latest = event.data["read"]["parcel_with_them"]
        return latest == "no"

    @staticmethod
    def _skip_ids(raw: str, known) -> list[str]:
        """The ids a skip names: a leading id ("N2: because ..."), or a range ("N2-N5")."""
        found = re.match(r"\s*([A-Z])(\d+)\s*[-–]\s*(?:\1)?(\d+)\b", raw)
        if found:
            letter, first, last = found.group(1), int(found.group(2)), int(found.group(3))
            return [f"{letter}{n}" for n in range(first, last + 1) if f"{letter}{n}" in known]
        found = re.match(r"\s*([A-Z]\d+)\b", raw)
        return [found.group(1)] if found and found.group(1) in known else []

    def _unread_skips(self, tools, step) -> list[str]:
        known = {item["id"] for item in self._checklist(tools)}
        return [skip.item for skip in step.skip if not self._skip_ids(skip.item, known)]

    def _open_required(self, tools) -> list[dict]:
        """Required items not yet covered (owner, 2026-11-11: only a small core is held; the rest is guidance)."""
        return [item for item in self._checklist(tools) if item.get("required") and item["status"] not in COVERED]

    def _last_cause(self, tools) -> dict | None:
        steps = self._events(tools, "chain_step")
        return steps[-1].data["step"].get("cause") if steps else None

    def _messages_before_report(self, tools) -> int:
        """Questions and requests sent to the merchant or a parcel holder before the first report (no cap yet:
        owner, 2026-11-10, wants to see how many plays take)."""
        reports = [e.recorded_at for e in self._events(tools, "call") if e.data.get("name") == "write_report"]
        return sum(1 for event in self._events(tools, "asked") if not reports or event.recorded_at < reports[0])

    def _rules_broken(self, tools, step, message) -> list[str]:
        """Stage two rules (owner, 2026-11-10), checked before a question or request is written."""
        problems = []
        stopped = step.cause.state != "open" and not self._manager_task(tools) and (
            step.outing == "ruled_out" or self._parcel_not_with_holder(tools)
        )
        handover_asked = any(point.get("purpose") == "handover" for point in self._asked(tools))
        if stopped and all(point.purpose == "handover" for point in message.points) and not handover_asked:
            return []  # one message for what the manager needs, then the report
        if any(point.purpose == "handover" for point in message.points) and step.cause.state == "open":
            return ["A handover point waits until the cause is stated."]
        if stopped:
            return [("The cause is stated and nothing can be fixed within this outing, so nothing more you could ask "
                     "would change what happens next. Report now; put what is still unknown in open_questions.")]
        asked = self._asked(tools)
        by_id = {point["id"]: point for point in asked}
        contact = tools._contact(message.role, message.holder_step)
        thread = tools.store.find_thread(contact) if contact else None
        thread_id = str(thread.thread_id) if thread else None
        known_items = {item["id"] for item in self._checklist(tools)}
        open_items = self._open_required(tools)
        parcel_gone = self._parcel_not_with_holder(tools)
        for point in message.points:
            if len(point.text) > POINT_LIMIT or " and " in f" {point.text.lower()} " or point.text.count(",") >= 2:
                problems.append(f"'{point.text}' holds several things. Each point asks one thing, in a few words: "
                                "split it, and ask at most two points in one message.")
            if point.purpose == "way_forward" and parcel_gone:
                problems.append("The parcel holder says the parcel is not with them, so nothing can be delivered on "
                                "this outing; getting it delivered later is the Branch Manager's. Report.")
            if point.item is not None and point.item not in known_items:
                problems.append(f"item {point.item} is not in your checklist.")
            if point.purpose == "way_forward":
                if open_items:
                    problems.append(
                        f"'{point.text}' is about a way forward. First cover the checklist's required items: "
                        + ", ".join(f"{item['id']} ({item['fact']})" for item in open_items)
                        + ". Ask them, check them with the tool, or mark them in skip with why they are not needed.")
                elif step.cause.state == "open":
                    problems.append(
                        f"'{point.text}' is about a way forward. State the cause first (cause.state found), or that "
                        "nobody you can reach could explain it (cannot_be_found). Until then ask only about the cause.")
                elif point.step == "condition" and not any(
                    p.get("purpose") == "way_forward" and p.get("step") == "ability" and p["state"] == "answered"
                    for p in asked
                ):
                    problems.append(
                        f"'{point.text}' asks for something a way forward needs. First ask whoever would have to act "
                        "whether they can (step ability), and have their answer.")
            if point.repeats is None:
                continue
            earlier = by_id.get(point.repeats)
            if earlier is None:
                problems.append(f"repeats names {point.repeats}, which is not in asked.")
                continue
            if earlier["thread_id"] != thread_id:
                continue  # the same point may go to someone else
            lineage = self._lineage(asked, earlier["id"], thread_id)
            if any(p["state"] == "answered" for p in lineage):
                problems.append(f"They already answered '{earlier['point']}' ({earlier['id']}). Do not ask them "
                                "again: ask someone else who could know, or report.")
            elif len(lineage) >= 2:
                problems.append(f"'{earlier['point']}' was already asked of them twice. Ask someone else, or report.")
        if self._acts_for_way_forward(message):
            requests = [p for p in asked if p.get("request_number")]
            first = {p["id"] for p in requests if p.get("request_number") == 1}
            follow_up = all(point.repeats in first for point in message.points)
            if requests and (not follow_up or len({p.get("request_number") for p in requests}) >= 2):
                problems.append("Only one request to do something now per case, with one follow-up on it. Report "
                                "with what is known, the result left open.")
        return problems

    @staticmethod
    def _acts_for_way_forward(message) -> bool:
        """A request to do something now that counts toward the one-request limit: one about a way forward. A request
        made to find the cause falls under the re-ask rule instead (owner, 2026-11-10)."""
        return message.kind == "request" and any(point.purpose == "way_forward" for point in message.points)

    def _lineage(self, asked, point_id, thread_id) -> list[dict]:
        """Every point to this person that asks the same thing as point_id, through `repeats` links either way."""
        links = {p["id"]: p.get("repeats") for p in asked}

        def root(pid):
            seen = set()
            while links.get(pid) and pid not in seen:
                seen.add(pid)
                pid = links[pid]
            return pid

        top = root(point_id)
        return [p for p in asked if root(p["id"]) == top and p["thread_id"] == thread_id]

    def _last_thinking(self, tools) -> str | None:
        steps = self._events(tools, "chain_step")
        return steps[-1].data["step"].get("thinking") if steps else None

    # What code keeps: what each reply said, and every point asked

    def _thread_steps(self, tools) -> dict:
        """Thread id to holder step, for telling several holders apart; empty with one holder."""
        steps = self._holder_steps(tools)
        if len(steps) < 2:
            return {}
        found = {}
        for step in steps:
            contact = tools._contact(CoordinationRole.PARCEL_HOLDER, step)
            thread = tools.store.find_thread(contact) if contact else None
            if thread is not None:
                found[str(thread.thread_id)] = step
        return found

    def _facts(self, tools) -> list[dict]:
        """Every entry the read call recorded, numbered in order; a replaced entry names what replaced it."""
        facts: list[dict] = []
        for event in self._events(tools, "reply_read"):
            data = event.data
            new = [
                {"id": f"F{len(facts) + offset}", "thread_id": data["thread_id"], "role": data["role"],
                 "holder_step": data.get("holder_step"), "of": said["of"], "text": said["text"],
                 "replaced_by": None}
                for offset, said in enumerate(data["read"]["said"], start=1)
            ]
            if new:
                for fact in facts:
                    # Only the same person's own earlier entries can be replaced.
                    if fact["id"] in data["read"]["replaces"] and fact["thread_id"] == data["thread_id"]:
                        fact["replaced_by"] = new[0]["id"]
            facts += new
        return facts

    def _facts_view(self, tools) -> list[dict]:
        view = []
        for fact in self._facts(tools):
            if fact["replaced_by"]:
                continue
            entry = {"id": fact["id"], "from": fact["role"]}
            if fact["holder_step"] is not None:
                entry["holder_step"] = fact["holder_step"]
            if fact["of"] == "customer":
                entry["about"] = "what the customer said or did, as this person passed it on"
            entry["said"] = fact["text"]
            view.append(entry)
        return view

    def _said_lines(self, tools) -> tuple:
        """One line per person for the report, from the kept entries."""
        people: dict = {}
        for fact in self._facts(tools):
            if fact["replaced_by"]:
                continue
            label = ROLE_LABEL[fact["role"]]
            if fact["holder_step"] is not None:
                label += f" (step {fact['holder_step']})"
            own, passed = people.setdefault(label, ([], []))
            (passed if fact["of"] == "customer" else own).append(_sentence(fact["text"]))
        lines = []
        for label, (own, passed) in people.items():
            parts = own + (["From the customer: " + " ".join(passed)] if passed else [])
            lines.append(f"{label}: " + " ".join(parts))
        return tuple(lines)

    def _note_asked(self, tools, message) -> None:
        contact = tools._contact(message.role, message.holder_step)
        thread = tools.store.find_thread(contact) if contact else None
        if thread is None:
            return
        events = self._events(tools, "asked")
        count = sum(len(event.data["points"]) for event in events)
        requests = len({e.data.get("request_number") for e in events if e.data.get("request_number")})
        self._trace(tools.case, "asked", thread_id=str(thread.thread_id), role=message.role.value,
                    holder_step=self._thread_steps(tools).get(str(thread.thread_id)), message_kind=message.kind,
                    request_number=requests + 1 if self._acts_for_way_forward(message) else None,
                    points=[{"id": f"Q{count + n}", "point": point.text, "purpose": point.purpose,
                             "step": point.step, "repeats": point.repeats, "item": point.item}
                            for n, point in enumerate(message.points, start=1)])

    def _asked(self, tools) -> list[dict]:
        """Every point asked, with where it stands: waiting, answered, not answered in their reply, or no reply."""
        read: dict = {}
        replied_after: dict = {}
        reads = self._events(tools, "reply_read")
        for event in reads:
            for point in event.data["read"]["points"]:
                read[point["id"]] = read.get(point["id"]) or point["answered"]
        asked = []
        for event in self._events(tools, "asked"):
            thread = event.data["thread_id"]
            replied_after[thread] = any(
                r.data["thread_id"] == thread and r.recorded_at >= event.recorded_at for r in reads
            )
            for point in event.data["points"]:
                if read.get(point["id"]):
                    state = "answered"
                elif point["id"] in read or replied_after[thread]:
                    state = "not answered in their reply"
                elif any(str(thread_id) == thread and tools._awaiting_reply(thread_id)
                         for thread_id in tools._participants()):
                    state = "waiting"
                else:
                    state = "no reply"
                asked.append({"id": point["id"], "to": event.data["role"], "holder_step": event.data.get("holder_step"),
                              "point": point["point"], "purpose": point.get("purpose"), "step": point.get("step"),
                              "repeats": point.get("repeats"), "item": point.get("item"),
                              "kind": event.data.get("message_kind"),
                              "request_number": event.data.get("request_number"), "state": state, "thread_id": thread})
        return asked

    def _questions_to_us(self, tools) -> list[dict]:
        """A question someone asked WASEL in their latest reply, until a message has gone to them since."""
        asking = []
        latest = {}
        for event in self._events(tools, "reply_read"):
            latest[event.data["thread_id"]] = event.data
        for thread_id in tools._participants():
            data = latest.get(str(thread_id))
            if not data or not data["read"].get("asks_us"):
                continue
            messages = tools.store.thread_messages(thread_id)
            if messages and isinstance(messages[-1], InboundMessage):
                asking.append({"from": data["role"], "question": data["read"]["asks_us"]})
        return asking

    async def _read_replies(self, tools) -> None:
        """Each reply from the merchant or a parcel holder is read once: what it says, and which asked points it answers."""
        participants = tools._participants()
        done = {e.data["message_id"] for e in self._events(tools, "reply_read")}
        steps = None
        for message in tools._messages():
            if not isinstance(message, InboundMessage) or str(message.message_id) in done:
                continue
            role = participants[message.thread_id].role
            if role not in PEOPLE_ROLES or not message.text.strip():
                continue
            steps = self._thread_steps(tools) if steps is None else steps
            thread = str(message.thread_id)
            before = [m for m in tools.store.thread_messages(message.thread_id)
                      if isinstance(m, OutboundMessage) and m.claimed_at <= message.received_at]
            content = {
                "from": role.value,
                "reply": message.text,
                "our_last_message_to_them": before[-1].request.text if before else None,
                "asked_points": [{"id": p["id"], "point": p["point"]} for p in self._asked(tools)
                                 if p["thread_id"] == thread and p["state"] != "answered"],
                "their_earlier_entries": [{"id": f["id"], "said": f["text"]} for f in self._facts(tools)
                                          if f["thread_id"] == thread and not f["replaced_by"]],
            }
            result = await self._call(tools, "read_reply", content)
            known = {p["id"] for p in content["asked_points"]}
            read = result.model_dump(mode="json")
            read["points"] = [p for p in read["points"] if p["id"] in known]
            self._trace(tools.case, "reply_read", message_id=str(message.message_id), thread_id=thread,
                        role=role.value, holder_step=steps.get(thread), read=read)

    def _scenarios(self, tools) -> dict:
        """The scenarios and choice from the latest step that weighed them, to revise rather than restart."""
        for event in reversed(self._events(tools, "chain_step")):
            step = event.data["step"]
            if step.get("scenarios"):
                return {"scenarios": step["scenarios"], "most_plausible": step.get("most_plausible")}
        return {}

    def _report_case(self, tools) -> dict:
        """The full case file for the report writer, opening messages included."""
        view = self._case_file(tools, "investigating", [])
        for key in ("not_done", "held_for_you", "stage"):
            view.pop(key, None)
        view["everything_said"] = [
            {"role": claim.role.value, "words": claim.statement.text} for claim in tools._claims()
        ]
        return view

    def _chain_view(self, tools) -> list[dict]:
        chain = []
        for event in tools.store.case_trace(tools.merchant_id, tools.case.case_id):
            if event.kind == "chain_step":
                step = event.data["step"]
                chain.append({key: step.get(key) for key in ("next", "why")})
                if step["message"]:
                    chain[-1]["message"] = {k: step["message"][k] for k in ("role", "kind", "need")}
            elif event.kind == "chain_result" and chain:
                chain[-1]["result"] = event.data["result"]
                chain[-1]["refused"] = event.data["refused"]
        return chain

    # Writing and sending a message

    def _thread_view(self, tools, role, holder_step=None) -> tuple:
        contact = tools._contact(role, holder_step)
        thread = tools.store.find_thread(contact) if contact else None
        conversation = []
        if thread is not None:
            for message in tools.store.thread_messages(thread.thread_id):
                if isinstance(message, InboundMessage):
                    conversation.append({"they_said": message.text})
                else:
                    conversation.append({"we_said": message.request.text})
        known = role == CoordinationRole.MERCHANT or (
            thread is not None and tools._language_known(thread.thread_id)
        )
        return contact, thread, conversation, known

    async def _deliver(self, case, tools, message, why, *, kind=None, asks_to_act=None) -> list[str]:
        """Write and send one message. Returns problems for the deciding step."""
        kind = kind or message.kind
        contact, thread, conversation, known = self._thread_view(tools, message.role, message.holder_step)
        if contact is None:
            return [f"No contact for {message.role.value}. Choose another person or report."]
        if kind in ("question", "request") and thread is not None and tools._awaiting_reply(thread.thread_id):
            self._trace(case, "held", role=message.role, holder_step=message.holder_step,
                        message=message.model_dump(mode="json"), why=why)
            return [f"Held: {message.role.value} has not answered yet. Wait for their reply."]
        brief = {
            "kind": kind,
            "to": message.role.value,
            "order_number": case.company_order_number,
            "need": message.need,
            # The writer asks exactly these (owner, 2026-11-10), so code's rules cover everything sent.
            "points": [point.text for point in message.points] if kind in ("question", "request") else [],
            "why": why,
            "share": message.share,
            "must_act_on_decision": asks_to_act,
            "role_limits": ROLES,
            "also_ask_to_confirm": self._unconfirmed(tools, thread),
            "language_known": known,
            "conversation_with_them": conversation,
        }
        written = await self._call(tools, "write_message", brief)
        return await self._send(case, tools, message.role, message.holder_step, written, kind, asks_to_act)

    async def _send(self, case, tools, role, holder_step, written, kind, asks_to_act=None) -> list[str]:
        number = case.company_order_number
        if kind == "closing" and asks_to_act:
            # Someone still asked to act is not told the case is closed (owner, R074).
            written = Written(
                text=_without_closed(written.text),
                arabic_text=written.arabic_text and _without_closed(written.arabic_text),
            )
        text = written.text if number in written.text else f"Order {number}: {written.text}"
        if kind == "closing" and tools._proposal() and tools._proposal().state in (
            ProposalState.APPROVED,
            ProposalState.CHANGED,
        ):
            _, refused = await self._run(
                tools,
                AgentAction(
                    thought="split",
                    tool="tell_decision",
                    role=role,
                    holder_step=holder_step,
                    text=text,
                    arabic_text=written.arabic_text,
                    asks_to_act=bool(asks_to_act),
                ),
            )
            return refused
        try:
            tools._require_clear_holder(role, holder_step)
            contact = tools._contact(role, holder_step)
            thread = tools.store.thread_for(contact, at=tools.clock())
            if thread.thread_id in tools.messaged:
                return ["One message per person per wake."]
            await tools._require_unchanged()
            composed = tools._compose(
                role, thread, AgentAction(thought="split", tool="message_person", text=text,
                                          arabic_text=written.arabic_text)
            )
            tools._check_outgoing(role, composed)
            # Owner, 2026-11-07: no check that hides the company's phone to keep answers independent.
            if any(isinstance(m, OutboundMessage) and m.request.text == composed
                   for m in tools.store.thread_messages(thread.thread_id)):
                return ["These exact words were already sent to this person."]
            prefix = "wake" if kind in EXPECTS_REPLY else kind
            confirmation = self._pending_confirmation(tools, thread) if kind in EXPECTS_REPLY else None
            if confirmation:
                label = "SIMULATED - no real delivery\n"
                rest = composed.removeprefix(label)
                composed = f"{label if rest != composed else ''}{confirmation}\n\n{rest}"
            await self._send_text(tools, role, thread, composed,
                                  f"{prefix}:{tools.wake.reference}:{thread.thread_id}", kind,
                                  confirmation=bool(confirmation))
        except (ToolRefused, MemoryConflict) as refusal:
            return [str(refusal)]
        return []

    async def _send_text(self, tools, role, thread, text, key, kind, *, confirmation=False):
        tools.telling = kind not in EXPECTS_REPLY
        try:
            sent = await tools._send(role, thread, text, key)
            tools.messaged.add(thread.thread_id)
            if kind in EXPECTS_REPLY and sent.state == OutboundState.SENT:
                tools._schedule_silence(role, thread)
            if confirmation and sent.state == OutboundState.SENT:
                self._trace(tools.case, "confirmation_sent", role=role, thread_id=str(thread.thread_id))
            return sent
        finally:
            tools.telling = False

    # The confirmation

    async def _load_confirm_values(self, tools) -> None:
        details = await tools._details()
        if details is None:
            return
        current = details.current
        tools.confirm_values = {
            "customer_name": current.customer_name or "-",
            "customer_phone": current.customer_phone or "-",
            "address": current.address or "-",
            "order_price": current.order_price or "-",
        }

    def _confirmation_text(self, tools) -> str:
        return CONFIRMATION.format(number=tools.case.company_order_number, **tools.confirm_values)

    def _pending_confirmation(self, tools, thread) -> str | None:
        sent = {e.data["thread_id"] for e in self._events(tools, "confirmation_sent")}
        if str(thread.thread_id) in sent or not getattr(tools, "confirm_values", None):
            return None
        return self._confirmation_text(tools)

    async def _send_confirmations(self, case, tools) -> None:
        """At the start, everyone not yet sent one gets the confirmation on its own."""
        if not tools.confirm_values:
            return
        people = [(CoordinationRole.MERCHANT, None)]
        people += [(CoordinationRole.PARCEL_HOLDER, step) for step in self._holder_steps(tools)]
        for role, step in people:
            contact = tools._contact(role, step)
            if contact is None:
                continue
            thread = tools.store.thread_for(contact, at=tools.clock())
            if self._pending_confirmation(tools, thread) is None:
                continue
            tools.store.add_participant(case.merchant_id, case.case_id, thread.thread_id, role, at=tools.clock())
            label = "SIMULATED - no real delivery\n" if tools.policy.simulated else ""
            await self._send_text(tools, role, thread, label + self._confirmation_text(tools),
                                  f"wake:confirm:{case.case_id}:{thread.thread_id}", "confirmation",
                                  confirmation=True)

    def _holder_steps(self, tools) -> list[int]:
        steps = {}
        for step in tools.history.steps:
            if step.holder.kind == "person":
                steps[step.holder.reference] = step.sequence
        return list(steps.values())

    async def _read_confirmations(self, tools) -> None:
        """Each reply from someone whose confirmation is still open is read once."""
        sent = {e.data["thread_id"]: e.data["role"] for e in self._events(tools, "confirmation_sent")}
        read = {e.data["message_id"] for e in self._events(tools, "confirmation_read")}
        settled = {e.data["thread_id"] for e in self._events(tools, "confirmation_read")
                   if e.data["read"]["status"] != "not_addressed"}
        if not sent:
            return
        details = await tools._details()
        for message in tools._messages():
            if not isinstance(message, InboundMessage):
                continue
            thread = str(message.thread_id)
            if thread not in sent or thread in settled or str(message.message_id) in read:
                continue
            current = details.current.model_dump(exclude_none=True) if details else {}
            result = await self._call(tools, "read_confirmation",
                                      {"details_sent": current, "reply": message.text})
            phones = [
                {"said": number, "record": tools._record_phones(details)}
                for number in phones_in(message.text)
            ] if details else []
            matches = [p["said"] in p["record"] for p in phones]
            self._trace(tools.case, "confirmation_read", thread_id=thread, role=sent[thread],
                        message_id=str(message.message_id), read=result.model_dump(mode="json"),
                        phones_match_record=matches)
            if result.status != "not_addressed":
                settled.add(thread)

    def _confirmations_view(self, tools) -> list[dict]:
        sent = {e.data["thread_id"]: e.data["role"] for e in self._events(tools, "confirmation_sent")}
        latest = {}
        for event in self._events(tools, "confirmation_read"):
            latest[event.data["thread_id"]] = event.data
        return [
            {
                "role": role,
                "status": latest[thread]["read"]["status"] if thread in latest else "no reply yet",
                "corrections": latest[thread]["read"]["corrections"] if thread in latest else [],
                "phones_they_wrote_match_record": latest[thread]["phones_match_record"] if thread in latest else [],
            }
            for thread, role in sent.items()
        ]

    def _waiting_view(self, tools) -> list[dict]:
        """Who still owes a reply, and whether to the confirmation only or to the agent's own question."""
        waiting = []
        for thread_id, participant in tools._participants().items():
            if not tools._awaiting_reply(thread_id):
                continue
            sent = [m for m in tools.store.thread_messages(thread_id) if isinstance(m, OutboundMessage)]
            only_confirmation = bool(sent) and sent[-1].dedupe_key.startswith("wake:confirm:")
            waiting.append({
                "role": participant.role.value,
                "owes": "only the order-details confirmation; you have not asked them anything yet"
                if only_confirmation else "an answer to your question",
            })
        return waiting

    def _held_view(self, tools) -> list[dict]:
        """Held messages whose person has since replied."""
        held = []
        for event in self._events(tools, "held"):
            role = CoordinationRole(event.data["role"])
            contact = tools._contact(role, event.data.get("holder_step"))
            thread = tools.store.find_thread(contact) if contact else None
            if thread is None or tools._awaiting_reply(thread.thread_id):
                continue
            later = [m for m in tools.store.thread_messages(thread.thread_id)
                     if isinstance(m, OutboundMessage) and m.claimed_at > event.recorded_at]
            if not later:
                held.append({"to": role.value, "message": event.data["message"], "why": event.data["why"]})
        return held

    # The report

    async def _report(self, case, tools):
        try:
            # Checked first, so no report is written while a reply is still owed.
            tools._require_replies_in()
        except ToolRefused as refusal:
            return None, [str(refusal)]
        open_items = self._open_required(tools)
        if open_items:
            return None, ["Before the report, cover the checklist's required items: "
                          + ", ".join(f"{item['id']} ({item['fact']}, {item['status']})" for item in open_items)
                          + ". Ask them, check them with the tool, or mark them in skip with why they are not needed."]
        content = self._report_case(tools)
        report = await self._call(tools, "write_report", content)
        tools.report = report
        tools.state_bundle = self._bundle(tools)
        tools.said_lines = self._said_lines(tools)
        tools.not_asked = tuple(f"{item['fact']}: {item['because']}" for item in self._checklist(tools)
                                if item["status"] == "not needed" and item["stage"] == "cause")
        causes = tools._causes()
        _, refused = await self._run(
            tools,
            AgentAction(
                thought="split",
                tool="update_theory",
                cause_number=causes[0].number if causes else None,
                cause_description=report.where_it_stands[:400],
                cause_state=CauseState.OPEN,
                evidence_refs=(),
            ),
        )
        if refused:
            return None, refused
        return await self._run(
            tools,
            AgentAction(
                thought="split",
                tool="propose_to_manager",
                what_happened=report.where_it_stands,
                proposed_solution=report.suggestion,
                claim_numbers=tuple(range(1, len(tools._claims()) + 1)),
                unknowns=tuple(item["question"] for item in (tools.state_bundle or {}).get("open_questions") or ()),
                established=(),
                cause_tests=(),
                does_not_fit=(),
            ),
        )

    # After the report

    def _latest_from(self, tools, role):
        participants = tools._participants()
        for number in range(len(tools._messages()), 0, -1):
            message = tools._messages()[number - 1]
            if isinstance(message, InboundMessage) and participants[message.thread_id].role == role:
                return number, message
        return None, None

    async def _after_report(self, case, tools) -> WakeOutcome:
        number, message = self._latest_from(tools, CoordinationRole.BRANCH_MANAGER)
        proposal = tools._proposal()
        read = await self._call(tools, "read_decision", {"report": proposal.text, "manager_reply": message.text, "role_limits": ROLES})
        if read.kind == "unclear":
            ask = Message(role=CoordinationRole.BRANCH_MANAGER, kind="question",
                          need=read.question_to_manager or "Ask what should happen.")
            problems = await self._deliver(case, tools, ask, "The manager's reply did not settle what should happen.")
            if problems:
                self._trace(case, "chain_result", result=None, refused=problems)
            return WakeOutcome("waiting")
        quote = read.quote if read.quote and read.quote in message.text else message.text
        # A task is not a decision on the order: the report is set aside, so a new one can follow,
        # and nobody is told a decision. The manager_task event says why.
        decision = {"approve": "approve", "change": "change", "task": "decline", "decline": "decline"}[read.kind]
        _, refused = await self._run(
            tools,
            AgentAction(thought="split", tool="record_decision", decision=decision,
                        message_number=number, quote=quote),
        )
        if refused:
            self._trace(case, "chain_result", result=None, refused=refused)
            return WakeOutcome("failed", "decision_not_recorded")
        if read.kind == "task":
            self._trace(case, "manager_task", proposal_id=str(proposal.proposal_id), task=read.task or quote)
            return await self._steps(case, tools, "investigating")
        people = [(CoordinationRole.MERCHANT, None)]
        people += [(CoordinationRole.PARCEL_HOLDER, step) for step in self._holder_steps(tools)]
        acting = False
        for role, step in people:
            if tools._contact(role, step) is None:
                continue
            asks = role.value in read.who_must_act
            acting = acting or asks
            closing = Message(role=role, holder_step=step, kind="result",
                              need=read.what_happens or "The manager has decided.")
            problems = await self._deliver(case, tools, closing, "The manager decided.",
                                           kind="closing", asks_to_act=asks)
            if problems:
                self._trace(case, "chain_result", result=None, refused=problems)
        if not acting:
            await self._run(
                tools,
                AgentAction(thought="split", tool="close_case", basis="manager",
                            reason="The manager decided and everyone was told.",
                            message_number=number, quote=quote),
            )
        return WakeOutcome(tools.finished or "waiting")

    async def _follow_through(self, case, tools) -> bool:
        """An answer to "will you do it". Returns whether one was handled."""
        awaiting = [r for r in tools.store.case_commitments(case.merchant_id, case.case_id)
                    if r.state in (CommitmentState.AWAITING, CommitmentState.NO_ANSWER)]
        handled = False
        for record in awaiting:
            replies = [m for m in tools.store.thread_messages(record.thread_id)
                       if isinstance(m, InboundMessage) and m.received_at >= record.asked_at]
            if not replies:
                continue
            reply = replies[-1]
            proposal = tools._proposal()
            read = await self._call(tools, "read_follow_through",
                                    {"decision": proposal.decision_words, "reply": reply.text})
            handled = True
            if read.answer == "unclear":
                continue
            quote = read.quote if read.quote and read.quote in reply.text else reply.text
            number = next(n for n, m in enumerate(tools._messages(), start=1)
                          if getattr(m, "message_id", None) == reply.message_id)
            await self._run(tools, AgentAction(thought="split", tool="record_follow_through",
                                               answer=read.answer, message_number=number, quote=quote))
        still = [r for r in tools.store.case_commitments(case.merchant_id, case.case_id)
                 if r.state == CommitmentState.AWAITING]
        if handled and not still:
            number, message = self._latest_from(tools, CoordinationRole.BRANCH_MANAGER)
            if message is not None:
                await self._run(
                    tools,
                    AgentAction(thought="split", tool="close_case", basis="manager",
                                reason="Everyone who had to act answered.",
                                message_number=number, quote=message.text),
                )
        return handled


def _without_closed(text: str) -> str:
    """Drop any sentence saying the case is closed."""
    sentences = re.split(r"(?<=[.!?؟])\s+", text)
    kept = [s for s in sentences if not re.search(r"\bclosed\b|مغلق|أُغلق|أغلق", s, re.IGNORECASE)]
    return " ".join(kept) or text


class SplitCoordinator(CaseCoordinator):
    """Reminders are written by a model (owner), falling back to the fixed text if that fails."""

    def __init__(self, *args, calls: Calls, limits, allowance, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.calls, self.limits, self.allowance = calls, limits, allowance

    async def _remind(self, case, deadline) -> None:
        thread = self.store.load_thread(deadline.thread_id)
        participants = {p.thread_id: p.role for p in self.store.participants(case.merchant_id, case.case_id)}
        role = participants.get(deadline.thread_id)
        conversation = [
            {"they_said": m.text} if isinstance(m, InboundMessage) else {"we_said": m.request.text}
            for m in self.store.thread_messages(thread.thread_id)
        ]
        context = EvaluationContext(self.limits, self.allowance)

        def trace(kind, **data):
            self.store.add_trace(case.merchant_id, CaseTraceEvent(
                case_id=case.case_id, kind=kind,
                data=json.loads(json.dumps(data, default=str, ensure_ascii=False)), recorded_at=self.clock()))

        brief = {"kind": "reminder", "to": role.value if role else "person",
                 "order_number": case.company_order_number,
                 "language_known": any(isinstance(m, InboundMessage) for m in self.store.thread_messages(thread.thread_id)) or role == CoordinationRole.MERCHANT,
                 "conversation_with_them": conversation, "role_limits": ROLES}
        try:
            written = await self.calls.ask("write_message", brief, context, trace)
        except DependencyFailure:
            return await super()._remind(case, deadline)
        number = case.company_order_number
        text = written.text if number in written.text else f"Order {number}: {written.text}"
        if written.arabic_text and not brief["language_known"]:
            text = f"{text}\n\n{written.arabic_text}"
        if self.policy.simulated:
            text = f"SIMULATED - no real delivery\n{text}"
        await self.messenger.send(deadline.thread_id, ((case.merchant_id, case.case_id),), text,
                                  dedupe_key=f"reminder:{deadline.deadline_id}")


def split_coordinator(store, messaging, company, policy, clock, *, actor_reference, calls,
                      limits, allowance, router=None):
    return SplitCoordinator(
        store,
        messaging,
        company,
        policy,
        lambda messenger: SplitAgent(store, messenger, company, policy, None, limits=limits,
                                     allowance=allowance, clock=clock, calls=calls),
        actor_reference=actor_reference,
        router=router,
        clock=clock,
        calls=calls,
        limits=limits,
        allowance=allowance,
    )


def live_split_coordinator(agent_settings, store, messaging, company, policy, clock, actor_reference):
    """Luna for deciding, writing and reading (M65); no reviewers (owner, 2026-11-06)."""
    from wasel_runtime.coordination_agent import LiveCoordinationModel
    from wasel_runtime.geography.settings import load_geo_settings
    from wasel_runtime.geography.usage import UsageLedger

    luna = load_geo_settings(agent_settings)
    ledger = UsageLedger(luna.usage_ledger, luna.total_usage_usd)
    calls = Calls({
        name: LiveCoordinationModel(luna,
                                    schema=schema.model_json_schema(), schema_name=f"split_{name}")
        for name, schema in SCHEMAS.items()
    })
    router = ReplyRouter(
        LiveCoordinationModel(luna, schema=RoutingDecision.model_json_schema(),
                              schema_name="coordination_reply_route"),
        limits=luna.limits, allowance=ledger,
    )
    return split_coordinator(store, messaging, company, policy, clock, actor_reference=actor_reference,
                             calls=calls, limits=luna.limits, allowance=ledger, router=router)

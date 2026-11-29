"""One smoke play of the reworked case agent on a real model (loop rework step 5, 2026-11-29).

PAID: the case agent (examples/coordination-decision.toml, high effort) and the model-played
people (examples/scorecard-people.toml, low effort) both call OpenRouter; both ledgers record
every call. Synthetic practice story from tests/fixtures/coordination_scenarios.json; nobody
plays the Branch Manager, so the play stops when only the manager is owed a reply.

    cd WASEL && uv run python ../experiments/case-agent-smoke/play.py [story-id] > out.json
"""

import asyncio
import json
import sys
from datetime import timedelta
from decimal import Decimal
from pathlib import Path
from tempfile import mkdtemp

APP = Path(__file__).resolve().parents[2] / "WASEL"
sys.path.insert(0, str(APP / "tests/integration"))

import investigation_support as tool  # noqa: E402

from wasel_core.adapters.recording_messaging import RecordingMessagingAdapter  # noqa: E402
from wasel_core.coordination.case_agent.people import reachable  # noqa: E402
from wasel_core.coordination.case_agent.wake import CaseWake  # noqa: E402
from wasel_core.coordination.case_file import build_case_file  # noqa: E402
from wasel_core.coordination.messages import CaseMessenger  # noqa: E402
from wasel_core.coordination.timing import local_now  # noqa: E402
from wasel_core.domain.accounts import AccountContextRequest  # noqa: E402
from wasel_core.domain.coordination import (  # noqa: E402
    CancellationRejectionsRequest,
    CaseTrigger,
    CoordinationTrigger,
    InboundMessage,
)
from wasel_core.domain.logistics import CompanyOrderReadRequest  # noqa: E402
from wasel_core.domain.messaging import MessageRecipient  # noqa: E402
from wasel_core.memory.coordination import SQLiteCoordinationStore  # noqa: E402
from wasel_core.memory.database import SQLiteDatabase  # noqa: E402
from wasel_runtime.case_agent_model import LiveCaseModel  # noqa: E402
from wasel_runtime.evaluation.people import ModelPeople  # noqa: E402
from wasel_runtime.geography.settings import load_geo_settings  # noqa: E402
from wasel_runtime.geography.usage import UsageLedger  # noqa: E402
from wasel_runtime.settings import FilePolicy  # noqa: E402
from wasel_runtime.simulator.company import SimulatedCompany  # noqa: E402
from wasel_runtime.simulator.state import SimulatorState  # noqa: E402

MAX_WAKES = 6


class CostedModel(LiveCaseModel):
    """Adds each call's reported cost and keeps the model's text, for the play's record."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.cost, self.calls, self.texts = Decimal(0), 0, []

    async def step(self, messages, tools):
        try:
            turn = await super().step(messages, tools)
        finally:
            for event in self.last_context.events if self.last_context else ():
                if event.get("kind") == "model" and event.get("reported_cost_usd"):
                    self.cost += Decimal(event["reported_cost_usd"])
            self.calls += 1
        self.texts.append(
            {"text": turn.text, "calls": [{"tool": c.name, **c.arguments} for c in turn.calls]}
        )
        return turn


def sheet_role(role: str) -> str | None:
    """The story sheet that plays a case-file person; nobody plays the Branch Manager."""
    role = role.lower()
    if "merchant" in role:
        return "merchant"
    if "driver" in role or "holder" in role:
        return "driver"
    return None


async def owed_people(store, case, history, company, policy):
    """Each played person whose latest message in their thread is WASEL's, found by the
    contact the agent used (a merchant may have two: their own and the rejection sender)."""
    found = await history()
    file = build_case_file(
        store, case, found, company.state.now(), reachable=reachable(store, case, found, policy)
    )
    owed = []
    for person in file.people:
        role = sheet_role(person.role)
        thread = store.find_thread(
            MessageRecipient(channel="whatsapp", recipient_reference=person.id)
        )
        if role is None or thread is None:
            continue
        messages = store.thread_messages(thread.thread_id)
        if messages and not isinstance(messages[-1], InboundMessage):
            owed.append((role, thread, messages))
    return owed


async def main(story_id: str) -> dict:
    folder = Path(mkdtemp(prefix="case-smoke-"))
    settings = tool.settings_in(folder)
    SimulatorState.initialize(settings.simulator_database)
    company = SimulatedCompany(settings)
    story = tool.find_case(story_id)
    number = tool.add_order(company, story)
    started = company.state.now()
    SQLiteDatabase.initialize(settings.application_database, dataset="synthetic")
    policy = FilePolicy(settings).get_policy()
    store = SQLiteCoordinationStore(
        SQLiteDatabase(settings.application_database, dataset="synthetic")
    )
    messenger = CaseMessenger(store, RecordingMessagingAdapter(), clock=company.state.now)
    context = (
        await company.resolve_account_context(
            AccountContextRequest(
                actor_reference=tool.ACTOR, source_channel="whatsapp", merchant_id=tool.MERCHANT
            )
        )
    ).context

    async def history(case=None):
        request = CompanyOrderReadRequest(company_order_number=number, account_context=context)
        return (await company.read_order_history(request)).history

    async def details(case=None):
        request = CompanyOrderReadRequest(company_order_number=number, account_context=context)
        return (await company.read_order_details(request)).details

    event = (
        await company.list_cancellation_rejections(
            CancellationRejectionsRequest(account_context=context)
        )
    ).events[0]
    case, _, _ = store.accept_trigger(
        CoordinationTrigger(
            merchant_id=event.merchant_id,
            company_order_number=event.company_order_number,
            trigger=CaseTrigger.REJECTED_CANCELLATION,
            trigger_reference=event.event_reference,
            step_sequence=event.step_sequence,
            occurred_at=event.occurred_at,
            recorded_at=company.state.now(),
            data=event.model_dump(mode="json"),
        ),
        rejection=event,
    )
    agent_settings = load_geo_settings(APP / "examples/coordination-decision.toml")
    model = CostedModel(
        agent_settings,
        allowance=UsageLedger(agent_settings.usage_ledger, agent_settings.total_usage_usd),
    )
    people = ModelPeople(APP / "examples/scorecard-people.toml")
    wake = CaseWake(
        store=store,
        messenger=messenger,
        model=model,
        policy=policy,
        read_history=history,
        clock=company.state.now,
        read_details=details,
    )
    record = {"story": story_id, "wakes": [], "stopped": None}
    reason = "case_opened"
    for _ in range(MAX_WAKES):
        loaded = store.load_case(tool.MERCHANT, case.case_id)
        before = len(model.texts)
        result = await wake.run(loaded, reason)
        record["wakes"].append(
            {"reason": reason, "result": result.model_dump(), "model": model.texts[before:]}
        )
        if result.outcome != "waiting":
            record["stopped"] = result.outcome
            break
        owed = await owed_people(store, loaded, history, company, policy)
        if not owed:
            record["stopped"] = "no played person is owed a reply"
            break
        tool._move_to(company, company.state.now() + timedelta(minutes=7))
        answered = []
        for role, thread, messages in owed:
            conversation = [
                {"you_said": m.text}
                if isinstance(m, InboundMessage)
                else {"wasel_said": m.request.text}
                for m in messages
            ]
            text = await people.answer(
                tool.LABELS[role],
                story["people"][role],
                conversation,
                local_now(company.state.now()),
                known_on=local_now(started),
            )
            if text is None:
                continue
            message, _ = store.record_inbound(
                thread.thread_id,
                text,
                dedupe_key=f"smoke-{len(record['wakes'])}-{role}",
                at=company.state.now(),
            )
            store.attach_inbound(tool.MERCHANT, case.case_id, message.message_id)
            answered.append(role)
        if not answered:
            record["stopped"] = "the played people had nothing to answer"
            break
        reason = "reply_from_" + "_and_".join(answered)
    loaded = store.load_case(tool.MERCHANT, case.case_id)
    file = build_case_file(
        store,
        loaded,
        await history(),
        company.state.now(),
        reachable=reachable(store, loaded, await history(), policy),
    )
    record["conversations"] = {p.who: p.conversation for p in file.people if p.conversation}
    record["facts"] = [f.model_dump() for f in file.facts]
    record["plans"] = [p.model_dump() for p in file.plans]
    record["note"] = file.note
    record["trace"] = [
        {"kind": e.kind, **e.data}
        for e in store.case_trace(tool.MERCHANT, case.case_id)
        if e.kind.startswith("case_") or e.kind in ("fact_recorded", "message_purpose")
    ]
    record["cost_usd"] = {
        "agent": str(model.cost),
        "agent_calls": model.calls,
        "people": str(people.cost),
        "people_replies": people.replies,
    }
    return record


if __name__ == "__main__":
    story = sys.argv[1] if len(sys.argv) > 1 else "no-answer-bad-hour"
    print(json.dumps(asyncio.run(main(story)), ensure_ascii=False, indent=1, default=str))

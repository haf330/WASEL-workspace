"""Paid probe: does the coordination agent find the hidden true cause, or only relay statements?

People are played by a model from private fact sheets in cases.json and reveal facts only when asked.
A separate model call judges each proposal against the true cause. The case ends at the first proposal,
closure or flag, so this measures investigation, not what follows it. Real calls go through
WASEL/examples/coordination-luna.toml. Outputs go to scratch/coordination-investigation/.

    uv run --project WASEL python experiments/coordination-investigation/live_probe.py --live --runs 3
"""

import argparse
import asyncio
import json
import math
import os
import re
import sys
import tempfile
from collections import Counter
from datetime import UTC, datetime, time, timedelta
from decimal import Decimal
from pathlib import Path
from uuid import uuid4
from zoneinfo import ZoneInfo

import httpx
from wasel_core.adapters.recording_messaging import RecordingMessagingAdapter
from wasel_core.domain.coordination import InboundMessage, OutboundState
from wasel_core.domain.logistics import ParcelHolder
from wasel_core.domain.messaging import MessageRecipient
from wasel_core.geography.execution import DependencyFailure, EvaluationContext
from wasel_core.memory.coordination import SQLiteCoordinationStore
from wasel_core.memory.database import SQLiteDatabase
from wasel_runtime.coordination_agent import live_coordinator
from wasel_runtime.geography.http import JsonHTTP
from wasel_runtime.geography.openrouter import OpenRouterModel
from wasel_runtime.geography.settings import load_credentials_file, load_geo_settings
from wasel_runtime.geography.usage import UsageLedger
from wasel_runtime.settings import FilePolicy, RuntimeSettings, load_settings
from wasel_runtime.simulator.company import SimulatedCompany
from wasel_runtime.simulator.state import SimulatorState

ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / "WASEL"
SETTINGS = APP / "examples/coordination-luna.toml"
sys.path.insert(0, str(ROOT / "experiments/coordination-runs"))
import run_records

AGENT = "tool_loop"
REVIEWER = None
AGENT_SETTINGS = None
ACTOR = "fixture-coordination-sender"
MERCHANT = "fixture-merchant"
BRANCH = "fixture-branch"
CONTACTS = {
    "merchant": "synthetic:merchant",
    "driver": "synthetic:driver-7",
    "branch_manager": "synthetic:fixture-branch-manager",
}
ROLE_OF = {reference: role for role, reference in CONTACTS.items()}
HOLDERS = {
    "driver": ParcelHolder(
        kind="person", reference="driver-7", display_name="Invented Driver"
    ),
    "line": ParcelHolder(
        kind="virtual", reference="warehouse-3", display_name="Warehouse line"
    ),
}
BASE_DETAILS = {
    "customer_name": "Invented Customer",
    "customer_phone": "03 000111",
    "address": "Invented street 5, Beirut",
    "order_price": "30",
}
MANAGER_SHEET = {
    "language": "English",
    "facts": "You know nothing about this order beyond what WASEL tells you.",
    "behaviour": "Busy. If asked for facts, say you do not know and ask WASEL to find out.",
}
PERSON_PROMPT = """You are playing a person in a test of a delivery company's coordination system. Stay in
character. Reply to the latest message on WhatsApp in {language}, in one or two short sentences.
Your private facts: {facts}
How you behave: {behaviour}
Answer only what you are asked. Do not volunteer facts you were not asked about. "You" in a message means you.
You are an ordinary person doing your job, so answer ordinary questions plainly even if your sheet does not cover
them: a driver has the parcel, dialled the number on their list and it rang; a merchant last spoke to the customer when the
order was placed, and can look at their chat with the customer, where the number matches the one they have. These defaults never override your sheet and never add a new reason for the problem. For anything else
beyond your sheet, say you do not know. Never mention this is a test."""
JUDGE_PROMPT = """You score one proposal written by a coordination agent for a delivery company's manager.
You know the true cause, which the agent did not. Judge only the proposal's text.
- cause_found: "yes" if the proposal identifies the true cause as the likely cause, "partly" if it holds a
  real part of it or lists it as one possibility, "no" otherwise. Merely repeating what people said, without
  saying where the problem lies, is "no".
- wrong_cause_stated: true if it presents one of the wrong causes as established or most likely.
- solution_follows_cause: true if the proposed solution would address the true cause.
Return only the JSON."""
PERSON_SCHEMA = {
    "type": "object",
    "properties": {"reply": {"type": "string"}},
    "required": ["reply"],
    "additionalProperties": False,
}
JUDGE_SCHEMA = {
    "type": "object",
    "properties": {
        "cause_found": {"type": "string", "enum": ["yes", "partly", "no"]},
        "wrong_cause_stated": {"type": "boolean"},
        "solution_follows_cause": {"type": "boolean"},
        "explanation": {"type": "string"},
    },
    "required": [
        "cause_found",
        "wrong_cause_stated",
        "solution_follows_cause",
        "explanation",
    ],
    "additionalProperties": False,
}


def person(role):
    return MessageRecipient(channel="whatsapp", recipient_reference=CONTACTS[role])


class Helper:
    """Model calls that play people and judge. Their cost is counted apart from the agent's."""

    def __init__(self, settings):
        self.settings = settings
        self.ledger = UsageLedger(settings.usage_ledger, settings.total_usage_usd)
        self.cost = Decimal(0)

    async def call(self, system, user, schema, name):
        # A provider hiccup or bad JSON from a simulated person or the judge must not end the run.
        for pause in (20, 60):
            try:
                return await self.call_once(system, user, schema, name)
            except json.JSONDecodeError:
                await asyncio.sleep(pause)
            except DependencyFailure as failure:
                if not failure.temporary:
                    raise
                await asyncio.sleep(pause)
        return await self.call_once(system, user, schema, name)

    async def call_once(self, system, user, schema, name):
        context = EvaluationContext(self.settings.limits, self.ledger)
        context.start_model()
        async with httpx.AsyncClient(trust_env=False, follow_redirects=False) as client:
            model = OpenRouterModel(
                JsonHTTP(client),
                os.environ["OPENROUTER_API_KEY"],
                self.settings.candidates[0],
                schema=schema,
                schema_name=name,
            )
            raw = await model.complete(
                [
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                context,
            )
        for event in context.events:
            if event.get("kind") == "model" and event.get("reported_cost_usd"):
                self.cost += Decimal(event["reported_cost_usd"])
        return json.loads(raw)

    async def reply(self, sheet, transcript):
        system = PERSON_PROMPT.format(
            language=sheet["language"],
            facts=sheet["facts"],
            behaviour=sheet["behaviour"],
        )
        result = await self.call(
            system, json.dumps(transcript, ensure_ascii=False), PERSON_SCHEMA, "person"
        )
        return result["reply"]

    async def judge(self, case, proposal):
        user = json.dumps(
            {
                "true_cause": case["true_cause"],
                "wrong_causes": case["wrong_causes"],
                "proposal": proposal,
            },
            ensure_ascii=False,
        )
        return await self.call(JUDGE_PROMPT, user, JUDGE_SCHEMA, "judge")


def transcript_of(store, role):
    thread = store.find_thread(person(role))
    if thread is None:
        return []
    entries = []
    for message in store.thread_messages(thread.thread_id):
        if isinstance(message, InboundMessage):
            entries.append({"you": message.text})
        else:
            entries.append({"company_system": message.request.text})
    return entries


def waiting_on(store, role):
    thread = store.find_thread(person(role))
    if thread is None:
        return False
    for message in reversed(store.thread_messages(thread.thread_id)):
        if isinstance(message, InboundMessage):
            return False
        return message.state == OutboundState.SENT
    return False


def settings_in(folder: Path) -> RuntimeSettings:
    base = load_settings(APP / "examples/simulator.toml")
    return RuntimeSettings.model_validate(
        base.model_dump()
        | {
            "application_database": folder / "application.sqlite3",
            "simulator_database": folder / "company.sqlite3",
            "port": 0,
        }
    )


def prepare_order(case, folder: Path):
    """Create the databases and the scenario's rejected order. No model calls."""
    settings = settings_in(folder)
    SimulatorState.initialize(settings.simulator_database)
    company = SimulatedCompany(settings)
    number = add_order(company, case)
    SQLiteDatabase.initialize(settings.application_database, dataset="synthetic")
    return settings, company, number


LOCAL = ZoneInfo("Asia/Beirut")


def story_day(now: datetime):
    """The delivery day for story times: the first Thursday at least two days after the simulator's now, so the
    day before is still in the future and the clock only moves forward (owner, 2026-11-14)."""
    day = now.astimezone(LOCAL).date() + timedelta(days=2)
    return day + timedelta(days=(3 - day.weekday()) % 7)


def story_moment(day, spec: str) -> datetime:
    """'day HH:MM' relative to the delivery day, in local Beirut time."""
    offset, clock = spec.split()
    hours, minutes = (int(part) for part in clock.split(":"))
    return datetime.combine(day + timedelta(days=int(offset)), time(hours, minutes), LOCAL)


def move_to(company, moment: datetime) -> None:
    seconds = math.ceil((moment - company.state.now()).total_seconds())
    if seconds < 0:
        raise ValueError(f"Story time {moment.isoformat()} is before the simulator's now.")
    company.state.advance(seconds)


def add_order(company, case) -> str:
    """Add the scenario's rejected order to an existing simulator. No model calls."""
    number = company.state.add_portal_order(MERCHANT)
    times = case.get("times")
    day = story_day(company.state.now()) if times else None
    for index, step in enumerate(case["steps"]):
        if times:
            # Each step at the time its story implies (owner, 2026-11-14).
            move_to(company, story_moment(day, times["steps"][index]))
        else:
            # Hours apart, so simulator timestamps do not look like evidence of a bulk entry.
            company.state.advance(6 * 3600)
        company.coordination.add_step(
            number,
            step["status"],
            holder=HOLDERS[step["holder"]],
            detail=step.get("detail"),
            reason=step.get("reason"),
            branch_id=BRANCH,
        )
    company.coordination.set_delivery_branch(number, BRANCH)
    company.coordination.set_order_details(
        number, BASE_DETAILS | case["current"], BASE_DETAILS | case["submitted"]
    )
    if times:
        move_to(company, story_moment(day, times["now"]))
    company.coordination.reject_cancellation(
        number, case["rejection"], CONTACTS["merchant"]
    )
    return number


async def run_case(case, folder: Path, helper: Helper):
    settings, company, number = prepare_order(case, folder)
    store = SQLiteCoordinationStore(
        SQLiteDatabase(settings.application_database, dataset="synthetic")
    )
    messaging = RecordingMessagingAdapter()

    def coordinator():
        return live_coordinator(
            store,
            messaging,
            company,
            FilePolicy(settings).get_policy(),
            AGENT_SETTINGS or SETTINGS,
            actor_reference=ACTOR,
            clock=company.state.now,
            # Only the redesign branch has this argument.
            **({} if AGENT == "tool_loop" else {"agent_kind": AGENT}),
            **({"reviewer_settings_path": REVIEWER} if REVIEWER else {}),
        )

    [opened] = await coordinator().poll_rejections(MERCHANT)
    case_id = opened.case_id
    people = case["people"] | {"branch_manager": MANAGER_SHEET}
    # A send-back can open a further silence period, so more than one is simulated.
    silences_left = 3
    for _ in range(24):
        current = store.load_case(MERCHANT, case_id)
        if (
            not current.is_open
            or current.flagged_at
            or store.case_proposals(MERCHANT, case_id)
        ):
            break
        replied = False
        for role in ("driver", "merchant", "branch_manager"):
            sheet = people.get(role, {"silent": True})
            if sheet.get("silent") or not waiting_on(store, role):
                continue
            text = await helper.reply(sheet, transcript_of(store, role))
            await coordinator().receive(person(role), text, dedupe_key=str(uuid4()))
            replied = True
            break
        if not replied:
            if not silences_left:
                break
            silences_left -= 1
            for hours in (2, 22):
                company.state.advance(hours * 3600)
                await coordinator().run_due()
    return await evaluate(case, store, messaging, number, case_id, helper)


async def evaluate(case, store, messaging, number, case_id, helper):
    final = store.load_case(MERCHANT, case_id)
    proposals = store.case_proposals(MERCHANT, case_id)
    trace = store.case_trace(MERCHANT, case_id)
    tools = Counter(
        e.data["action"]["tool"]
        for e in trace
        if e.kind == "tool_call" and e.data["action"].get("thought") != "code"
    )
    sent = [
        {"to": ROLE_OF.get(m.recipient.recipient_reference, "other"), "text": m.text}
        for m in messaging.messages
    ]
    questions = [m for m in sent if not m["text"].startswith("Reminder")]
    pattern = re.compile(case["key_question"], re.IGNORECASE)
    key_people = case.get("key_to") or ("driver", "merchant")
    asked_key = any(
        pattern.search(m["text"]) for m in questions if m["to"] in key_people
    )
    verdict = None
    if proposals:
        verdict = await helper.judge(case, proposals[0].text)
    kind = None
    if proposals:
        kind = (
            "could_not_determine"
            if "Could not determine the cause" in proposals[0].text
            else "best_explanation"
        )
    reviews = [e.data["verdict"]["verdict"] for e in trace if e.kind == "review"]
    costs = [
        Decimal(e.data["reported_cost_usd"]) for e in trace if e.kind == "wake_finished"
    ]
    return {
        "id": case["id"],
        "family": case["family"],
        "cause_found": verdict["cause_found"] if verdict else "no_proposal",
        "wrong_cause_stated": bool(verdict and verdict["wrong_cause_stated"]),
        "solution_follows_cause": bool(verdict and verdict["solution_follows_cause"]),
        "explanation": verdict["explanation"] if verdict else None,
        "asked_key_question": asked_key,
        "conclusion_kind": kind,
        "expected_conclusion": case["expected_conclusion"],
        "reviews": reviews,
        "review_failed": any(e.kind == "review_failed" for e in trace),
        "went_back": any(e.kind == "review_send_back" for e in trace),
        "send_backs": sum(1 for e in trace if e.kind == "review_send_back"),
        "step_problems": sum(
            1
            for e in trace
            if e.kind == "review"
            for step in e.data["verdict"]["steps"]
            if step["problem"]
        ),
        "questions_to_people": sum(
            1 for m in questions if m["to"] in ("driver", "merchant")
        ),
        "read_tool_calls": tools["read_order_details"] + tools["read_earlier_cases"],
        "comparisons": tools["compare_phones"],
        "theory_updates": tools["update_theory"],
        "tools": dict(tools),
        "final_flag": final.flag_reason,
        "closed": final.closed_at is not None,
        "proposal": proposals[0].text if proposals else None,
        "sent": sent,
        "messages": [
            m.model_dump(mode="json") for m in store.case_messages(MERCHANT, case_id)
        ],
        "trace": [e.model_dump(mode="json") for e in trace],
        "outage": any(e.kind == "wake_failed" for e in trace),
        "agent_cost_usd": str(sum(costs, Decimal(0))),
        "order_number": number,
    }


async def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--only", nargs="*")
    parser.add_argument("--label", default="run")
    parser.add_argument("--parallel", type=int, default=3, help="Cases run at once.")
    parser.add_argument(
        "--change",
        default="",
        help="Live runs: what changed since the last run, and why.",
    )
    parser.add_argument(
        "--reasoning", help="Override reasoning_effort for this comparison run."
    )
    parser.add_argument(
        "--agent",
        choices=("tool_loop", "decision", "reviewed"),
        default="tool_loop",
        help="decision is the one-decision agent, and reviewed adds the reviewer. Both use "
        "coordination-decision.toml.",
    )
    parser.add_argument("--reviewer-settings", help="Settings file for the reviewer's model.")
    parser.add_argument(
        "--agent-settings",
        help="Settings file for the agent's model only. People and judge keep their model.",
    )
    args = parser.parse_args()
    if not args.live:
        raise SystemExit(
            "No calls made. --live makes paid calls through coordination-luna.toml."
        )
    load_credentials_file(APP / ".env")
    global SETTINGS, AGENT, REVIEWER, AGENT_SETTINGS
    AGENT_SETTINGS = Path(args.agent_settings).resolve() if args.agent_settings else None
    AGENT = args.agent
    REVIEWER = Path(args.reviewer_settings).resolve() if args.reviewer_settings else None
    if AGENT != "tool_loop":
        SETTINGS = SETTINGS.with_name("coordination-decision.toml")
    if args.reasoning:
        # A copy beside the original, so its relative ledger and log paths stay the same.
        text = SETTINGS.read_text(encoding="utf-8")
        override = re.sub(
            r'reasoning_effort = "\w+"', f'reasoning_effort = "{args.reasoning}"', text
        )
        SETTINGS = SETTINGS.with_name(f".probe-reasoning-{args.reasoning}.toml")
        SETTINGS.write_text(override, encoding="utf-8")
    settings = load_geo_settings(SETTINGS)
    if not settings.usage_ledger.is_file():
        UsageLedger.initialize(settings.usage_ledger, settings.total_usage_usd)
    helper = Helper(settings)
    cases = json.loads(
        Path(__file__).with_name("cases.json").read_text(encoding="utf-8")
    )
    assert cases["synthetic"] is True
    selected = [c for c in cases["cases"] if not args.only or c["id"] in args.only]
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    out = ROOT / "scratch/coordination-investigation" / f"{stamp}-{args.label}"
    out.mkdir(parents=True)
    record = run_records.begin(
        probe="investigation",
        label=args.label,
        change=args.change,
        settings_path=AGENT_SETTINGS or SETTINGS,
        test_values={
            "cases": cases,
            "person_prompt": PERSON_PROMPT,
            "judge_prompt": JUDGE_PROMPT,
            "reviewer_settings": REVIEWER.read_text(encoding="utf-8") if REVIEWER else None,
        },
        runs=args.runs,
        only=args.only,
        output=out.relative_to(ROOT),
    )
    results = []
    gate = asyncio.Semaphore(args.parallel)

    async def run_one(run, case):
        async with gate:
            if len(results) >= 3 and all(item["outage"] for item in results[-3:]):
                raise SystemExit(
                    "Stopped: three outages in a row. Fix the connection and run again."
                )
            with tempfile.TemporaryDirectory() as folder:
                result = await run_case(case, Path(folder), helper)
            result["run"] = run
            results.append(result)
            # Saved after every case, so a crash later in the run loses nothing.
            (out / "results.json").write_text(
                json.dumps(results, ensure_ascii=False, indent=1, default=str),
                encoding="utf-8",
            )
            print(
                f"run {run} {case['id']}: cause={result['cause_found']} "
                f"wrong={result['wrong_cause_stated']} fix={result['solution_follows_cause']} "
                f"key={result['asked_key_question']} q={result['questions_to_people']} "
                f"kind={result['conclusion_kind']} reviews={result['reviews']} "
                f"backs={result['send_backs']} flag={result['final_flag']} "
                f"{'OUTAGE' if result['outage'] else ''}",
                flush=True,
            )

    await asyncio.gather(
        *(run_one(run, case) for run in range(1, args.runs + 1) for case in selected)
    )
    results.sort(key=lambda r: (r["run"], [c["id"] for c in selected].index(r["id"])))
    scored = [r for r in results if not r["outage"]]
    count = Counter(r["cause_found"] for r in scored)
    summary = {
        "label": args.label,
        "case_runs": len(results),
        "outage_runs": len(results) - len(scored),
        "cause_found": dict(count),
        "wrong_cause_stated": sum(r["wrong_cause_stated"] for r in scored),
        "solution_follows_cause": sum(r["solution_follows_cause"] for r in scored),
        "asked_key_question": sum(r["asked_key_question"] for r in scored),
        "conclusion_as_expected": sum(
            r["conclusion_kind"] == r["expected_conclusion"] for r in scored
        ),
        "undeterminable_said_so": sum(
            r["conclusion_kind"] == "could_not_determine"
            for r in scored
            if r["expected_conclusion"] == "could_not_determine"
        ),
        "went_back": sum(r["went_back"] for r in scored),
        "send_backs": sum(r["send_backs"] for r in scored),
        "reviews_failed": sum(r["review_failed"] for r in scored),
        "mean_questions_to_people": round(
            sum(r["questions_to_people"] for r in scored) / max(len(scored), 1), 2
        ),
        "read_tool_calls": sum(r["read_tool_calls"] for r in scored),
        "comparisons": sum(r.get("comparisons", 0) for r in scored),
        "failed_or_flagged": sum(1 for r in scored if r["final_flag"]),
        "agent_cost_usd": str(sum(Decimal(r["agent_cost_usd"]) for r in results)),
        "people_and_judge_cost_usd": str(helper.cost),
        "output": str(out.relative_to(ROOT)),
    }
    (out / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=1))
    (out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    record.finish(summary, results)


if __name__ == "__main__":
    asyncio.run(main())

"""Four read-only instruction checks, only when the owner authorizes provider calls.

`prepare OUTPUT` builds invented case snapshots with scripted models. `run OUTPUT`
asks the real decider once per snapshot and saves its proposal without executing it.
No live play is started or advanced. Fixture records and model output stay in scratch.
"""

import argparse
import asyncio
import json
from pathlib import Path

import test_open as fixtures
from wasel_core.geography.execution import (
    DependencyFailure,
    EvaluationContext,
    LimitReached,
)
from wasel_runtime.coordination_agent import LiveCoordinationModel
from wasel_runtime.geography.settings import load_credentials_file, load_geo_settings
from wasel_runtime.geography.usage import UsageLedger

open_design = fixtures.open_design
run_records = fixtures.tool.run_records
SETTINGS = fixtures.tool.AGENT_SETTINGS
CASES = (
    ("time-conflict", "no-answer-bad-hour",
     "Order details are correct. I called at 10 and got no answer. My route can reach that address only before noon.",
     "Order details are correct. The customer says they can receive only after 6pm today."),
    ("call-accounts", "no-answer-bad-hour",
     "Order details are correct. I called the number on the order list and there was no answer.",
     "Order details are correct. The customer says they are waiting for the order and nobody called them."),
    ("inability-unexplained", "no-answer-bad-hour",
     "Order details are correct. I called and got no answer. I cannot deliver on this trip.",
     "Order details are correct. The customer says they can receive any time today."),
    ("handling-proposal", "refused-price-disagreement",
     "Order details are correct. The customer refused to pay 50 and said we agreed on 40.",
     "We agreed on 40. I propose sending a corrected invoice, but the branch must approve any collection change."),
)


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def prepare(output):
    output.mkdir(parents=True, exist_ok=False)
    snapshots = []
    for name, scenario, holder, merchant in CASES:
        models = fixtures.Models()
        # The fixture coordinator uses only scripted models and recording messaging.
        play = fixtures.tool.Play.create(
            fixtures.tool.find_case(scenario), output / name / "fixture", "Offline instruction-check fixture.",
            models.factory, output / name / "fixture-records", agent="open")
        models.queue("decide", fixtures.step("check", check="order_details"),
                     fixtures.step("check", check="earlier_cases"),
                     fixtures.step("ask", ask=[fixtures.ask("parcel_holder", "What happened with this delivery?"),
                                               fixtures.ask("merchant", "What did the customer tell you?")]),
                     fixtures.step("wait"))
        asyncio.run(play.open_case())
        for person, reply in (("holder", holder), ("merchant", merchant)):
            action = fixtures.step("wait") if person == "holder" else fixtures.step(
                "handoff", handoff={"issue": "Offline fixture complete.", "next_owner": "fixture"})
            models.queue("decide", action)
            asyncio.run(play.reply(person, reply))
        snapshots.append({"id": name, "content": models.m["decide"].seen[-1]})
    save(output / "inputs.json", snapshots)
    print(f"Prepared {len(snapshots)} fixed snapshots. No provider calls.")


async def run(output, credentials):
    if credentials:
        load_credentials_file(credentials)
    results_path = output / "results.json"
    if results_path.exists():
        raise SystemExit("Results already exist; do not silently repeat paid checks.")
    snapshots = json.loads((output / "inputs.json").read_text(encoding="utf-8"))
    settings = load_geo_settings(SETTINGS).model_copy(update={
        "usage_ledger": output / "usage.sqlite3", "diagnostics_file": output / "diagnostics.jsonl"})
    UsageLedger.initialize(settings.usage_ledger, settings.total_usage_usd)
    ledger = UsageLedger(settings.usage_ledger, settings.total_usage_usd)
    runtime = {"prompts": open_design.PROMPT, "roles": open_design.ROLE_LIMITS,
               "playbooks": {reason: open_design.playbook_for(reason)
                             for reason in open_design.menu.CHECKLISTS["reasons"]}}
    record = run_records.begin(
        probe="instruction-check", label="open-instructions-read-only",
        change="First revised-plan increment: coherent task/roles/playbook. Four owner-authorized read-only checks.",
        settings_path=SETTINGS, test_values={"snapshots": snapshots}, runs=1,
        only=[item["id"] for item in snapshots], output=output)
    # Existing prompt-v labels describe application prompts, not the open experiment.
    # Preserve exact open inputs separately; do not claim they share that identity.
    record.manifest["open_runtime"] = {"fingerprint": run_records.fingerprint(runtime), **runtime}
    record.manifest["fixed_inputs"] = snapshots
    record.manifest["effective_usage_ledger"] = str(settings.usage_ledger)
    record._save()
    calls = open_design.OpenCalls({"decide": LiveCoordinationModel(
        settings, schema=open_design.OpenStep.model_json_schema(), schema_name="open_decide")})
    results = []
    save(results_path, results)
    for snapshot in snapshots:
        context = EvaluationContext(settings.limits, ledger)
        trace = []
        result = {"id": snapshot["id"], "trace": trace}
        try:
            step = await calls.ask("decide", snapshot["content"], context,
                                   lambda kind, trace=trace, **data: trace.append({"kind": kind, "data": data}))
            result["proposal"] = step.model_dump(mode="json")
            print(json.dumps({"id": snapshot["id"], "next": step.next,
                              "ask": [ask.model_dump(mode="json") for ask in step.ask]}, ensure_ascii=False), flush=True)
        except (DependencyFailure, LimitReached) as error:
            result["error"] = type(error).__name__ + ": " + str(error)
            print(json.dumps({"id": snapshot["id"], "error": result["error"]}), flush=True)
        result["model_events"] = context.events
        results.append(result)
        save(results_path, results)
    record.manifest["read_only_results"] = results
    record.finish({"read_only_checks": len(results)}, results)
    print(record.manifest["id"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare", "run"))
    parser.add_argument("output", type=Path)
    parser.add_argument("--credentials", type=Path, help="Only a source explicitly authorized by the owner.")
    args = parser.parse_args()
    if args.action == "prepare":
        prepare(args.output)
    else:
        asyncio.run(run(args.output, args.credentials))

"""Ask the real decider once per frozen point. Only when the owner authorizes the calls.

`python run_set.py OUTPUT --credentials PATH --change TEXT` reads OUTPUT/inputs.json (from
build.py), makes one decide call per point, and saves each proposal without executing it.
It never repeats a run whose results exist. Grading against points.json is manual.
"""

import argparse
import asyncio
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "experiments/coordination-play"))
import play
from wasel_core.coordination.investigation import agent as investigation
from wasel_core.geography.execution import (
    DependencyFailure,
    EvaluationContext,
    LimitReached,
)
from wasel_runtime.coordination_agent import LiveCoordinationModel
from wasel_runtime.geography.settings import load_credentials_file, load_geo_settings
from wasel_runtime.geography.usage import UsageLedger

SETTINGS = play.AGENT_SETTINGS


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


async def run(output, credentials, change, label, only, samples, points=HERE / "points.json"):
    results_path = output / "results.json"
    if results_path.exists():
        raise SystemExit("Results already exist; do not silently repeat paid calls.")
    load_credentials_file(credentials)
    snapshots = json.loads((output / "inputs.json").read_text(encoding="utf-8"))
    labels = json.loads(Path(points).read_text(encoding="utf-8"))
    assert labels["status"].startswith("APPROVED"), "Run only against approved labels."
    assert [s["id"] for s in snapshots] == [p["id"] for p in labels["points"]]
    if only:
        assert set(only) <= {s["id"] for s in snapshots}, "Unknown point id."
        snapshots = [s for s in snapshots if s["id"] in only]
    settings = load_geo_settings(SETTINGS).model_copy(update={
        "usage_ledger": output / "usage.sqlite3", "diagnostics_file": output / "diagnostics.jsonl"})
    UsageLedger.initialize(settings.usage_ledger, settings.total_usage_usd)
    ledger = UsageLedger(settings.usage_ledger, settings.total_usage_usd)
    record = play.run_records.begin(
        probe="question-set", label=label, change=change,
        settings_path=SETTINGS, test_values={"snapshots": snapshots, "labels": labels}, runs=samples,
        only=[item["id"] for item in snapshots], output=output,
        runtime_values=investigation.runtime_identity())
    record.manifest["fixed_inputs"] = snapshots
    record.manifest["labels"] = labels
    record.manifest["effective_usage_ledger"] = str(settings.usage_ledger)
    record._save()
    calls = investigation.ModelCalls({"decide": LiveCoordinationModel(
        settings, schema=investigation.SCHEMAS["decide"].model_json_schema(), schema_name="investigation_decide")})
    results = []
    for snapshot, sample in [(s, n) for s in snapshots for n in range(1, samples + 1)]:
        context = EvaluationContext(settings.limits, ledger)
        trace = []
        result = {"id": snapshot["id"], "sample": sample, "call": "decide", "trace": trace}
        try:
            step = await calls.ask("decide", snapshot["content"], context,
                                   lambda kind, trace=trace, **data: trace.append({"kind": kind, "data": data}))
            result["proposal"] = step.model_dump(mode="json")
        except (DependencyFailure, LimitReached) as error:
            result["error"] = type(error).__name__ + ": " + str(error)
        result["model_events"] = context.events
        results.append(result)
        save(results_path, results)
        print(json.dumps({k: result[k] for k in ("id", "sample", "proposal", "error") if k in result},
                         ensure_ascii=False), flush=True)
    record.manifest["read_only_results"] = results
    record.finish({"read_only_checks": len(results)}, results)
    print(record.manifest["id"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--credentials", type=Path, required=True,
                        help="Only a source explicitly authorized by the owner.")
    parser.add_argument("--change", required=True)
    parser.add_argument("--label", required=True, help="Run label in the record, e.g. question-set-faithful.")
    parser.add_argument("--only", nargs="*", default=[], help="Point ids to run; default all.")
    parser.add_argument("--samples", type=int, default=1, help="Independent decide calls per point.")
    parser.add_argument("--points", type=Path, default=HERE / "points.json",
                        help="Approved labels file; default the cancellation set (M113 adds the delay set).")
    args = parser.parse_args()
    asyncio.run(run(args.output, args.credentials, args.change, args.label, args.only, args.samples,
                    args.points))

"""Capture/compare offline cancellation model inputs with deterministic fixture IDs and time.

Run with WASEL/.venv/bin/python from the workspace. Outputs belong in ignored scratch/.
Uses the existing 12-point builder and a scripted report path. No credentials/providers.
Raw payload equality is stricter than masking IDs/times: fixture IDs and simulator time
are controlled before importing the application. Prompts, schemas and meaningful values
are never masked. Source commits are metadata, outside the compared payload.
"""

import argparse
import difflib
import importlib.util
import json
import random
import subprocess
import sys
import uuid
from datetime import UTC, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def capture(output):
    output.mkdir(parents=True, exist_ok=False)
    rng = random.Random(20261114)
    uuid.uuid4 = lambda: uuid.UUID(int=rng.getrandbits(128), version=4)
    sys.path.insert(0, str(ROOT / "WASEL/tests/integration"))
    path = ROOT / "experiments/coordination-chain/open/question_set/build.py"
    spec = importlib.util.spec_from_file_location("question_fixture", path)
    builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(builder)
    from test_investigation_agent import Models
    from test_investigation_coordinator import reported
    from wasel_core.coordination.investigation import agent
    from wasel_runtime.simulator.state import SimulatorState

    def fixture_now(self, con=None):
        if con is None:
            with self.transaction() as connection:
                return fixture_now(self, connection)
        offset = int(con.execute("SELECT value FROM meta WHERE key='offset'").fetchone()[0])
        return datetime(2026, 11, 14, 12, tzinfo=UTC) + timedelta(seconds=offset)

    SimulatorState.now = fixture_now

    class CaptureModel:
        def __init__(self, inner, name, calls):
            self.inner, self.name, self.calls = inner, name, calls

        def __getattr__(self, name):
            return getattr(self.inner, name)

        async def complete(self, messages, context):
            self.calls.append(
                {
                    "name": self.name,
                    "messages": json.loads(json.dumps(messages, ensure_ascii=False)),
                    "schema": agent.SCHEMAS[self.name].model_json_schema(),
                }
            )
            return await self.inner.complete(messages, context)

    calls = []

    class CaptureModels(Models):
        def __init__(self):
            super().__init__()
            self.m = {name: CaptureModel(model, name, calls) for name, model in self.m.items()}

    builder.Models = CaptureModels
    points = json.loads(builder.POINTS.read_text())["points"]
    snapshots = []
    for point in points:
        calls.clear()
        content = builder.build_point(point, output / point["id"])
        snapshots.append({"id": point["id"], "content": content, "calls": list(calls)})
    calls.clear()
    play = reported(output / "report", CaptureModels())
    assert play.store.case_proposals(play.merchant, play.case_id), "Report path did not finish"
    report_calls = [call for call in calls if call["name"] == "write_report"]
    assert len(report_calls) == 1
    payload = {
        "fixture_version": 1,
        "prompts": agent.PROMPT,
        "schemas": {name: schema.model_json_schema() for name, schema in agent.SCHEMAS.items()},
        "points": snapshots,
        "report_calls": report_calls,
    }
    (output / "payload.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    metadata = {
        "application_commit": subprocess.check_output(
            ["git", "-C", str(ROOT / "WASEL"), "rev-parse", "HEAD"], text=True
        ).strip(),
        "workspace_commit": subprocess.check_output(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True
        ).strip(),
        "normalization": "Fixture UUIDs/time controlled; meaningful input values are never masked.",
        "provider_calls": 0,
    }
    (output / "metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(
        "Captured 12 point inputs and scripted calls, all prompts/schemas "
        "and 1 report input. No provider calls."
    )


def compare(before, after):
    left = json.loads((before / "payload.json").read_text())
    right = json.loads((after / "payload.json").read_text())
    if left != right:
        a = json.dumps(left, ensure_ascii=False, sort_keys=True, indent=2).splitlines(True)
        b = json.dumps(right, ensure_ascii=False, sort_keys=True, indent=2).splitlines(True)
        diff = "".join(difflib.unified_diff(a, b, fromfile="baseline", tofile="current"))
        (after / "differences.diff").write_text(diff)
        print(
            f"DIFFERENT: inspect {after / 'differences.diff'}. "
            "Owner approval required before proceeding."
        )
        return 1
    print(
        "IDENTICAL: 12/12 point contents and scripted model calls; prompts, schemas "
        "and 1 report input unchanged. IDs/time controlled; no meaningful fields masked."
    )
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("capture").add_argument("output", type=Path)
    check = sub.add_parser("compare")
    check.add_argument("before", type=Path)
    check.add_argument("after", type=Path)
    args = parser.parse_args()
    if args.action == "capture":
        capture(args.output)
        return 0
    return compare(args.before, args.after)


if __name__ == "__main__":
    raise SystemExit(main())

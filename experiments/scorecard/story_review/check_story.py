"""Offline check of one story file against the shared cast. No model calls.

Run from the WASEL folder:
    uv run python ../experiments/scorecard/story_review/check_story.py <story .json>
"""

import json
import re
import sys
import tempfile
from pathlib import Path

from wasel_runtime.evaluation.session import CAST, StoryCast, StorySession

WORDS = re.compile(r"invented|fixture|simulat|assum|synthetic|\btest", re.I)
path = Path(sys.argv[1])
story = json.loads(path.read_text("utf-8"))
sheet = story["sheet"]
cast = StoryCast(sheet)
holders = cast.holders()
problems = []
for step in sheet["steps"] + [sheet.get("company_observation") or {}]:
    if step and step.get("holder") not in holders:
        problems.append(f"unknown holder {step.get('holder')!r}; use one of {sorted(holders)}")
for sc in story["expected"].get("script", []):
    for action in sc["do"]:
        if isinstance(action.get("step"), dict) and action["step"]["holder"] not in holders:
            problems.append(f"unknown script holder {action['step']['holder']!r}")
shown = {
    "steps": json.dumps(sheet["steps"]),
    "current": json.dumps(sheet.get("current")),
    "submitted": json.dumps(sheet.get("submitted")),
    "rejection": json.dumps(sheet.get("rejection")),
    "company_observation": json.dumps(sheet.get("company_observation")),
    "customer": json.dumps(sheet.get("customer")),
    "script": json.dumps(story["expected"].get("script", [])),
}
shown |= {f"people.{r}": json.dumps(p) for r, p in sheet["people"].items()}
for field, text in shown.items():
    for word in sorted({m.group(0).lower() for m in WORDS.finditer(text)}):
        problems.append(f"{field} contains {word!r}")
with tempfile.TemporaryDirectory() as folder:
    session = StorySession(
        sheet, Path(folder) / "s", None, Path("examples/simulator.toml")
    )
    with session.company.state.transaction() as con:
        steps = session.company.coordination._steps(con, session.number)
    print("Record the agent will see:")
    for s in steps:
        print(f"  {s.status} · held by {s.holder.display_name} · {s.detail or ''} {s.reason or ''}")
    print("Order details:", cast.details() | (sheet.get("current") or {}))
    for role in sheet["people"]:
        if role in ("driver", "other_driver", "branch_staff", "branch_manager", "merchant"):
            print(f"  {role}: {cast.who(role)}")
print("PROBLEMS:" if problems else "OK: no problems found")
for p in problems:
    print("  -", p)
sys.exit(1 if problems else 0)

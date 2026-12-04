"""Collect the case agent's plan reports from saved scorecard results.

Usage: python -I extract_reports.py OUT.json RESULTS_OR_DIR [...]

Walks every results.json under the given paths (skipping baseline agents), finds WASEL messages
whose text has the case agent's report shape ("Suggested next step: ...\n\nYour decision: ..."),
and writes the distinct (plan, question) pairs with the story they came from. No model calls.
"""

import json
import sys
from pathlib import Path

STEP = "Suggested next step: "
DECISION = "\n\nYour decision: "


def messages(node):
    if isinstance(node, dict):
        if isinstance(node.get("text"), str) and "to" in node:
            yield node
        for value in node.values():
            yield from messages(value)
    elif isinstance(node, list):
        for value in node:
            yield from messages(value)


def transcript_texts(path):
    """Hand-grading transcripts quote each message as '> ' lines."""
    lines = path.read_text(encoding="utf-8").splitlines()
    block = []
    for line in [*lines, ""]:
        if line.startswith(">"):
            block.append(line[1:].removeprefix(" "))
        elif block:
            yield "\n".join(block)
            block = []


def texts(f):
    if f.suffix == ".md":
        story = f.stem.split("-", 1)[-1].rsplit("-try-", 1)[0]
        for text in transcript_texts(f):
            yield story, text
    elif f.name == "final-state.json":
        for m in messages(json.loads(f.read_text(encoding="utf-8"))):
            yield f.parent.name, m["text"]
    else:
        for story in json.loads(f.read_text(encoding="utf-8")):
            for m in messages(story):
                yield story.get("story"), m["text"]


def main(out, *paths):
    files = []
    for arg in map(Path, paths):
        if arg.is_file():
            files.append(arg)
        else:
            for pattern in ("results.json", "final-state.json", "*-try-*.md"):
                files += sorted(arg.rglob(pattern))
    seen = {}
    for f in files:
        if "baselines" in f.parts:
            continue
        for story, text in texts(f):
            if STEP not in text or DECISION not in text:
                continue
            plan, _, question = text.rsplit(STEP, 1)[1].partition(DECISION)
            key = (" ".join(plan.split()), " ".join(question.split()))
            entry = seen.setdefault(key, {"story": story, "files": set()})
            entry["files"].add(f.parent.name)
    rows = [
        {"plan": p, "question": q, "story": e["story"], "runs": sorted(e["files"])}
        for (p, q), e in seen.items()
    ]
    Path(out).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(rows)} distinct reports from {len(files)} result files")


if __name__ == "__main__":
    main(*sys.argv[1:])

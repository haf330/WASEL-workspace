"""Build the frozen question-choice inputs. Offline: scripted models only, no provider calls.

`python build.py OUTPUT` replays every point in points.json through the current open
runtime and saves the exact decide input after each point's last reply, in OUTPUT/inputs.json.
OUTPUT/inputs.json uses the same format as check_instructions.py, so its `run` step can use
the file once the owner approves the labels and authorizes the calls.
"""

import argparse
import asyncio
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import test_open as fixtures  # noqa: E402

POINTS = HERE / "points.json"
PERSON = {"holder": "parcel_holder", "merchant": "merchant"}


def actions(block):
    steps = []
    for action in block:
        if "check" in action:
            steps.append(fixtures.step("check", check=action["check"]))
        else:
            steps.append(fixtures.step("ask", ask=[fixtures.ask(PERSON[action["ask"]], action["q"])]))
    return steps + [fixtures.step("wait")]


def build_point(point, folder):
    events = point["events"]
    assert "agent" in events[0] and events[-1].get("reply"), point["id"]
    models = fixtures.Models()
    play = fixtures.tool.Play.create(
        fixtures.tool.find_case(point["scenario"]), folder / "fixture", "Offline question-set fixture.",
        models.factory, folder / "fixture-records", agent="open")
    models.queue("decide", *actions(events[0]["agent"]))
    asyncio.run(play.open_case())
    rest = events[1:]
    for index, event in enumerate(rest):
        if "agent" in event:
            continue
        following = rest[index + 1] if index + 1 < len(rest) else None
        if following is None:
            before = len(models.m["decide"].seen)
            models.queue("decide", fixtures.step("handoff", handoff={"issue": "Fixture complete.", "next_owner": "fixture"}))
        else:
            models.queue("decide", *actions(following["agent"]))
        note = asyncio.run(play.reply(event["reply"], event["text"]))
        assert not note, (point["id"], note)
    assert not models.m["decide"].replies, (point["id"], "scripted steps left unused")
    refused = [seen["not_done"] for seen in models.m["decide"].seen if seen.get("not_done")]
    assert not refused, (point["id"], refused)
    content = models.m["decide"].seen[before]
    assert events[-1]["text"].strip() in json.dumps(content, ensure_ascii=False), point["id"]
    return content


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    spec = json.loads(POINTS.read_text(encoding="utf-8"))
    snapshots = [{"id": point["id"], "content": build_point(point, args.output / point["id"])}
                 for point in spec["points"]]
    text = json.dumps(snapshots, ensure_ascii=False, indent=1) + "\n"
    (args.output / "inputs.json").write_text(text, encoding="utf-8")
    print(f"Built {len(snapshots)} frozen inputs, sha256 {hashlib.sha256(text.encode()).hexdigest()[:12]}. "
          "No provider calls.")


if __name__ == "__main__":
    main()

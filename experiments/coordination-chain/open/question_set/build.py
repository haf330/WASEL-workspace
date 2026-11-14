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
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "experiments/coordination-play"))
sys.path.insert(0, str(ROOT / "WASEL/tests/integration"))
import play as tool
from test_investigation_agent import Models, ask, step

POINTS = HERE / "points.json"
PERSON = {"holder": "parcel_holder", "merchant": "merchant"}


def reply_numbers(events):
    """Message numbers of each reply ('rN'): 0 is the rejection, then every sent ask and reply in order."""
    numbers, number, replies = {"rej": 0}, 0, 0
    for event in events:
        for action in event.get("agent", ()):
            number += "ask" in action
        if "reply" in event:
            number, replies = number + 1, replies + 1
            numbers[f"r{replies}"] = number
    return numbers


def earlier_fields(point):
    """The faithful notes, ledger and thinking of the last scripted step before the final reply."""
    earlier, numbers = point.get("earlier"), reply_numbers(point["events"])
    if not earlier:
        return {}
    cite = lambda refs: [numbers[ref] for ref in refs]
    return {"notes": [{**note, "refs": cite(note["refs"])} for note in earlier["notes"]],
            "ledger": [{**entry, "refs": cite(entry["refs"])} for entry in earlier["ledger"]],
            "thinking": earlier["thinking"]}


def actions(block, fields=None):
    steps = []
    for action in block:
        if "check" in action:
            steps.append(step("check", check=action["check"]))
        else:
            steps.append(step("ask", ask=[ask(PERSON[action["ask"]], action["q"])]))
    steps.append(step("wait"))
    return [{**step, **(fields or {})} for step in steps]


def build_point(point, folder):
    events = point["events"]
    assert "agent" in events[0] and events[-1].get("reply"), point["id"]
    models = Models()
    play = tool.Play.create(
        tool.find_case(point["scenario"]), folder / "fixture", "Offline question-set fixture.",
        models.factory, folder / "fixture-records", agent="investigation")
    fields = earlier_fields(point)
    final_block = max(i for i, event in enumerate(events) if "agent" in event)
    models.queue("decide", *actions(events[0]["agent"], fields if final_block == 0 else None))
    asyncio.run(play.open_case())
    rest = events[1:]
    for index, event in enumerate(rest):
        if "agent" in event:
            continue
        following = rest[index + 1] if index + 1 < len(rest) else None
        if following is None:
            before = len(models.m["decide"].seen)
            models.queue("decide", step("handoff", handoff={"issue": "Fixture complete.", "next_owner": "fixture"}))
        else:
            models.queue("decide", *actions(following["agent"], fields if index + 2 == final_block else None))
        note = asyncio.run(play.reply(event["reply"], event["text"]))
        assert not note, (point["id"], note)
    assert not models.m["decide"].replies, (point["id"], "scripted steps left unused")
    refused = [seen["not_done"] for seen in models.m["decide"].seen if seen.get("not_done")]
    assert not refused, (point["id"], refused)
    content = models.m["decide"].seen[before]
    assert events[-1]["text"].strip() in json.dumps(content, ensure_ascii=False), point["id"]
    texts = {message["number"]: message["text"] for message in content["messages"]}
    for event_ref, number in reply_numbers(events).items():
        if event_ref != "rej":
            reply = [e for e in events if "reply" in e][int(event_ref[1:]) - 1]
            assert texts.get(number, "").strip() == reply["text"].strip(), (point["id"], event_ref, number)
    if fields:
        assert [note["text"] for note in content["your_notes"]] == [n["text"] for n in fields["notes"]], point["id"]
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

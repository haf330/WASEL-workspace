"""Build the frozen delay question-set inputs. Offline: scripted models only, no provider calls.

`python build.py OUTPUT` replays every point in points.json through the application's case
investigator and saves the exact decide input right after each point's last event, in
OUTPUT/inputs.json (same format as the cancellation set, so its runner can use it once the
owner approves the labels and authorizes the calls). Use an ignored scratch/ path.
"""

import argparse
import asyncio
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/coordination-play"))
sys.path.insert(0, str(ROOT / "WASEL/tests/integration"))
import play as tool  # noqa: E402
from test_investigation_agent import Models, ask, step  # noqa: E402

POINTS = HERE / "points.json"
PERSON = {"holder": "parcel_holder", "merchant": "merchant", "staff": "branch_staff"}


def actions(block):
    return [step("ask", ask=[ask(PERSON[a["ask"]], a["q"])]) for a in block] + [step("wait")]


def agreement_step(models, agree, quote):
    def decide(_):
        seen = models.m["decide"].seen[-1]
        number = next(m["number"] for m in seen["messages"] if m.get("text") == quote)
        return step(
            "quiet_wait",
            agreement={
                "next_step": agree["next_step"],
                "sources": [{"message": number, "quote": quote}],
            },
        )

    return decide


def build_point(point, folder):
    models = Models()
    seen = models.m["decide"].seen
    models.m["decide"].default = step("wait")
    session = tool.Play.create(
        tool.find_case(point["scenario"]),
        folder / "fixture",
        "Offline delay question-set fixture.",
        models.factory,
        folder / "fixture-records",
        agent="investigation",
    )
    events = point["events"]
    replies, index = [], 0
    if events and "agent" in events[0]:
        models.queue("decide", *actions(events[0]["agent"]))
        index = 1
    asyncio.run(session.open_case())
    if not events:
        return seen[0]
    while index < len(events):
        event = events[index]
        following = events[index + 1] if index + 1 < len(events) else None
        before = len(seen)
        if "reply" in event:
            replies.append(event["text"])
            if following and "agent" in following:
                models.queue("decide", *actions(following["agent"]))
            elif following and "agree" in following:
                quote = replies[int(following["agree"]["quote_of"][1:]) - 1]
                models.m["decide"].default = agreement_step(models, following["agree"], quote)
            note = asyncio.run(session.reply(event["reply"], event["text"]))
            models.m["decide"].default = step("wait")
            assert not note, (point["id"], note)
            if following is None:
                content = seen[before]
                assert event["text"].strip() in json.dumps(content, ensure_ascii=False)
                return content
            index += 2 if following and ("agent" in following or "agree" in following) else 1
        elif "step" in event:
            observed = event["step"]
            session.company_step(
                observed["status"], observed["holder"], detail=observed.get("detail")
            )
            asyncio.run(session.wait(event["wait_hours"]))
            assert len(seen) > before, (point["id"], "no decide call after the company step")
            if following is None:
                content = seen[before]
                assert observed["status"] in json.dumps(content, ensure_ascii=False)
                return content
            index += 1
        else:
            raise ValueError(f"{point['id']}: unexpected event {event}")
    raise ValueError(f"{point['id']}: no final decide input")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--points", type=Path, default=POINTS, help="Points file to build.")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    spec = json.loads(args.points.read_text(encoding="utf-8"))
    snapshots = [
        {"id": point["id"], "content": build_point(point, args.output / point["id"])}
        for point in spec["points"]
    ]
    for snapshot in snapshots:
        refused = snapshot["content"].get("not_done")
        assert not refused, (snapshot["id"], refused)
    text = json.dumps(snapshots, ensure_ascii=False, indent=1) + "\n"
    (args.output / "inputs.json").write_text(text, encoding="utf-8")
    digest = hashlib.sha256(text.encode()).hexdigest()[:12]
    print(f"Built {len(snapshots)} frozen inputs, sha256 {digest}. No provider calls.")


if __name__ == "__main__":
    main()

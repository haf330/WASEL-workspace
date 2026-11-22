"""Review probes for the points design (M156-M158), app 970c2d9. See
2026-11-22-points-design-review.md. To run: copy into WASEL/tests/integration/ as
test_zz_review_scratch.py, run pytest on it, then delete the copy. Each test passing means the
problem it names is still there."""

import asyncio

from test_coordination_records import MERCHANT
from test_coordination_staff import BRANCH, STAFF, staff_case  # noqa: F401
from test_investigation_delays import seed
from test_investigation_points import WAIT, on, opened, settle, trace

from test_investigation_agent import Models
from wasel_core.adapters.recording_messaging import RecordingMessagingAdapter


def test_branch_holder_alias_is_never_limited(staff_case):
    company, store, policy = staff_case
    policy = policy.model_copy(update={"coordination_memory": "points"})
    number = seed(company, BRANCH, "delay")
    models, messaging = Models(), RecordingMessagingAdapter()
    coord = models.factory(store, messaging, company, policy, company.state.now)
    questions = ["What happened?", "Where is it now?", "Who has it?", "When will it go out?"]
    points = ["A1", "A2", "A5", "new: shelf"]
    models.queue("decide", on(points[0], "parcel_holder", questions[0]), WAIT)
    case = asyncio.run(coord.poll_delays(MERCHANT))[0]
    for i in range(1, 4):
        models.queue("write_memory", {"updates": []})
        models.queue("decide", on(points[i], "parcel_holder", questions[i]), WAIT)
        asyncio.run(coord.receive(STAFF, f"Hmm {i}.", dedupe_key=f"r{i}"))
    asked = [e.data for e in store.case_trace(MERCHANT, case.case_id) if e.kind == "open_asked"]
    seen = models.m["decide"].seen[-1]
    print("ASKED TO:", [a["to"] for a in asked])
    print("ROUNDS:", seen["question_rounds"])
    ask_tool = [t for t in seen["your_tools"] if t["tool"] == "ask"]
    print("ASK OFFERED:", bool(ask_tool))
    # Four questions reached the same branch staff contact; the limit is 3 per person.
    assert len(asked) == 4 and {a["to"] for a in asked} == {"branch_staff"}


def test_a_second_persons_first_vague_reply_closes_the_point(tmp_path):
    models = Models()
    play = opened(tmp_path, models, on("A2", "parcel_holder", "Why did it fail?"), WAIT)
    models.m["decide"].default = WAIT

    def vague(_):
        reply = models.m["write_memory"].seen[-1]["new_replies"][-1]
        return {"updates": [settle("A2", reply["number"], reply["text"], state="vague")]}

    models.m["write_memory"].default = vague
    models.queue("decide", on("A2", "merchant", "Did the customer say why?"), WAIT)
    asyncio.run(play.reply("holder", "not sure"))
    print("AFTER DRIVER:", [e for e in trace(play, "point_asked")], models.m["decide"].seen[-1].get("last_action"))
    models.queue("decide", on("A2", "parcel_holder", "Was the customer home?"), WAIT)
    asyncio.run(play.reply("merchant", "no idea"))
    a2 = next(p for p in models.m["decide"].seen[-2]["points"] if p["id"] == "A2")
    print("A2:", a2)
    print("LAST:", models.m["decide"].seen[-1].get("last_action"))
    print("ASKED:", trace(play, "point_asked"))
    # Each person was asked once; the driver's one follow-up is refused anyway.
    assert a2["state"] == "unavailable"


def test_one_persons_dont_know_closes_a_point_others_could_answer(tmp_path):
    models = Models()
    play = opened(tmp_path, models, on("A2", "merchant", "Did the customer say why?"), WAIT)
    models.queue("write_memory", {"updates": [settle("A2", 3, "I don't know", "unavailable")]})
    models.queue("decide", on("A2", "parcel_holder", "Why did delivery fail?"), WAIT)
    asyncio.run(play.reply("merchant", "I don't know"))
    print("UPDATES:", trace(play, "point_update"))
    last = models.m["decide"].seen[-1]["last_action"]
    print("LAST:", last)
    assert last["code"] == "point_settled"

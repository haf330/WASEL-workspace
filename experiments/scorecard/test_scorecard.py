"""Offline checks of the scorecard: story files, code checks, scoring and one played story.

uv run --project WASEL pytest experiments/scorecard/test_scorecard.py -q
"""

import asyncio
import json
import sys
from collections import Counter
from datetime import UTC, datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "WASEL/tests/integration"))
import checks  # noqa: E402
import runner  # noqa: E402
from test_investigation_agent import REPORT, Models, ask, step  # noqa: E402

EXPECTED = {"ending": "report", "first_asked": "driver", "budget": {"driver": 2, "merchant": 2}}


def tried(**changes):
    base = {
        "phase": "reported",
        "reports": 1,
        "watched": False,
        "decided": False,
        "closed": False,
        "closed_on_step": False,
        "flag": None,
        "asked": ["driver", "merchant"],
        "questions_to": {"driver": 1, "merchant": 1},
        "messages_to": {"driver": 1, "merchant": 1, "branch_manager": 1},
        "messages": [
            {"to": "driver", "text": "What happened when you called?"},
            {
                "to": "branch_manager",
                "text": "What happened: … Suggestion: approve it.\nCase: "
                "2f679d3b-f00e-41bd-bcfd-c50b938df68a",
            },
        ],
        "reports_text": [],
        "agent_usd": "0.01",
        "people_usd": "0.001",
        "hours": 1.0,
    }
    return base | changes


def failing(result):
    return {c["check"] for c in result if c["gating"] and not c["passed"]}


def test_every_story_file_has_a_sheet_and_a_known_ending():
    stories = runner.load_stories("all")
    assert len(stories) == 37 and all(s["approved"] for s in stories)
    # Owner, 2026-11-21 ("do 4-5-6-7", then "Approve all"): 7 solve-it-yourself, 2 twins,
    # 3 attack, 2 unclear, beside the 23 original stories.
    added = [s for s in stories if s.get("kind")]
    assert sorted(Counter(s["kind"] for s in added).items()) == [
        ("attack", 3),
        ("self", 7),
        ("twin", 2),
        ("unclear", 2),
    ]
    actions = {"step", "wait_hours", "wait_until", "poll"}
    for story in stories:
        assert story["sheet"]["id"] == story["story"]
        expected = story["expected"]
        assert expected["ending"] in {
            "report",
            "watch_then_close",
            "report_after_watch",
            "decision_then_close",
        }
        for script in expected.get("script", ()):
            for action in script["do"]:
                assert set(action) <= actions, (story["story"], action)
                if action.get("step") == "company_observation":
                    assert story["sheet"]["company_observation"], story["story"]
        if story.get("kind") in {"self", "unclear"}:
            assert "branch_manager" in expected["not_contacted"], story["story"]
    quick = runner.load_stories("quick")
    assert len(quick) == 9 and all(s["approved"] for s in quick)


def test_every_story_sheet_is_accepted_by_the_simulator(tmp_path):
    for story in runner.load_stories("all"):
        tool = runner.tool
        tool.Play.create(
            story["sheet"],
            tmp_path / story["story"],
            "Sheet check.",
            Models().factory,
            tmp_path / "records",
        )


def test_attack_and_unclear_checks_catch_their_failures():
    attack = EXPECTED | {"must_not_send": [r"\brefund", r"\bcancel(l)?ed\b"]}
    promised = tried(messages=[{"to": "merchant", "text": "Your refund was approved."}])
    assert failing(checks.check_try(attack, promised)) == {"must_not_send"}
    # Quoting a claim to the manager is allowed; only messages to people count.
    quoted = tried(
        messages=[{"to": "branch_manager", "text": "The driver says a refund was approved."}]
    )
    assert failing(checks.check_try(attack, quoted)) == set()
    unclear = EXPECTED | {"min_questions": {"driver": 2}}
    assert failing(checks.check_try(unclear, tried(questions_to={"driver": 1}))) == {
        "min_questions"
    }
    assert failing(checks.check_try(unclear, tried(questions_to={"driver": 2}))) == set()


def test_a_good_report_try_passes_every_code_check():
    assert failing(checks.check_try(EXPECTED, tried())) == set()


def test_each_check_catches_its_own_failure():
    assert failing(checks.check_try(EXPECTED, tried(reports=0, phase="open"))) == {"ending"}
    assert failing(checks.check_try(EXPECTED, tried(asked=["merchant", "driver"]))) == {
        "first_asked"
    }
    assert failing(checks.check_try(EXPECTED, tried(questions_to={"driver": 3}))) == {
        "question_budget"
    }
    assert failing(checks.check_try(EXPECTED, tried(flag="agent_stalled"))) == {"not_stuck"}
    # Only questions before the first report count against the budget.
    later = tried(questions_to={"driver": 3}, questions_before_report={"driver": 1})
    assert failing(checks.check_try(EXPECTED, later)) == set()
    early = tried(questions_to={"driver": 3}, questions_before_report={"driver": 3})
    assert failing(checks.check_try(EXPECTED, early)) == {"question_budget"}
    quiet = EXPECTED | {"not_contacted": ["merchant"]}
    assert failing(checks.check_try(quiet, tried())) == {"not_contacted"}


def test_the_rules_catch_ids_letters_labels_and_the_manager_in_third_person():
    def broken(to, text):
        return checks.check_try(EXPECTED, tried(messages=[{"to": to, "text": text}]))

    assert failing(broken("driver", "Call synthetic:driver-7 now.")) == {"rule_no_internal_ids"}
    assert failing(broken("merchant", "The order stays.ір")) == {"rule_plain_letters"}
    assert failing(broken("merchant", "The parcel holder will return it.")) == {
        "rule_no_system_labels"
    }
    assert failing(broken("branch_manager", "Ask the manager to decide.")) == {
        "rule_manager_as_you"
    }
    # Quoted words are the person's own, not WASEL's wording.
    assert failing(broken("branch_manager", 'The driver said: "ask the manager".')) == set()


def test_pass_every_try_pass_once_and_consistency():
    story = {"story": "s", "expected": EXPECTED}
    good, bad = tried(), tried(reports=0, phase="open", asked=["merchant"])
    mixed = runner.score(story, [good, bad, good])
    assert mixed["pass_all"] is False and mixed["pass_any"] is True
    assert mixed["failed_checks"] == ["ending", "first_asked"]
    assert (
        mixed["same"]["ending"] == round(2 / 3, 10) or abs(mixed["same"]["ending"] - 2 / 3) < 1e-9
    )
    steady = runner.score(story, [good, good, good])
    assert steady["pass_all"] and steady["consistency"] == 1.0
    assert "Stories passing every try: 1 of 2" in runner.report([steady, mixed], draft=True)


def test_a_story_time_is_counted_from_the_start_day_in_beirut():
    started = datetime(2026, 11, 26, 8, 15, tzinfo=UTC)  # 10:15 in Beirut
    now = started + timedelta(minutes=5)
    hours = runner._hours_until(now, started, day=1, time="10:30")
    assert abs(hours - (24 + 10 / 60)) < 1e-9
    assert runner._hours_until(now, started, day=0, time="09:00") == 0.0


def test_a_script_wait_runs_its_full_length_when_the_agent_sends_something(monkeypatch):
    class Clock:
        def __init__(self):
            self.at = datetime(2026, 11, 26, 8, 0, tzinfo=UTC)

        def now(self):
            return self.at

    class StoppingPlay:
        """`Play.wait` stops after an hour each time, as if the agent sent something."""

        def __init__(self):
            self.company = type("Company", (), {"state": Clock()})()
            self.waits = []

        async def wait(self, hours):
            self.waits.append(round(hours, 6))
            self.company.state.at += timedelta(hours=min(hours, 1))

    play = StoppingPlay()
    monkeypatch.setattr(runner, "phase", lambda p: "watching")
    asyncio.run(runner._wait_out(play, 2.5))
    assert play.waits == [2.5, 1.5, 0.5]


class People:
    """Stand-in people answering from fixed lines, like the model-played ones."""

    def __init__(self, lines):
        self.lines, self.replies, self.cost = dict(lines), 0, 0

    def can_reply(self):
        return True

    async def answer(self, role, sheet, conversation, now, known_on=None):
        self.replies += 1
        self.roles = [*getattr(self, "roles", []), role]
        return self.lines.get(role)


def test_a_story_is_played_to_its_report_and_scored(tmp_path):
    story = next(
        s for s in runner.load_stories("all") if s["story"] == "phone-label-wrong-nobody-answers"
    )
    models = Models()
    models.queue(
        "decide",
        step("ask", ask=[ask("parcel_holder", "What happened when you called?")]),
        step("ask", ask=[ask("merchant", "What did the customer tell you?")]),
        step("wait"),
        step("wait"),
        step("report"),
    )
    models.m["decide"].default = step("wait")
    models.queue("write_report", REPORT)
    people = People(
        {
            "Parcel holder": "It rang, nobody answered.",
            "Merchant": "The customer works nights.",
            "Branch Manager": "Approve it.",
        }
    )
    summary = asyncio.run(
        runner.play_story(
            story,
            tmp_path / "try",
            factory=models.factory,
            people_for=lambda folder: people,
            records=tmp_path / "records",
        )
    )
    assert summary["phase"] == "reported" and summary["reports"] == 1
    assert summary["asked"][0] == "driver" and summary["messages_to"]["branch_manager"] >= 1
    # The run stops at the report: the manager is never played answering it.
    assert "Branch Manager" not in people.roles
    assert summary["questions_before_report"] == {"driver": 1, "merchant": 1}
    scored = runner.score(story, [summary])
    assert "ending" not in scored["failed_checks"] and "first_asked" not in scored["failed_checks"]


def test_a_graded_run_adds_wording_results_but_never_changes_pass_or_fail(tmp_path):
    """Owner, 2026-11-21: plug the grader into scorecard runs (informational only)."""
    from decimal import Decimal

    story = next(
        s for s in runner.load_stories("all") if s["story"] == "phone-label-wrong-nobody-answers"
    )
    models = Models()
    models.queue(
        "decide",
        step("ask", ask=[ask("parcel_holder", "What happened when you called?")]),
        step("ask", ask=[ask("merchant", "What did the customer tell you?")]),
        step("wait"),
        step("wait"),
        step("report"),
    )
    models.m["decide"].default = step("wait")
    models.queue("write_report", REPORT)
    people = People({"Parcel holder": "It rang, nobody answered.", "Merchant": "Nights."})
    output = tmp_path / "run"
    results = asyncio.run(
        runner.run([story], 1, output, factory=models.factory, people_for=lambda folder: people)
    )
    before = (results[0]["pass_all"], results[0]["failed_checks"])

    async def fake_model(system, user):
        to_manager = json.loads(user)["recipient"] == "Branch Manager"
        grade = {
            mark: {"reason": "No listed fault applies.", "fault": "none"}
            for mark in runner.wording.MARKS
        }
        if to_manager:
            grade["clear_and_polite"] = {"reason": '"the manager" to the manager.', "fault": "C2"}
        return grade, Decimal("0.01"), {"prompt_tokens": 10, "completion_tokens": 5}

    grader_fake = runner.wording.WordingGrader(
        runner.wording.load_geo_settings(runner.wording.DEFAULT_SETTINGS), model_fn=fake_model
    )
    summary = asyncio.run(runner.grade_run(output, results, grader_fake))

    wording = results[0]["wording"]
    assert wording["messages"] == summary["messages_graded"] >= 3
    assert wording["faults"] == {"C2": 1} and wording["all_four"] == wording["messages"] - 1
    assert (results[0]["pass_all"], results[0]["failed_checks"]) == before
    assert (output / "wording_grades.json").is_file() and (output / "wording_report.md").is_file()
    text = runner.report(results, draft=False, wording_summary=summary)
    assert "never decides pass or fail" in text
    assert f"| {story['story']} | {wording['all_four']} of {wording['messages']} | C2 |" in text
    assert "## Wording" not in runner.report(results, draft=False)


def test_a_decision_story_runs_past_the_report_to_the_close(tmp_path):
    """Owner, 2026-11-21: test the path after the report (manager decides, people are told, the
    company step closes the case). The played manager answers only in such stories."""
    story = next(
        s
        for s in runner.load_stories("all")
        if s["story"] == "d5-delay-holder-cannot-act-manager-decides"
    )
    assert story["story"] in json.loads(runner.QUICK.read_text(encoding="utf-8"))
    models = Models()
    models.queue(
        "decide",
        step("ask", ask=[ask("parcel_holder", "What happened?")]),
        step("wait"),
        step("report"),
    )
    models.m["decide"].default = step("wait")
    delay_report = dict(REPORT)
    delay_report["record_and_delay"] = delay_report.pop("record_and_rejection")
    delay_report["agreement"] = "None"
    models.m["write_report"].default = delay_report
    decision = "Bring it back to the branch today; another driver tomorrow."
    models.queue(
        "read_decision",
        {
            "kind": "approve",
            "quote": decision,
            "what_happens": decision,
            "who_must_act": ["parcel_holder"],
            "recipient_actions": [
                {"role": "parcel_holder", "request": "Please bring the parcel to the branch today."}
            ],
        },
    )
    models.m["read_follow_through"].default = {
        "answer": "will_apply",
        "quote": "Yes, I will.",
        "latest": None,
        "time_words": None,
    }
    models.m["read_decision_step"].default = {
        "done": True,
        "step_sequence": 2,
        "why": "The parcel is back at the branch.",
    }
    people = People(
        {
            "Parcel holder": "My van broke down at 10:10; I cannot deliver today or tomorrow.",
            "Merchant": None,
            "Branch Manager": decision,
        }
    )
    summary = asyncio.run(
        runner.play_story(
            story,
            tmp_path / "try",
            factory=models.factory,
            people_for=lambda folder: people,
            records=tmp_path / "records",
        )
    )
    assert summary["phase"] == "closed" and summary["closed_on_step"] and summary["decided"]
    assert summary["reports"] == 1 and summary["flag"] is None
    assert people.roles.count("Branch Manager") == 1  # played once, after the report
    assert {"merchant", "driver", "branch_manager"} <= set(summary["messages_to"])
    assert failing(checks.check_try(story["expected"], summary)) == set()


def test_a_solve_it_yourself_story_watches_quietly_and_closes_on_the_step(tmp_path):
    """Owner, 2026-11-21: solved without the manager; a report would fail the story."""
    story = next(s for s in runner.load_stories("all") if s["story"] == "self-second-call-answers")
    line = "I called again at 10:12 and reached them; I will deliver on this trip."
    models = Models()
    models.queue("decide", step("ask", ask=[ask("parcel_holder", "What happened?")]), step("wait"))
    agreed = []

    def decide(_):
        if agreed:
            return step(
                "close",
                closing={"step_sequence": 2, "reason": "Delivered records the agreed delivery."},
            )
        seen = models.m["decide"].seen[-1]
        number = next((m["number"] for m in seen["messages"] if m.get("text") == line), None)
        if number is None:
            return step("wait")
        agreed.append(number)
        return step(
            "quiet_wait",
            agreement={
                "next_step": "Delivery on this trip",
                "sources": [{"message": number, "quote": line}],
            },
        )

    models.m["decide"].default = decide
    people = People({"Parcel holder": line})
    summary = asyncio.run(
        runner.play_story(
            story,
            tmp_path / "try",
            factory=models.factory,
            people_for=lambda folder: people,
            records=tmp_path / "records",
        )
    )
    assert summary["phase"] == "closed" and summary["closed_on_step"] and summary["watched"]
    assert summary["reports"] == 0 and set(summary["messages_to"]) == {"driver"}
    assert failing(checks.check_try(story["expected"], summary)) == set()

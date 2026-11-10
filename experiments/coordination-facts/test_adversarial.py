"""Contract checks and explicit observations of unresolved semantics, all offline."""

import socket
import unittest
from dataclasses import replace
from unittest.mock import patch

from adversarial_fixtures import (
    ADVERSARIAL,
    a1,
    a3,
    a4,
    a5,
    a6,
    a7,
    a8,
    correction_attacks,
    replay_attacks,
)
from facts import (
    Assertion,
    Invalid,
    QuestionEvent,
    apply,
    evidence,
    reduce,
    replay,
    report,
)


def project(sheet):
    return replay(sheet.scope, sheet.inputs)


def ids(view, key="active_assertions"):
    return [a["id"] for a in view[key]]


class Adversarial(unittest.TestCase):
    def setUp(self):
        # Guard every adversarial check, including fixture construction and reports.
        for name in ("socket", "getaddrinfo", "create_connection"):
            guard = patch.object(
                socket, name, side_effect=AssertionError("network forbidden")
            )
            guard.start()
            self.addCleanup(guard.stop)

    def rejected(self, state, item, message):
        before = evidence(state)
        before_text = report(state)
        inputs = state.inputs
        with self.assertRaisesRegex(Invalid, message):
            reduce(state, item)
        self.assertIs(state.inputs, inputs)
        self.assertEqual(evidence(state), before)
        self.assertEqual(report(state), before_text)

    def test_a1_three_candidates_and_ambiguous_interpretation_remain_visible(self):
        state = project(a1())
        view = evidence(state)
        limit = next(
            f for f in view["facts"] if f["fact"]["predicate"] == "account.limit"
        )
        self.assertEqual(limit["active"], ["first", "second", "third", "ambiguous"])
        self.assertEqual(limit["history"], limit["active"])
        self.assertEqual(limit["relationship"], "unresolved")
        (correction,) = view["corrections"]
        self.assertEqual(correction["corrects"], ["first", "second", "third"])
        self.assertTrue(correction["ambiguous"])
        self.assertIn(
            "ambiguous ambiguous candidates (none superseded): first, second, third",
            report(state),
        )
        self.assertEqual(
            set(ids(view)),
            {"first", "second", "third", "count", "origin", "result", "ambiguous"},
        )

    def test_a2_clarification_targets_one_candidate_but_cannot_resolve_ambiguity_edge(
        self,
    ):
        s = a1(clarified=True)
        before = replay(s.scope, s.inputs[:-2])
        state = apply(before, s.inputs[-2:])
        view = evidence(state)
        self.assertEqual(
            set(ids(view)),
            {"second", "third", "count", "origin", "result", "ambiguous", "clarified"},
        )
        self.assertIn("first", ids(view, "assertion_history"))
        self.assertEqual(view["corrections"][-1]["corrects"], ["first"])
        self.assertTrue(view["corrections"][0]["ambiguous"])
        self.assertEqual(
            view["unresolved_differences"][0]["relationship"], "unresolved"
        )
        old = {a["id"]: a for a in evidence(before)["active_assertions"]}
        new = {a["id"]: a for a in view["active_assertions"]}
        for id in ("second", "third", "count", "origin", "result", "ambiguous"):
            self.assertEqual(new[id], old[id])
        self.assertIn("clarified supersedes: first", report(state))
        self.assertIn("My gate and van notes still stand.", report(state))

    def test_a2_alternative_encodings_do_not_faithfully_resolve_the_relationship(self):
        s = a1(clarified=True)
        before = replay(s.scope, s.inputs[:-1])  # Clarification source is accepted.
        clarification = s.inputs[-1]
        self.rejected(
            before,
            replace(clarification, corrects=("first", "ambiguous")),
            "multiple targets need ambiguity flag",
        )
        # This syntactically valid alternative replaces the ambiguous assertion's
        # value, not its candidate relationship. The corrected first note survives.
        alternative = reduce(before, replace(clarification, corrects=("ambiguous",)))
        self.assertEqual(
            set(ids(evidence(alternative))),
            {"first", "second", "third", "count", "origin", "result", "clarified"},
        )
        self.assertEqual(
            evidence(alternative)["unresolved_differences"][0]["relationship"],
            "unresolved",
        )
        # Marking both targets ambiguous is allowed but deliberately supersedes none.
        still_ambiguous = reduce(
            before,
            replace(clarification, corrects=("first", "ambiguous"), ambiguous=True),
        )
        self.assertEqual(len(ids(evidence(still_ambiguous))), 8)
        self.assertTrue(evidence(still_ambiguous)["corrections"][-1]["ambiguous"])

    def test_a3_correction_guards_with_valid_sources_reach_the_intended_rejection(self):
        s = a3()
        state = project(s)
        for name, item, message in correction_attacks(s):
            with self.subTest(name=name):
                self.rejected(state, item, message)
        view = evidence(state)
        self.assertEqual(
            set(ids(view)), {"customer-current", "called-current", "called-other-event"}
        )
        relay = next(
            a for a in view["active_assertions"] if a["id"] == "customer-current"
        )
        self.assertEqual(
            (relay["speaker"], relay["reported_speaker"]), ("merchant", "customer")
        )
        self.assertEqual(relay["corrects"], ["customer-first"])
        self.assertEqual(len(view["assertion_history"]), 5)
        self.assertTrue({"E1", "M3", "M4", "D3", "D4"}.issubset(ids(view, "sources")))

    def test_a4_compatible_paraphrases_are_unresolved_and_same_event_booleans_conflict(
        self,
    ):
        view = evidence(project(a4()))
        by_predicate = {f["fact"]["predicate"]: f for f in view["facts"]}
        text = by_predicate["attempt.phone.origin"]
        boolean = by_predicate["account.possession"]
        self.assertEqual(text["active"], ["saved", "address-book"])
        self.assertEqual(text["relationship"], "unresolved")
        self.assertEqual(text["differences"], [["saved", "address-book"]])
        self.assertEqual(boolean["active"], ["denial", "receipt"])
        self.assertEqual(boolean["relationship"], "conflicting")
        self.assertEqual(boolean["differences"], [["denial", "receipt"]])
        self.assertEqual(view["corrections"], [])

    def test_a5_exact_scope_groups_do_not_establish_overlap_or_separate_event_conflict(
        self,
    ):
        view = evidence(project(a5()))
        by_ids = {tuple(f["active"]): f for f in view["facts"]}
        self.assertEqual(len(by_ids), 9)
        for id in (
            "unknown-time",
            "known-time",
            "event-one",
            "event-two",
            "morning",
            "before-lunch",
            "unidentified",
            "identified",
        ):
            with self.subTest(id=id):
                self.assertEqual(by_ids[(id,)]["relationship"], "single")
                self.assertEqual(by_ids[(id,)]["differences"], [])
        unknown = by_ids[("unknown-event-no", "unknown-event-yes")]
        self.assertEqual(unknown["relationship"], "unresolved")
        self.assertIsNone(unknown["fact"]["event"])
        self.assertEqual(view["unresolved_differences"], [unknown])
        # Unknown time is scope uncertainty, not an explicit unknown assertion.
        self.assertEqual(view["missing_information"], [])
        self.assertTrue(all(f["coverage"] == "present" for f in view["facts"]))

    def test_a6_new_evidence_changes_knowledge_without_reopening_answered_unknown(self):
        early = project(a6(new_evidence=False))
        s = a6()
        late = apply(early, s.inputs[len(early.inputs) :])
        before, after = evidence(early), evidence(late)
        self.assertEqual(before["facts"][0]["coverage"], "unknown")
        self.assertEqual(after["facts"][0]["coverage"], "present")
        self.assertEqual(after["facts"][0]["active"], ["answer-unknown", "found"])
        self.assertEqual(after["facts"][0]["relationship"], "compatible")
        self.assertEqual(before["questions"], after["questions"])
        (question,) = after["questions"]
        self.assertEqual(question["status"], "answered")
        self.assertEqual(question["history"][-1]["answers"], ["answer-unknown"])
        self.assertEqual(after["missing_information"], [])
        answer = next(
            x for x in late.inputs if type(x) is QuestionEvent and x.id == "q2"
        )
        self.rejected(
            late,
            replace(answer, id="reopen", status="pending", answers=()),
            "invalid question transition",
        )

    def test_a7_late_answer_preserves_timeout_and_supplied_question_identity(self):
        early = project(a7(late=False))
        s = a7()
        late = apply(early, s.inputs[len(early.inputs) :])
        before, after = evidence(early), evidence(late)
        self.assertEqual(before["questions"][0]["status"], "timed_out")
        self.assertEqual(before["facts"][0]["coverage"], "unknown")
        (question,) = after["questions"]
        self.assertEqual(question["id"], "called")
        self.assertEqual(question["status"], "answered")
        self.assertTrue(question["timed_out"])
        self.assertEqual(question["history"][:-1], before["questions"][0]["history"])
        self.assertEqual(
            [x["status"] for x in question["history"]],
            ["eligible", "pending", "reminder", "timed_out", "answered"],
        )
        self.assertEqual(ids(after), ["called-late", "origin-late"])
        self.assertEqual(question["history"][-1]["answers"], ["called-late"])
        # Evidence/report are projections. They append no question or outbound act.
        inputs = late.inputs
        self.assertEqual(set(after), set(before))
        self.assertTrue(
            set(after).isdisjoint(
                {"report_action", "send", "report_ready", "next_question"}
            )
        )
        self.assertIn("historical timeout=True", report(late))
        self.assertIs(late.inputs, inputs)

    def test_a8_missing_source_cross_case_and_changed_content_replays_are_atomic(self):
        s = a8()
        state = project(s)
        for name, item, message in replay_attacks(s):
            with self.subTest(name=name):
                self.rejected(state, item, message)
        self.assertIs(apply(state, s.inputs), state)
        before = evidence(state)
        # A valid earlier batch item cannot leak into the caller's prior state.
        source = replace(next(x for x in state.inputs if x.id == "S2"), id="new-source")
        bad = replay_attacks(s)[0][1]
        with self.assertRaisesRegex(Invalid, "missing source"):
            apply(state, (source, bad))
        self.assertEqual(evidence(state), before)
        # If accepted separately, raw evidence survives a later failed assertion.
        with_source = reduce(state, source)
        self.rejected(with_source, bad, "missing source")
        self.assertIn("new-source", ids(evidence(with_source), "sources"))

    def test_all_adversarial_prefixes_replay_and_report_sources_are_exact(self):
        for name, factory in ADVERSARIAL.items():
            with self.subTest(name=name):
                sheet = factory()
                final = project(sheet)
                self.assertEqual(report(final), report(project(factory())))
                self.assertIs(apply(final, sheet.inputs), final)
                self.assertEqual(
                    replay(sheet.scope, sheet.inputs + sheet.inputs), final
                )
                for i in range(len(sheet.inputs) + 1):
                    prefix = replay(sheet.scope, sheet.inputs[:i])
                    self.assertEqual(apply(prefix, sheet.inputs[i:]), final)
                view = evidence(final)
                sources = {s["id"]: s for s in view["sources"]}
                for assertion in view["assertion_history"]:
                    binding = assertion["binding"]
                    source = sources[binding["source"]]
                    self.assertEqual(source["scope"], view["scope"])
                    self.assertEqual(source["actor"], assertion["speaker"])
                    self.assertEqual(
                        source["text"][binding["start"] : binding["end"]],
                        binding["excerpt"],
                    )
                    self.assertIn(assertion["id"] + ":", report(final))
                self.assertTrue(
                    all(
                        type(x) in (Assertion, QuestionEvent)
                        or x.kind in ("message", "question_event")
                        for x in final.inputs
                    )
                )


if __name__ == "__main__":
    unittest.main()

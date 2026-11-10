"""Offline mechanics checks; invented literal interpretations, not reasoning evaluation."""

import socket
import unittest
from dataclasses import replace
from unittest.mock import patch

from facts import (
    Assertion,
    Binding,
    Invalid,
    Scope,
    Source,
    State,
    apply,
    evidence,
    reduce,
    replay,
    report,
)
from fixtures import FIXTURES, w1, w2, w3, w4, w5


def project(sheet):
    return replay(sheet.scope, sheet.inputs)


def active(state):
    return {a["id"]: a for a in evidence(state)["active_assertions"]}


class Walkthroughs(unittest.TestCase):
    def test_w1_stored_and_called_stay_separate_and_new_call_has_own_event(self):
        state = project(w1())
        a = active(state)
        self.assertEqual(a["stored"]["value"], "PHONE-A")
        self.assertEqual(a["called"]["value"], "PHONE-B")
        self.assertEqual(a["called-new"]["value"], "PHONE-A")
        self.assertEqual(a["reason"]["value"], "Wrong Number")
        self.assertEqual(a["result"]["value"], "nobody answered")
        self.assertEqual(a["result-new"]["value"], "customer answered")
        self.assertEqual(a["customer-wants"]["speaker"], "D")
        self.assertEqual(a["customer-wants"]["reported_speaker"], "customer")
        self.assertNotEqual(
            a["result"]["fact"]["event"], a["result-new"]["fact"]["event"]
        )
        self.assertEqual(evidence(state)["unresolved_differences"], [])
        self.assertEqual(
            {f["predicate"] for f in evidence(state)["missing_information"]},
            {"account.possession", "account.limit"},
        )
        self.assertFalse(
            any("comparison" in x["fact"]["predicate"] for x in a.values())
        )

    def test_w2_partial_correction_keeps_history_origin_count_result_and_time(self):
        state = project(w2())
        a = active(state)
        self.assertNotIn("called", a)
        self.assertEqual(a["called-corrected"]["value"], "PHONE-A")
        self.assertEqual(a["called-corrected"]["corrects"], ["called"])
        self.assertEqual(a["origin"]["value"], "saved contacts")
        self.assertEqual(a["count"]["value"], 2)
        self.assertEqual(a["result"]["value"], "nobody answered")
        self.assertEqual(a["result"]["fact"]["time"], "before lunch")
        history = {a["id"]: a for a in evidence(state)["assertion_history"]}
        self.assertEqual(history["called"]["value"], "PHONE-B")
        self.assertEqual(a["customer-account"]["speaker"], "merchant")
        self.assertEqual(a["customer-account"]["reported_speaker"], "customer")
        self.assertEqual(evidence(state)["unresolved_differences"], [])
        self.assertEqual(evidence(state)["missing_information"][0]["event"], "now")

    def test_w3_assignment_loading_and_no_call_are_distinct(self):
        state = project(w3())
        a = active(state)
        self.assertEqual(a["holder"]["value"], "D")
        self.assertIs(a["loaded"]["value"], False)
        self.assertEqual(a["no-call"]["value"], "no call")
        self.assertIsNone(a["location"]["value"])
        self.assertEqual(evidence(state)["unresolved_differences"], [])
        question = evidence(state)["questions"][0]
        self.assertEqual(question["status"], "answered")
        self.assertFalse(question["timed_out"])
        self.assertTrue(
            any(
                x["predicate"] == "account.location"
                for x in evidence(state)["missing_information"]
            )
        )
        self.assertFalse(
            any(a["fact"]["predicate"] == "attempt.phone.called" for a in a.values())
        )

    def test_w4_same_receipt_event_keeps_both_accounts_without_winner(self):
        state = project(w4())
        a = active(state)
        self.assertIs(a["denial"]["value"], False)
        self.assertIs(a["handover"]["value"], True)
        (difference,) = evidence(state)["unresolved_differences"]
        self.assertEqual(difference["relationship"], "conflicting")
        self.assertEqual(difference["differences"], [["denial", "handover"]])
        self.assertEqual(evidence(state)["corrections"], [])

    def test_w5_pending_and_reminder_do_not_supply_facts(self):
        sheet = w5()
        stop = next(i for i, x in enumerate(sheet.inputs) if x.id == "called:q2")
        state = replay(sheet.scope, sheet.inputs[: stop + 1])
        q = next(q for q in evidence(state)["questions"] if q["id"] == "called")
        self.assertEqual(q["status"], "reminder")
        self.assertFalse(
            any(
                a["fact"]["predicate"] == "attempt.phone.called"
                for a in active(state).values()
            )
        )
        self.assertIn(
            "attempt.phone.called",
            {f["predicate"] for f in evidence(state)["missing_information"]},
        )

    def test_w5_timeout_leaves_answer_unknown_and_late_evidence_keeps_timeout(self):
        early = evidence(project(w5()))
        self.assertEqual(
            next(q for q in early["questions"] if q["id"] == "called")["status"],
            "timed_out",
        )
        late = evidence(project(w5(late=True)))
        called = next(q for q in late["questions"] if q["id"] == "called")
        self.assertEqual(called["status"], "answered")
        self.assertTrue(called["timed_out"])
        self.assertEqual(
            [e["status"] for e in called["history"]],
            ["eligible", "pending", "reminder", "timed_out", "answered"],
        )
        self.assertEqual(
            next(q for q in late["questions"] if q["id"] == "confirmation")["status"],
            "timed_out",
        )
        self.assertEqual(
            set(active(project(w5(late=True)))) - set(active(project(w5()))),
            {"called-late", "origin-late"},
        )
        self.assertIn(
            "account.possession", {f["predicate"] for f in late["missing_information"]}
        )
        self.assertFalse(
            any(
                a["fact"]["predicate"] == "attempt.result"
                for a in late["active_assertions"]
            )
        )

    def test_all_fixtures_deterministic_idempotent_and_offline(self):
        with (
            patch.object(
                socket, "socket", side_effect=AssertionError("network forbidden")
            ),
            patch.object(
                socket, "getaddrinfo", side_effect=AssertionError("DNS forbidden")
            ),
        ):
            for name, factory in FIXTURES.items():
                with self.subTest(name=name):
                    sheet = factory()
                    state = project(sheet)
                    self.assertEqual(report(state), report(project(factory())))
                    self.assertEqual(apply(state, sheet.inputs), state)
                    self.assertEqual(
                        replay(sheet.scope, sheet.inputs + sheet.inputs), state
                    )
                    for i in range(len(sheet.inputs) + 1):
                        prefix = replay(sheet.scope, sheet.inputs[:i])
                        self.assertEqual(apply(prefix, sheet.inputs[i:]), state)

    def test_every_report_assertion_resolves_to_exact_source_and_history(self):
        for factory in FIXTURES.values():
            view = evidence(project(factory()))
            sources = {s["id"]: s for s in view["sources"]}
            history = {a["id"]: a for a in view["assertion_history"]}
            for a in view["active_assertions"] + view["corrections"]:
                self.assertEqual(a, history[a["id"]])
                binding = a["binding"]
                source = sources[binding["source"]]
                if source["kind"] == "tool":
                    self.assertEqual(
                        dict(source["snapshot"])[binding["field"]], a["value"]
                    )
                else:
                    self.assertEqual(
                        source["text"][binding["start"] : binding["end"]],
                        binding["excerpt"],
                    )
            self.assertTrue(
                set(view).isdisjoint(
                    {"cause", "delivery_result", "manager_decision", "report_ready"}
                )
            )


class FocusedMechanics(unittest.TestCase):
    def setUp(self):
        self.sheet = w2()
        self.index = next(
            i for i, x in enumerate(self.sheet.inputs) if x.id == "called-corrected"
        )
        self.state = replay(self.sheet.scope, self.sheet.inputs[: self.index])
        self.correction = self.sheet.inputs[self.index]

    def rejected(self, item, state=None):
        state = self.state if state is None else state
        before = report(state)
        with self.assertRaises(Invalid):
            reduce(state, item)
        self.assertEqual(report(state), before)

    def test_missing_and_cross_scope_sources_and_targets(self):
        self.rejected(replace(self.correction, binding=Binding("missing", "A", 0, 1)))
        for field in ("merchant", "order", "case"):
            with self.subTest(field=field):
                scope = replace(self.sheet.scope, **{field: "OTHER"})
                self.rejected(replace(self.correction, scope=scope))
                self.rejected(
                    Source(
                        "foreign",
                        scope,
                        "message",
                        "D",
                        "2026-11-10T00:00:00+00:00",
                        "A",
                    )
                )
        self.rejected(replace(self.correction, corrects=("other-case:called",)))

    def test_malformed_values_offsets_and_source_field(self):
        for item in (
            replace(self.correction, value=7),
            replace(self.correction, value=""),
            replace(
                self.correction, fact=replace(self.correction.fact, predicate="cause")
            ),
            replace(self.correction, binding=Binding("S2", "wrong words", 0, 11)),
            replace(self.correction, binding=Binding("S2", "Correction", -1, 10)),
            replace(self.correction, binding=Binding("S2", "Correction", True, 10)),
            replace(
                self.correction, binding=Binding("S2", "Correction", 0, 10, "extra")
            ),
        ):
            with self.subTest(item=item):
                self.rejected(item)
        self.rejected(
            replace(
                self.correction,
                fact=replace(self.correction.fact, predicate="attempt.count"),
                value=True,
            )
        )
        tool_claim = self.sheet.inputs[1]
        state = replay(self.sheet.scope, self.sheet.inputs[:1])
        self.rejected(replace(tool_claim, value="PHONE-B"), state)
        self.rejected(
            replace(tool_claim, binding=Binding("stored:snapshot", field="absent")),
            state,
        )

    def test_id_collision_and_transactional_batch_failure(self):
        self.rejected(replace(self.correction, id="called"))
        before = report(self.state)
        with self.assertRaises(Invalid):
            apply(
                self.state, [self.correction, replace(self.correction, value="OTHER")]
            )
        self.assertEqual(report(self.state), before)

    def test_replay_rejects_boolean_integer_alias_and_invalid_counts(self):
        original = next(x for x in self.state.inputs if x.id == "count")
        one = replace(original, id="one-call", value=1)
        state = reduce(self.state, one)
        self.rejected(replace(one, value=True), state)
        for value in (0, -1, True):
            self.rejected(replace(original, id="invalid-count", value=value))

    def test_correction_cannot_change_person_predicate_event_time_or_record(self):
        for fact in (
            replace(self.correction.fact, event="attempt-2"),
            replace(self.correction.fact, subject="E"),
            replace(self.correction.fact, time="after lunch"),
            replace(self.correction.fact, predicate="attempt.phone.origin"),
        ):
            self.rejected(replace(self.correction, fact=fact))
        self.rejected(replace(self.correction, speaker="E"))
        self.rejected(replace(self.correction, reported_speaker="customer"))
        self.rejected(replace(self.correction, corrects=("stored",)))
        self.rejected(
            replace(self.correction, corrects=("called", "called"), ambiguous=True)
        )

    def test_ambiguous_correction_preserves_candidates_and_marks_interpretation_unresolved(
        self,
    ):
        ambiguous = replace(self.correction, ambiguous=True)
        state = reduce(self.state, ambiguous)
        self.assertIn("called", active(state))
        self.assertIn("called-corrected", active(state))
        self.assertEqual(
            evidence(state)["unresolved_differences"][0]["relationship"], "unresolved"
        )

    def test_multiple_possible_targets_are_preserved_and_unflagged_ambiguity_rejected(
        self,
    ):
        original = next(x for x in self.state.inputs if x.id == "called")
        duplicate = replace(original, id="other-account", value="PHONE-C", corrects=())
        state = reduce(self.state, duplicate)
        candidate = replace(self.correction, corrects=("called", "other-account"))
        self.rejected(candidate, state)
        state = reduce(state, replace(candidate, ambiguous=True))
        self.assertTrue(
            {"called", "other-account", "called-corrected"}.issubset(active(state))
        )

    def test_correction_chain_retains_all_versions_and_rejects_stale_target(self):
        state = reduce(self.state, self.correction)
        self.rejected(replace(self.correction, id="stale"), state)
        source = Source(
            "S3",
            state.scope,
            "message",
            "D",
            "2026-11-10T03:00:00+00:00",
            "Correction: PHONE-C.",
        )
        state = reduce(state, source)
        correction = replace(
            self.correction,
            id="third",
            value="PHONE-C",
            corrects=("called-corrected",),
            binding=Binding(source.id, source.text, 0, len(source.text)),
        )
        state = reduce(state, correction)
        self.assertEqual(active(state)["third"]["value"], "PHONE-C")
        self.assertNotIn("called-corrected", active(state))
        self.assertEqual(len(evidence(state)["corrections"]), 2)

    def test_event_time_and_predicate_separation(self):
        for change in (
            {"event": "another-handover"},
            {"time": "after outing O"},
            {"predicate": "account.loaded"},
        ):
            with self.subTest(change=change):
                sheet = w4()
                sheet.inputs = [
                    replace(x, fact=replace(x.fact, **change))
                    if isinstance(x, Assertion) and x.id == "handover"
                    else x
                    for x in sheet.inputs
                ]
                self.assertEqual(evidence(project(sheet))["unresolved_differences"], [])

    def test_unknown_event_differences_remain_unresolved_not_conflicting(self):
        sheet = w4()
        sheet.inputs = [
            replace(x, fact=replace(x.fact, event=None))
            if isinstance(x, Assertion) and x.fact.predicate == "account.possession"
            else x
            for x in sheet.inputs
        ]
        self.assertEqual(
            evidence(project(sheet))["unresolved_differences"][0]["relationship"],
            "unresolved",
        )

    def test_questions_cannot_invent_answers_or_reopen_answered_question(self):
        sheet = w3()
        index = next(i for i, x in enumerate(sheet.inputs) if x.id == "q2")
        state = replay(sheet.scope, sheet.inputs[:index])
        answer = sheet.inputs[index]
        for bad in (
            replace(answer, answers=()),
            replace(answer, answers=("absent",)),
            replace(answer, answers=("no-call",)),
            replace(answer, recipient="E"),
            replace(answer, dependencies=("other-case-question",)),
        ):
            self.rejected(bad, state)
        state = reduce(state, answer)
        self.rejected(replace(answer, id="reopen", status="pending", answers=()), state)

    def test_malformed_sources_and_blank_scopes_are_rejected(self):
        source = Source(
            "bad",
            self.state.scope,
            "message",
            "D",
            "2026-11-10T00:00:00+00:00",
            "literal",
        )
        for bad in (
            replace(source, received_at="yesterday"),
            replace(source, received_at="2026-11-10T00:00:00"),
            replace(source, text=""),
            replace(source, kind="model"),
            replace(source, snapshot=(("extra", "value"),)),
            replace(source, kind="tool", text="", snapshot=(("a", 1), ("a", 2))),
        ):
            self.rejected(bad)
        with self.assertRaises(Invalid):
            reduce(State(Scope("", "order", "case")), source)

    def test_unequal_free_text_is_unresolved_and_equal_values_are_compatible(self):
        original = next(x for x in self.state.inputs if x.id == "origin")
        for value, expected in (
            ("saved contacts", "compatible"),
            ("old phone address book", "unresolved"),
        ):
            state = reduce(
                self.state, replace(original, id="another-origin", value=value)
            )
            view = next(
                v
                for v in evidence(state)["facts"]
                if v["fact"]["predicate"] == "attempt.phone.origin"
            )
            self.assertEqual(view["relationship"], expected)
            self.assertEqual(view["active"], ["origin", "another-origin"])

    def test_detached_evidence_cannot_mutate_prior_state(self):
        before = report(self.state)
        view = evidence(self.state)
        view["sources"][0]["snapshot"][0][1] = "changed"
        view["active_assertions"][0]["value"] = "changed"
        view["facts"].clear()
        self.assertEqual(report(self.state), before)

    def test_wait_events_require_deadline_and_cannot_supply_an_answer(self):
        sheet = w5()
        index = next(i for i, x in enumerate(sheet.inputs) if x.id == "called:q3")
        state = replay(sheet.scope, sheet.inputs[:index])
        timeout = sheet.inputs[index]
        self.rejected(replace(timeout, deadline_ref=None), state)
        self.rejected(replace(timeout, answers=("stored",)), state)
        self.rejected(
            replace(timeout, binding=Binding("absent", "timeout", 0, 7)), state
        )

    def test_unknown_values_and_blocked_questions_do_not_manufacture_positive_facts(
        self,
    ):
        state = project(w5(late=True))
        view = evidence(state)
        self.assertEqual(
            {f["predicate"] for f in view["missing_information"]},
            {"account.details_confirmed", "account.possession", "attempt.result"},
        )
        self.assertTrue(all(x["value"] is not None for x in view["active_assertions"]))
        self.assertEqual(
            next(q for q in view["questions"] if q["id"] == "call-result")["status"],
            "blocked",
        )


if __name__ == "__main__":
    unittest.main()

"""Run with: python -m unittest discover -s experiments/stage4-delay-spec -v"""

import unittest
from datetime import datetime, timedelta, timezone

from reference import BEIRUT, Limits, ReplayState, Step, Timeline, route, scan

UTC = timezone.utc


def t(day=1, hour=0, minute=0, second=0):
    return datetime(2026, 1, day, hour, minute, second, tzinfo=UTC)


def timeline(*steps, registration=t(), delivery="B", order="INVENTED-1"):
    return Timeline(order, steps, registration, "reg-1" if registration else None, delivery)


LIMITS = {"A": Limits(96, 48), "B": Limits(72, 72), "C": Limits(60, 24)}


class DelayOracleTests(unittest.TestCase):
    def test_first_and_every_later_delay_with_duplicate_feed_and_poll(self):
        a = Step(1, "s1", "Delay", t(), "A")
        b = Step(2, "s2", "Delay", t(2), "B")
        source = timeline(a, a, b)
        found = scan(source, t(2), LIMITS)
        self.assertEqual([c.kind for c in found.candidates], ["delay", "delay"])
        actions, saved = route(found, ReplayState())
        self.assertEqual([a.kind for a in actions], ["open", "wake"])
        self.assertEqual(len({a.trigger_key for a in actions}), 2)
        repeated, restored = route(scan(source, t(2), LIMITS, seen=frozenset(saved.seen)), saved)
        self.assertEqual(repeated, ())
        self.assertEqual(restored, saved)

    def test_late_uses_first_registration_and_delivery_branch_at_boundary(self):
        source = timeline(Step(1, "s1", "In Warehouse", t(), "A"))
        before = scan(source, t(3, 23, 59, 59), LIMITS)
        at = scan(source, t(4), LIMITS)
        self.assertEqual([c for c in before.candidates if c.kind == "late"], [])
        self.assertEqual([(c.kind, c.due_at) for c in at.candidates if c.kind == "late"],
                         [("late", t(4))])

    def test_no_action_resets_on_each_step_and_current_branch_limit(self):
        first = Step(1, "s1", "In Warehouse", t(), "A")
        transfer = Step(2, "s2", "On Route", t(2), "C")
        self.assertEqual(scan(timeline(first), t(2, 23), LIMITS).candidates, ())
        found = scan(timeline(first, transfer), t(3), LIMITS)
        self.assertEqual([(c.kind, c.due_at) for c in found.candidates],
                         [("no_action", t(3))])

    def test_open_case_wakes_then_closed_case_opens_new(self):
        first = Step(1, "s1", "Delay", t(), "A")
        second = Step(2, "s2", "Delay", t(2), "A")
        actions, state = route(scan(timeline(first), t(), LIMITS), ReplayState())
        self.assertEqual(actions[0].case_id, "case-1")
        actions, state = route(scan(timeline(first, second), t(2), LIMITS,
                                    seen=frozenset(state.seen)), state)
        self.assertEqual([(a.kind, a.case_id) for a in actions], [("wake", "case-1")])
        state.open_case = None  # explicit external closure, never inferred by scanner
        third = Step(3, "s3", "Delay", t(3), "A")
        actions, state = route(scan(timeline(first, second, third), t(3), LIMITS,
                                    seen=frozenset(state.seen)), state)
        self.assertEqual([(a.kind, a.case_id) for a in actions], [("open", "case-2")])

    def test_missing_registration_or_delivery_skips_late_but_keeps_no_action(self):
        step = Step(1, "s1", "On Route", t(), "B")
        for registration, delivery in ((None, "B"), (t(), None)):
            with self.subTest(registration=registration, delivery=delivery):
                found = scan(timeline(step, registration=registration, delivery=delivery),
                             t(4), LIMITS)
                self.assertEqual([c.kind for c in found.candidates], ["no_action"])
                self.assertIn("late_skipped_missing_registration_or_delivery_branch", found.issues)

    def test_bad_or_conflicting_company_time_fails_closed(self):
        first = Step(1, "s1", "Delay", t(), "B")
        cases = (
            (timeline(first, Step(2, "s2", "Delay", None, "B")), "missing_step_time"),
            (timeline(first, Step(2, "s2", "Delay", t() - timedelta(seconds=1), "B")),
             "non_monotone_step_time"),
            (timeline(first, Step(1, "s1", "Delivered", t(), "B")),
             "conflicting_duplicate_step"),
            (timeline(first, Step(2, "s2", "Delay", datetime(2026, 1, 2), "B")),
             "invalid_step_identity_or_time"),
        )
        for source, issue in cases:
            with self.subTest(issue=issue):
                found = scan(source, t(4), LIMITS)
                self.assertEqual(found.candidates, ())
                self.assertIn(issue, found.issues)
        future = scan(timeline(first, registration=t(5)), t(4), LIMITS)
        self.assertIn("inconsistent_registration_time", future.issues)
        self.assertEqual([c.kind for c in future.candidates], ["delay", "no_action"])

    def test_no_action_rearm_is_explicitly_unresolved(self):
        first = Step(1, "s1", "On Route", t(), "C")
        key = scan(timeline(first), t(2), LIMITS).candidates[0].key
        second = Step(2, "s2", "On Route", t(2), "C")
        found = scan(timeline(first, second), t(3), LIMITS, seen=frozenset({key}))
        self.assertEqual(found.candidates[0].disposition, "needs_rearm_decision")
        self.assertEqual(route(found, ReplayState({key}))[0], ())

    def test_transfer_changes_current_limit_without_changing_delivery_limit(self):
        first = Step(1, "s1", "In Warehouse", t(), "A")
        moved = Step(2, "s2", "On Route", t(2), "C")
        source = timeline(first, moved, delivery="B")
        found = scan(source, t(4), LIMITS)
        self.assertEqual({c.kind: c.due_at for c in found.candidates},
                         {"late": t(4), "no_action": t(3)})

    def test_missing_current_branch_skips_only_no_action(self):
        source = timeline(Step(1, "s1", "On Route", t(), None))
        found = scan(source, t(4), LIMITS)
        self.assertEqual([c.kind for c in found.candidates], ["late"])
        self.assertIn("no_action_skipped_missing_current_branch", found.issues)

    def test_unconfigured_branch_uses_accepted_72_hour_defaults(self):
        source = timeline(Step(1, "s1", "On Route", t(), "UNCONFIGURED"),
                          delivery="UNCONFIGURED")
        self.assertEqual(scan(source, t(3, 23, 59, 59), {}).candidates, ())
        found = scan(source, t(4), {})
        self.assertEqual({c.kind for c in found.candidates}, {"late", "no_action"})

    def test_quiet_window_and_spring_and_fall_dst(self):
        for due, next_day in (
            (datetime(2026, 3, 28, 19, 30, tzinfo=UTC),
             datetime(2026, 3, 29, 6, tzinfo=UTC)),
            (datetime(2026, 10, 24, 18, 30, tzinfo=UTC),
             datetime(2026, 10, 25, 7, tzinfo=UTC)),
        ):
            with self.subTest(due=due):
                self.assertEqual(due.astimezone(BEIRUT).hour, 21)
                self.assertEqual(next_day.astimezone(BEIRUT).hour, 9)
                registration = due - timedelta(hours=72)
                source = Timeline("INVENTED-DST", (Step(1, "s1", "On Route", registration, "B"),),
                                  registration, "reg-1", "B")
                found = scan(source, due, LIMITS)
                self.assertEqual({c.disposition for c in found.candidates}, {"defer_next_day"})
                self.assertEqual(route(found, ReplayState())[0], ())
                released = scan(source, next_day, LIMITS, release_next_day=True)
                self.assertEqual({c.disposition for c in released.candidates}, {"ready"})
                self.assertEqual(len(route(released, ReplayState())[0]), 2)
        # Endpoints: 21:00 defers; 08:00 is outside the quiet window.
        for local_hour, expected in ((21, "defer_next_day"), (8, "ready")):
            local = datetime(2026, 1, 4, local_hour, tzinfo=BEIRUT)
            due = local.astimezone(UTC)
            registration = due - timedelta(hours=72)
            source = Timeline("INVENTED-EDGE", (Step(1, "s1", "On Route", registration, "B"),),
                              registration, "reg-1", "B")
            self.assertEqual(scan(source, due, LIMITS).candidates[0].disposition, expected)


if __name__ == "__main__":
    unittest.main()

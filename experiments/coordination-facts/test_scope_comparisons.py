"""Approved D3 mechanics over unchanged A5 and locally constructed inputs."""

import json
import socket
import unittest
from dataclasses import replace
from itertools import combinations
from unittest.mock import patch

from adversarial_fixtures import a5
from facts import (
    Assertion,
    Binding,
    Fact,
    Invalid,
    Scope,
    Source,
    State,
    apply,
    evidence,
    plain,
    reduce,
    replay,
    report,
    scope_comparisons,
)

HEADER = "SCOPE COMPARISONS — OVERLAP UNDETERMINED"
SCOPE = Scope("M", "O", "C")


def account(id, fact=None, value=True, speaker="D", relay=None, corrects=()):
    text = "قبل: " + id + " — literal account."
    source = Source(
        id + ":source", SCOPE, "message", speaker, "2026-11-12T10:00:00+00:00", text
    )
    assertion = Assertion(
        id,
        SCOPE,
        fact or Fact("account.possession", "D", None),
        value,
        speaker,
        Binding(source.id, text[5:], 5, len(text)),
        relay,
        corrects,
    )
    return source, assertion


class ScopeComparisons(unittest.TestCase):
    def setUp(self):
        for name in ("socket", "getaddrinfo", "create_connection"):
            guard = patch.object(
                socket, name, side_effect=AssertionError("offline only")
            )
            guard.start()
            self.addCleanup(guard.stop)

    def test_a5_all_pairs_and_unchanged_exact_views(self):
        sheet = a5()
        state = replay(sheet.scope, sheet.inputs)
        view = evidence(state)
        ids = [a["id"] for a in view["active_assertions"]]
        notices = view["scope_comparisons"]
        self.assertEqual(len(ids), 10)
        self.assertEqual(
            [n["assertions"] for n in notices], [list(p) for p in combinations(ids, 2)]
        )
        self.assertEqual(len(notices), 45)
        values = {a["id"]: a["value"] for a in view["active_assertions"]}
        self.assertEqual(
            sum(values[a] != values[b] for a, b in (n["assertions"] for n in notices)),
            25,
        )
        self.assertEqual(
            sum(values[a] == values[b] for a, b in (n["assertions"] for n in notices)),
            20,
        )
        self.assertTrue(all(n["overlap"] == "undetermined" for n in notices))
        self.assertEqual(len(view["facts"]), 9)
        self.assertEqual(sum(v["relationship"] == "single" for v in view["facts"]), 8)
        self.assertTrue(all(v["coverage"] == "present" for v in view["facts"]))
        (unresolved,) = view["unresolved_differences"]
        self.assertEqual(unresolved["relationship"], "unresolved")
        self.assertEqual(
            unresolved["active"], ["unknown-event-no", "unknown-event-yes"]
        )
        self.assertEqual(unresolved["differences"], [unresolved["active"]])
        self.assertEqual(view["missing_information"], [])
        self.assertEqual(view["questions"], [])
        self.assertEqual(view["corrections"], [])
        self.assertEqual(view["assertion_history"], view["active_assertions"])
        self.assertEqual(view["active_assertions"][-1]["fact"]["event"], "handover-K")

    def test_a5_five_benchmarks_exact_content_and_sources(self):
        sheet = a5()
        state = replay(sheet.scope, sheet.inputs)
        view = evidence(state)
        pairs = {tuple(n["assertions"]): n for n in view["scope_comparisons"]}
        for pair, reasons, equal in (
            (("unknown-time", "known-time"), ["missing_time"], False),
            (("event-one", "event-two"), ["different_event_labels"], False),
            (("morning", "before-lunch"), ["different_time_labels"], False),
            (
                ("unknown-event-no", "unknown-event-yes"),
                ["missing_event", "missing_time"],
                True,
            ),
            (("unidentified", "identified"), ["missing_event"], False),
        ):
            self.assertEqual(
                pairs[pair],
                {
                    "scope": plain(sheet.scope),
                    "predicate": "account.possession",
                    "subject": "D",
                    "holder_step": None,
                    "assertions": list(pair),
                    "overlap": "undetermined",
                    "reasons": reasons,
                    "fact_keys_equal": equal,
                },
            )
        sources = {s["id"]: s for s in view["sources"]}
        history = {a["id"]: a for a in view["assertion_history"]}
        section = report(state).split(HEADER + "\n")[1].splitlines()
        self.assertEqual(len(section), 45 * 3)
        for i, notice in enumerate(view["scope_comparisons"]):
            self.assertEqual(json.loads(section[i * 3]), notice)
            for offset, id in enumerate(notice["assertions"], 1):
                a = history[id]
                binding = a["binding"]
                source = sources[binding["source"]]
                self.assertEqual(binding["source"], id + ":source")
                self.assertEqual(source["actor"], a["speaker"])
                self.assertEqual(
                    source["text"][binding["start"] : binding["end"]],
                    binding["excerpt"],
                )
                self.assertEqual(
                    binding,
                    {
                        "source": id + ":source",
                        "excerpt": source["text"],
                        "start": 0,
                        "end": len(source["text"]),
                        "field": None,
                    },
                )
                line = section[i * 3 + offset]
                self.assertTrue(line.startswith(id + ": "))
                self.assertIn("source=" + binding["source"], line)
                self.assertIn(f"offsets=0:{len(source['text'])}", line)
                self.assertIn(json.dumps(binding["excerpt"]), line)
                self.assertIn(json.dumps(a["fact"], sort_keys=True), line)
                self.assertIn("speaker=D", line)

    def test_reason_order_missing_labels_and_unknown_values_are_independent(self):
        cases = (
            (
                Fact("account.possession", "D", None, None),
                Fact("account.possession", "D", "E", "T"),
                ["missing_event", "missing_time"],
            ),
            (
                Fact("account.possession", "D", "E", None),
                Fact("account.possession", "D", "F", "T"),
                ["missing_time", "different_event_labels"],
            ),
            (
                Fact("account.possession", "D", None, "T"),
                Fact("account.possession", "D", "F", "U"),
                ["missing_event", "different_time_labels"],
            ),
            (
                Fact("account.possession", "D", "E", "T"),
                Fact("account.possession", "D", "F", "U"),
                ["different_event_labels", "different_time_labels"],
            ),
        )
        for left, right, reasons in cases:
            with self.subTest(reasons=reasons):
                state = replay(SCOPE, account("z", left, None) + account("a", right))
                (notice,) = scope_comparisons(state)
                self.assertEqual(notice["assertions"], ["z", "a"])
                self.assertEqual(notice["reasons"], reasons)
                self.assertEqual(evidence(state)["missing_information"], [plain(left)])
        state = replay(SCOPE, account("a", value=None) + account("b", value=True))
        self.assertTrue(scope_comparisons(state)[0]["fact_keys_equal"])
        self.assertEqual(evidence(state)["missing_information"], [])
        self.assertEqual(evidence(state)["facts"][0]["relationship"], "compatible")

    def test_excluded_boundaries_and_fully_identified_keys(self):
        base = Fact("account.possession", "D", "E", "T")
        for other in (
            replace(base, predicate="account.loaded"),
            replace(base, subject="E"),
            replace(base, holder_step="1"),
            base,
        ):
            state = replay(SCOPE, account("a", base) + account("b", other, False))
            self.assertEqual(scope_comparisons(state), [])
            self.assertNotIn(HEADER, report(state))
        for step in (None, "2"):
            state = replay(
                SCOPE,
                account("a", replace(base, holder_step="1"))
                + account("b", replace(base, event=None, holder_step=step)),
            )
            self.assertEqual(scope_comparisons(state), [])
        for field in ("merchant", "order", "case"):
            state = replay(SCOPE, account("a"))
            foreign = replace(SCOPE, **{field: "foreign"})
            with self.assertRaises(Invalid):
                reduce(state, replace(account("a")[1], scope=foreign))
            self.assertEqual(scope_comparisons(state), [])

    def test_separate_speakers_relays_and_tool_field_bindings(self):
        state = replay(
            SCOPE,
            account("a", speaker="merchant", relay="customer")
            + account("b", speaker="E", relay="D"),
        )
        view = evidence(state)
        self.assertEqual(scope_comparisons(state)[0]["assertions"], ["a", "b"])
        self.assertEqual(
            [(a["speaker"], a["reported_speaker"]) for a in view["active_assertions"]],
            [("merchant", "customer"), ("E", "D")],
        )
        text = report(state).split(HEADER)[1]
        self.assertIn(
            "speaker=merchant; reported speaker=customer; source=a:source", text
        )
        self.assertIn("speaker=E; reported speaker=D; source=b:source", text)
        inputs = []
        for id, event in (("t1", "E"), ("t2", "F")):
            source = Source(
                id + ":source",
                SCOPE,
                "tool",
                "record",
                "2026-11-12T10:00:00+00:00",
                snapshot=(("reason", "No Answer"),),
            )
            inputs.extend(
                (
                    source,
                    Assertion(
                        id,
                        SCOPE,
                        Fact("record.reason", "order", event),
                        "No Answer",
                        "record",
                        Binding(source.id, field="reason"),
                    ),
                )
            )
        state = replay(SCOPE, inputs)
        text = report(state).split(HEADER)[1]
        for id in ("t1", "t2"):
            self.assertIn(f"source={id}:source field=reason", text)
        self.assertEqual(
            scope_comparisons(state)[0]["reasons"],
            ["missing_time", "different_event_labels"],
        )

    def test_detached_projection_and_evidence(self):
        sheet = a5()
        state = replay(sheet.scope, sheet.inputs)
        expected = evidence(state)
        detached = evidence(state)
        detached["scope_comparisons"][0]["scope"]["case"] = "changed"
        detached["scope_comparisons"][0]["assertions"].clear()
        detached["scope_comparisons"][0]["reasons"].clear()
        detached["active_assertions"][0]["binding"]["excerpt"] = "changed"
        direct = scope_comparisons(state)
        direct[0]["reasons"].append("invented")
        self.assertEqual(evidence(state), expected)
        self.assertEqual(scope_comparisons(state), expected["scope_comparisons"])

    def test_prefix_replay_and_valid_supersession_recompute_active_pairs(self):
        inputs = account("old") + account("other", speaker="E")
        before = replay(SCOPE, inputs)
        correction = account("new", corrects=("old",))
        state = apply(before, correction)
        self.assertEqual(scope_comparisons(before)[0]["assertions"], ["old", "other"])
        self.assertEqual(scope_comparisons(state)[0]["assertions"], ["other", "new"])
        self.assertIn("old", [a["id"] for a in evidence(state)["assertion_history"]])
        self.assertIn("old:source", report(state).split(HEADER)[0])
        self.assertNotIn("old:source", report(state).split(HEADER)[1])
        self.assertIs(reduce(state, inputs[1]), state)
        self.assertEqual(apply(state, inputs + correction), state)
        for end in range(len(state.inputs) + 1):
            prefix = replay(SCOPE, state.inputs[:end])
            self.assertEqual(
                evidence(apply(prefix, state.inputs[end:])), evidence(state)
            )
            self.assertEqual(
                scope_comparisons(prefix), evidence(prefix)["scope_comparisons"]
            )
        sheet = a5()
        for end in range(len(sheet.inputs) + 1):
            prefix = replay(sheet.scope, sheet.inputs[:end])
            count = sum(type(x) is Assertion for x in prefix.inputs)
            self.assertEqual(len(scope_comparisons(prefix)), count * (count - 1) // 2)
            self.assertEqual(
                evidence(apply(prefix, sheet.inputs[:end])), evidence(prefix)
            )

    def test_rejections_preserve_state_projection_and_raw_sources(self):
        state = replay(SCOPE, account("old") + account("other"))
        raw, correction = account("new", corrects=("old",))
        state = reduce(state, raw)
        bad = (
            replace(correction, binding=Binding("absent", "x", 0, 1)),
            replace(correction, binding=replace(correction.binding, excerpt="wrong")),
            replace(correction, speaker="E"),
            replace(correction, reported_speaker="customer"),
            replace(correction, fact=replace(correction.fact, event="other")),
            replace(correction, corrects=(raw.id,)),
            replace(correction, corrects=("absent",)),
            replace(correction, value=1),
            replace(state.inputs[1], value=False),
            replace(state.inputs[0], text="changed"),
            replace(raw, id="old"),
        )
        for item in bad:
            before = evidence(state), report(state), state.inputs
            with self.subTest(item=item), self.assertRaises(Invalid):
                reduce(state, item)
            self.assertEqual((evidence(state), report(state), state.inputs), before)
        with self.assertRaises(Invalid):
            apply(state, account("prefix") + (bad[0],))
        self.assertIn(raw, state.inputs)
        corrected = reduce(state, correction)
        stale_source, stale = account("stale", corrects=("old",))
        corrected = reduce(corrected, stale_source)
        before = evidence(corrected)
        with self.assertRaisesRegex(Invalid, "already superseded"):
            reduce(corrected, stale)
        self.assertEqual(evidence(corrected), before)

    def test_empty_report_retains_literal_original_text(self):
        self.assertEqual(
            report(State(SCOPE)),
            'EXPERIMENTAL REPORT EVIDENCE\n{"case": "C", "merchant": "M", "order": "O"}\n'
            "ACTIVE ASSERTIONS\nCORRECTIONS AND RETAINED HISTORY\nUNRESOLVED DIFFERENCES\n"
            "MISSING INFORMATION (only supplied fact/question slots)\n"
            "QUESTION PROGRESS (independent of knowledge)",
        )

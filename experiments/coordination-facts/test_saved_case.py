"""R058 evidence outcomes over human-supplied mappings; no extraction evaluation."""

import json
import socket
import unittest
from pathlib import Path
from unittest.mock import patch

from facts import Assertion, Source, apply, evidence, replay, report
from saved_case import PREFIXES, SCOPE, TRANSCRIPT, TURNS, case


class SavedCase(unittest.TestCase):
    def setUp(self):
        for name in ("socket", "getaddrinfo", "create_connection"):
            guard = patch.object(
                socket, name, side_effect=AssertionError("offline only")
            )
            guard.start()
            self.addCleanup(guard.stop)
        self.inputs = case()

    def view(self, prefix):
        return evidence(replay(SCOPE, self.inputs[: PREFIXES[prefix]]))

    def test_literal_sources_offsets_and_no_synthetic_person_accounts(self):
        path = (
            Path(__file__).resolve().parents[1]
            / "coordination-runs"
            / "runs"
            / TRANSCRIPT
        )
        saved = json.loads(path.read_text(encoding="utf-8"))["transcript"]
        sources = {x.id: x for x in self.inputs if isinstance(x, Source)}
        self.assertEqual(len(sources), 11)
        for index, received, actor, text in TURNS:
            self.assertEqual(
                saved[index],
                {
                    "at": received,
                    "who": {
                        "holder": "Parcel holder said",
                        "merchant": "Merchant said",
                    }[actor],
                    "text": text,
                },
            )
        for item in self.inputs:
            if isinstance(item, Assertion):
                source = sources[item.binding.source]
                self.assertEqual(
                    source.text[item.binding.start : item.binding.end],
                    item.binding.excerpt,
                )
                self.assertEqual(item.speaker, source.actor)
        merchant = [s for s in sources.values() if s.actor == "merchant"]
        self.assertEqual([s.text for s in merchant], ["what happened ?"])
        self.assertFalse(
            any(
                isinstance(a, Assertion) and a.speaker == "merchant"
                for a in self.inputs
            )
        )

    def test_correction_replaces_only_call_kind_retaining_other_accounts(self):
        before = self.view("before-correction")
        after = self.view("corrected")
        self.assertIn("called", [a["id"] for a in before["active_assertions"]])
        active = {a["id"]: a for a in after["active_assertions"]}
        self.assertNotIn("called", active)
        self.assertEqual(active["not-called"]["value"], "no call")
        self.assertEqual(active["not-called"]["corrects"], ["called"])
        self.assertEqual([a["id"] for a in after["corrections"]], ["not-called"])
        history = {a["id"]: a for a in after["assertion_history"]}
        self.assertEqual(history["called"]["value"], "call")
        self.assertEqual(history["called"]["fact"], active["not-called"]["fact"])
        self.assertEqual(active["outcome-call"]["value"], "no answer")
        self.assertEqual(before["scope_comparisons"], after["scope_comparisons"])
        text = report(replay(SCOPE, self.inputs[: PREFIXES["corrected"]]))
        self.assertIn("not-called supersedes: called", text)
        self.assertIn("called: ", text.split("CORRECTIONS AND RETAINED HISTORY")[1])

    def test_scope_gaps_relay_and_hedges_do_not_become_truth_or_conflict(self):
        initial = self.view("initial")
        self.assertEqual(
            initial["scope_comparisons"][0]["assertions"],
            ["outcome-short", "outcome-route"],
        )
        final = self.view("final")
        active = {a["id"]: a for a in final["active_assertions"]}
        self.assertEqual(len(active), 8)
        self.assertEqual(len(final["facts"]), 6)
        self.assertEqual(
            [n["assertions"] for n in final["scope_comparisons"]],
            [
                ["outcome-short", "outcome-route"],
                ["outcome-short", "outcome-call"],
                ["outcome-route", "outcome-call"],
                ["location-belief", "location-scan"],
                ["location-belief", "location-relay"],
                ["location-scan", "location-relay"],
            ],
        )
        self.assertTrue(
            all(
                n["reasons"] == ["missing_event", "missing_time"]
                and n["overlap"] == "undetermined"
                for n in final["scope_comparisons"]
            )
        )
        self.assertEqual(
            active["outcome-route"]["fact"]["time"], "while i was in route"
        )
        relay = active["location-relay"]
        self.assertEqual(
            (relay["speaker"], relay["reported_speaker"]),
            ("holder", "branch staff (unnamed)"),
        )
        self.assertEqual(relay["fact"]["time"], "now")
        self.assertIsNone(relay["fact"]["event"])
        self.assertTrue(active["location-belief"]["value"].startswith("i think"))
        self.assertEqual(
            [f["active"] for f in final["unresolved_differences"]],
            [["location-belief", "location-scan"]],
        )
        self.assertEqual(
            final["unresolved_differences"][0]["relationship"], "unresolved"
        )
        self.assertEqual(
            final["missing_information"], []
        )  # No unsupplied slots discovered.
        self.assertEqual(final["questions"], [])
        self.assertIn(
            "reported speaker=branch staff (unnamed)",
            report(replay(SCOPE, self.inputs)),
        )

    def test_every_prefix_replay_and_named_report_with_network_blocked(self):
        self.assertEqual(PREFIXES["final"], len(self.inputs))
        for i in range(len(self.inputs) + 1):
            prefix = self.inputs[:i]
            state = replay(SCOPE, prefix)
            self.assertEqual(apply(state, prefix), state)
        for name, end in PREFIXES.items():
            with self.subTest(prefix=name):
                state = replay(SCOPE, self.inputs[:end])
                text = report(state)
                self.assertTrue(text.startswith("EXPERIMENTAL REPORT EVIDENCE"))
                self.assertIn("SCOPE COMPARISONS — OVERLAP UNDETERMINED", text)


if __name__ == "__main__":
    unittest.main()

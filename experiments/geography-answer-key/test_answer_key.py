"""Offline checks of the answer-key validator; synthetic reference only."""

import copy
import json
import tempfile
import unittest
from pathlib import Path

from answer_key import load_cases, reference_errors, render_sheet, schema_errors


def key(**expected):
    return {
        "review_status": "draft",
        "cases": [
            {
                "reference": "t-1",
                "original_address": "Test Town, main street",
                "expected": expected
                or {"status": "resolved", "areas": ["Test Town"], "route": "T01"},
                "must_not": ["Other Town"],
                "confidence": "high",
                "rationale": "Town named.",
                "review": "pending",
            }
        ],
    }


class AnswerKeyTests(unittest.TestCase):
    def test_shipped_key_passes_schema(self):
        shipped = load_cases()
        self.assertEqual(schema_errors(shipped), [])
        self.assertEqual(len(shipped["cases"]), 50)

    def test_resolved_needs_route_and_unresolved_has_no_route(self):
        self.assertTrue(schema_errors(key(status="resolved", areas=["Test Town"])))
        self.assertTrue(schema_errors(key(status="unresolved", route="T01")))
        self.assertEqual(
            schema_errors(key(status="unresolved", partial_ok=["Test Town"])), []
        )

    def test_area_cannot_be_accepted_and_forbidden(self):
        bad = key()
        bad["cases"][0]["must_not"] = ["Test Town"]
        self.assertTrue(schema_errors(bad))

    def test_reference_check_finds_unknown_labels_and_wrong_routes(self):
        reference = {
            "assignments": [
                {"area": "Test Town", "service": "normal", "route_id": "T02"},
                {"area": "Other Town", "service": "normal", "route_id": "T03"},
            ]
        }
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "reference.json"
            path.write_text(json.dumps(reference), encoding="utf-8")
            errors = reference_errors(key(), path)
            self.assertEqual(len(errors), 1)
            self.assertIn("not T01", errors[0])
            unknown = copy.deepcopy(key())
            unknown["cases"][0]["must_not"] = ["Missing Town"]
            self.assertIn("unknown company area", reference_errors(unknown, path)[-1])

    def test_sheet_lists_every_case(self):
        shipped = load_cases()
        sheet = render_sheet(shipped)
        for case in shipped["cases"]:
            self.assertIn(f"### {case['reference']} ", sheet)


if __name__ == "__main__":
    unittest.main()

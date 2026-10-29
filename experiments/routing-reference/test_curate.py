"""Sanitized algorithm checks; no company data or LLM accuracy claims."""

import unittest

from curate import curate


def row(
    number, route, *, area="Test area", share="1", warning="", branch="test-branch"
):
    return {
        "source_row": number,
        "A": branch,
        "B": "Test branch",
        "C": route,
        "D": "Test route",
        "F": "Test context",
        "G": area,
        "J": share,
        "P": warning,
    }


class CurationTests(unittest.TestCase):
    def test_warning_on_one_assignment_excludes_the_whole_area(self):
        data, audit = curate(
            [
                row(2, "T02", warning="Review position"),
                row(3, "T03"),
                row(4, "T04", share="Bulky and heavy only"),
                row(5, "T05", area="Other test area"),
            ],
            "test-hash",
        )
        self.assertEqual(
            [item["area"] for item in data["assignments"]], ["Other test area"]
        )
        self.assertEqual(len(audit["excluded"]), 3)
        self.assertFalse(data["coverage_complete"])

    def test_numeric_minimum_keeps_the_bulky_assignment_separate(self):
        data, audit = curate(
            [
                row(2, "T10"),
                row(3, "T2"),
                row(4, "T1", share="Bulky and heavy only", branch="bulky-branch"),
            ],
            "test-hash",
        )
        self.assertEqual(
            {(r["service"], r["route_id"]) for r in data["assignments"]},
            {("normal", "T2"), ("bulky", "T1")},
        )
        self.assertEqual(audit["route_overrides"][0]["discarded_routes"], ["T10"])
        self.assertEqual(
            next(
                r["source_row"] for r in data["assignments"] if r["service"] == "normal"
            ),
            3,
        )

    def test_same_service_cross_branch_conflict_is_not_silently_ranked(self):
        with self.assertRaisesRegex(ValueError, "cross-warehouse"):
            curate([row(2, "T1"), row(3, "T2", branch="different-branch")], "test-hash")

    def test_route_families_are_not_silently_compared(self):
        with self.assertRaisesRegex(ValueError, "Different route families"):
            curate([row(2, "T1"), row(3, "Z2")], "test-hash")


if __name__ == "__main__":
    unittest.main()

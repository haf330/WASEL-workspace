"""Offline checks of the held-out set and its checker; no reference file needed."""

import copy
import unittest

from answer_key import load_cases, schema_errors
from heldout_check import CASES, heldout_sheet, overlap_errors


class HeldoutTests(unittest.TestCase):
    def setUp(self):
        self.heldout = load_cases(CASES)
        self.development = load_cases()

    def test_shipped_set_passes_schema_and_size(self):
        self.assertEqual(schema_errors(self.heldout), [])
        self.assertTrue(30 <= len(self.heldout["cases"]) <= 50)

    def test_shipped_set_shares_nothing_with_cases_json(self):
        self.assertEqual(overlap_errors(self.heldout, self.development), [])

    def test_overlap_is_caught(self):
        copied = copy.deepcopy(self.heldout)
        source = self.development["cases"][0]
        copied["cases"][0]["original_address"] = "  " + source["original_address"].upper()
        copied["cases"][1]["reference"] = source["reference"]
        errors = overlap_errors(copied, self.development)
        self.assertEqual(len(errors), 2)

    def test_sheet_names_the_heldout_file_and_lists_every_case(self):
        sheet = heldout_sheet(self.heldout)
        self.assertIn("heldout_cases.json", sheet)
        self.assertNotIn("`cases.json` by", sheet)
        for case in self.heldout["cases"]:
            self.assertIn(f"### {case['reference']} ", sheet)


if __name__ == "__main__":
    unittest.main()

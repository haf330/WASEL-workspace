import hashlib
import io
import json
import sqlite3
import tempfile
import unittest
from contextlib import closing, redirect_stderr, redirect_stdout
from pathlib import Path

from compare import main, repeat_questions


def message(who, text):
    return {"who": who, "text": text}


def attempt(passed, transcript=()):
    return {
        "passed": passed,
        "checks": [{"check": "ending", "passed": passed}],
        "summary": {
            "questions_to": {"driver": 2, "merchant": 1},
            "agent_usd": "0.01",
            "people_usd": "0.002",
            "transcript": transcript,
        },
    }


class CompareTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def write_run(self, name, stories):
        folder = self.root / name
        folder.mkdir()
        (folder / "results.json").write_text(json.dumps(stories), encoding="utf-8")
        return folder

    def compare(self, *runs):
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(main(runs, run_root=self.root), 0)
        return output.getvalue()

    def test_scores_cost_checks_and_changed_story_files(self):
        before = self.write_run(
            "before",
            [
                {
                    "story": "shared",
                    "tries": [attempt(False), attempt(True)],
                    "tries_passed": 2,
                },
                {"story": "only-before", "tries": [attempt(False)]},
            ],
        )
        self.write_run(
            "after",
            [
                {
                    "story": "shared",
                    "tries": [attempt(True), attempt(True)],
                    "story_sha256": "b" * 64,
                },
            ],
        )
        snapshot = before / "shared" / "story.json"
        snapshot.parent.mkdir()
        snapshot.write_bytes(b'{"story":"shared"}\n')
        output = self.compare(str(before), "after")
        self.assertIn("haf330's runs are excluded", output)
        self.assertIn("before | 1/3 passed | USD 0.036000", output)
        self.assertIn("after | 2/2 passed | USD 0.024000", output)
        self.assertIn("1/2 passed | coin-flip", output)
        self.assertIn("2/2 passed | stable pass", output)
        self.assertIn("0/1 passed | stable fail", output)
        self.assertIn("after | story absent", output)
        self.assertIn(
            "questions driver 2, merchant 1 | USD 0.012000 | failed checks ending",
            output,
        )
        self.assertIn("shared [STORY FILE HASH DIFFERS]", output)
        self.assertIn(hashlib.sha256(snapshot.read_bytes()).hexdigest(), output)

    def test_matching_hash_prefix_and_missing_hash(self):
        for name, digest in (
            ("first", "a" * 16),
            ("second", "a" * 64),
            ("third", None),
        ):
            self.write_run(
                name,
                [{"story": "shared", "tries": [attempt(True)], "story_sha256": digest}],
            )
        self.assertIn("story file hash agrees", self.compare("first", "second"))
        output = self.compare("first", "second", "third")
        self.assertIn("story file hash unverified", output)
        self.assertIn("third | hash unavailable", output)

    def test_reasks_follow_the_person_and_quote_each_reply(self):
        rows = [
            message("To Driver", "What is the floor?"),
            message("Driver said", "I haven’t checked with the customer yet."),
            message("To Merchant", "Did the customer say the floor?"),
            message("Merchant said", "OK, the third floor."),
            message("To Driver", "Could you check the floor now?"),
            message("Driver said", "I don't know."),
            message("To Driver", "I will check the address."),
            message("To Driver", "Please confirm the floor."),
            message("Driver said", " OK! "),
            message("To Driver", "Which floor?"),
            message("Driver said", "I don't know."),
            message("Driver said", "The third floor."),
            message("To Driver", "Can you go upstairs now?"),
        ]
        self.assertEqual(
            list(repeat_questions(rows)),
            [
                (
                    "Driver",
                    "What is the floor?",
                    "I haven’t checked with the customer yet.",
                    "Could you check the floor now?",
                ),
                (
                    "Driver",
                    "Could you check the floor now?",
                    "I don't know.",
                    "Please confirm the floor.",
                ),
                ("Driver", "Please confirm the floor.", " OK! ", "Which floor?"),
            ],
        )
        self.write_run("first", [{"story": "shared", "tries": [attempt(True, rows)]}])
        self.write_run("second", [{"story": "shared", "tries": [attempt(False)]}])
        output = self.compare("first", "second")
        self.assertEqual(output.count("Re-ask to Driver"), 3)
        self.assertIn('Question "What is the floor?"', output)
        self.assertIn('Reply "I haven’t checked with the customer yet."', output)
        self.assertIn('Asked again "Could you check the floor now?"', output)

    def test_stopped_run_counts_saved_observations_without_scoring(self):
        folder = self.root / "stopped" / "shared" / "try-3"
        folder.mkdir(parents=True)
        path = folder / "application.sqlite3"
        with closing(sqlite3.connect(path)) as db, db:
            db.executescript("""
                CREATE TABLE coordination_trace (payload TEXT);
                CREATE TABLE coordination_messages (
                    sequence INTEGER PRIMARY KEY, direction TEXT, thread_id TEXT, state TEXT, payload TEXT
                );
                CREATE TABLE coordination_participants (thread_id TEXT, payload TEXT);
            """)
            for kind, data in (
                ("open_asked", {"to": "parcel_holder"}),
                ("open_asked", {"to": "parcel_holder"}),
                ("wake_finished", {"reported_cost_usd": "0.014"}),
            ):
                db.execute(
                    "INSERT INTO coordination_trace VALUES (?)",
                    (json.dumps({"kind": kind, "data": data}),),
                )
            db.execute(
                "INSERT INTO coordination_participants VALUES (?, ?)",
                ("thread", '{"role":"parcel_holder"}'),
            )
            for direction, state, payload in (
                ("outbound", "sent", {"request": {"text": "Which floor?"}}),
                ("inbound", None, {"text": "ok"}),
                ("outbound", "sent", {"request": {"text": "What is the floor?"}}),
            ):
                db.execute(
                    "INSERT INTO coordination_messages (direction, thread_id, state, payload) VALUES (?, ?, ?, ?)",
                    (direction, "thread", state, json.dumps(payload)),
                )
        self.write_run("finished", [{"story": "shared", "tries": [attempt(False)]}])
        original = path.read_bytes()
        output = self.compare("stopped", "finished")
        self.assertIn(
            "stopped | 0/0 passed | 1 unscored | USD 0.014000 recorded (partial) | results.json missing",
            output,
        )
        self.assertIn(
            "try-3 | questions driver 2 | USD 0.014000 recorded (partial) | failed checks unavailable",
            output,
        )
        self.assertIn('Reply "ok"', output)
        self.assertIn("finished | 0/1 passed", output)
        self.assertEqual(path.read_bytes(), original)
        self.assertEqual(list(folder.iterdir()), [path])

    def test_input_scope_and_distinct_folders(self):
        first = self.write_run("first", [])
        for args, expected in (
            (["first"], "at least two distinct"),
            (["first", str(first)], "at least two distinct"),
            (["first", str(self.root.parent)], "directly under"),
        ):
            with self.subTest(args=args), redirect_stderr(io.StringIO()) as errors:
                with self.assertRaises(SystemExit) as stopped:
                    main(args, run_root=self.root)
                self.assertEqual(stopped.exception.code, 2)
                self.assertIn(expected, errors.getvalue())


if __name__ == "__main__":
    unittest.main()

"""Compare saved WASEL scorecard runs using only their local files."""

import argparse
import hashlib
import json
import re
import sqlite3
import sys
from collections import Counter
from contextlib import closing
from decimal import Decimal
from itertools import combinations
from pathlib import Path

RUN_ROOT = Path(__file__).resolve().parents[3] / "WASEL" / "data" / "evaluation"
NON_ANSWER = re.compile(
    r"\bi (?:haven't checked|have not checked|don't know|do not know)\b"
)
BARE_OK = re.compile(r"ok[.!…]*")
REQUEST = re.compile(
    r"(?:^|[.!]\s+)(?:please\s+)?(?:check|confirm|tell me|let me know|find out|ask)\b",
    re.IGNORECASE,
)
ROLES = {"parcel_holder": "driver"}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), parse_float=Decimal)


def saved_file(folder, name):
    """Keep reads inside the run folder, including when it contains links."""
    path = folder / name
    if not path.resolve().is_relative_to(folder):
        raise ValueError(f"Path leaves the saved run folder: {path}")
    return path


def story_hash(folder, story):
    digest = story.get("story_sha256") or story.get("story_hash")
    if digest:
        if re.fullmatch(r"[0-9a-f]{16,64}", digest, flags=re.IGNORECASE) is None:
            raise ValueError(
                f"Invalid story SHA-256 in {folder.name}: {story['story']}"
            )
        return digest.lower()
    snapshot = saved_file(folder, Path(story["story"]) / "story.json")
    if snapshot.is_file():
        return hashlib.sha256(snapshot.read_bytes()).hexdigest()
    return None


def load_run(folder):
    results = saved_file(folder, "results.json")
    finished = results.is_file()
    if finished:
        stories = read_json(results)
        if not isinstance(stories, list):
            raise ValueError(f"Expected a list of stories in {results}")
    else:
        stories = []
        for story_dir in sorted(folder.iterdir()):
            if not story_dir.is_dir():
                continue
            saved_file(folder, story_dir.name)
            tried = []
            for attempt in sorted(story_dir.glob("try-*")):
                if match := re.fullmatch(r"try-([1-9]\d*)", attempt.name):
                    db = saved_file(
                        folder, attempt.relative_to(folder) / "application.sqlite3"
                    )
                    if db.is_file():
                        tried.append(recover_try(folder, db, int(match[1])))
            if tried:
                tried.sort(key=lambda attempt: attempt["number"])
                stories.append({"story": story_dir.name, "tries": tried})
        if not stories:
            raise ValueError(
                f"{folder}: results.json and saved per-try databases are missing"
            )
    by_name = {}
    for story in stories:
        name = story["story"]
        if not isinstance(name, str) or not name or name in by_name:
            raise ValueError(f"Invalid or duplicate story name in {folder}: {name!r}")
        by_name[name] = story | {"digest": story_hash(folder, story)}
    return by_name, finished


def read_database(path):
    return closing(
        sqlite3.connect(path.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)
    )


def recover_try(folder, db_path, number):
    """Read what the stopped runner saved before it could emit its verdicts."""
    with read_database(db_path) as db:
        trace = [
            json.loads(row[0])
            for row in db.execute("SELECT payload FROM coordination_trace")
        ]
        messages = db.execute(
            """SELECT m.direction, m.thread_id, m.payload, p.payload
               FROM coordination_messages AS m
               JOIN (SELECT thread_id, MIN(payload) AS payload FROM coordination_participants
                     GROUP BY thread_id) AS p USING (thread_id)
               WHERE m.direction = 'inbound' OR m.state = 'sent'
               ORDER BY m.sequence"""
        ).fetchall()
    transcript = []
    for direction, thread, raw, participant in messages:
        message = json.loads(raw)
        role = json.loads(participant)["role"]
        person = ROLES.get(role, role)
        if direction == "inbound":
            who, text = f"{person} said", message["text"]
        else:
            who, text = f"To {person}", message["request"]["text"]
        transcript.append({"who": who, "text": text, "person_id": thread})
    asks = [event["data"]["to"] for event in trace if event["kind"] == "open_asked"]
    wakes = [event["data"] for event in trace if event["kind"] == "wake_finished"]
    agent_usd = (
        sum(Decimal(wake["reported_cost_usd"]) for wake in wakes) if wakes else None
    )
    return {
        "number": number,
        "summary": {
            "questions_to": Counter(ROLES.get(role, role) for role in asks),
            "transcript": transcript,
            "agent_usd": agent_usd,
            "people_usd": saved_people_cost(folder, db_path),
        },
    }


def saved_people_cost(folder, db_path):
    path = saved_file(folder, db_path.with_name("spans.sqlite3").relative_to(folder))
    if not path.is_file():
        return None
    with read_database(path) as db:
        prices = []
        for (attributes,) in db.execute(
            """SELECT child.attributes FROM spans AS child
               JOIN spans AS parent ON child.parent_id = parent.span_id
               WHERE child.name = 'model_try' AND parent.name = 'model_call:played_person'"""
        ):
            price = json.loads(attributes).get("wasel.cost_usd")
            if price is not None:
                prices.append(Decimal(str(price)))
    return sum(prices) if prices else None


def repeat_questions(transcript):
    """Yield the previous ask, qualifying reply, and next ask to the same contact."""
    questions = {}
    replies = {}
    for message in transcript:
        who, text = message["who"], message["text"]
        if who.startswith("To "):
            person = who.removeprefix("To ")
            key = message.get("person_id", person.casefold())
            body = text.removeprefix("SIMULATED - no real delivery\n").strip()
            # Question text may follow an order header or a short acknowledgement.
            if (
                "?" in body
                or "؟" in body
                or any(REQUEST.search(line) for line in body.splitlines())
            ):
                if key in replies:
                    yield person, questions[key], replies.pop(key), text
                questions[key] = text
        elif who.endswith(" said"):
            person = who.removesuffix(" said")
            key = message.get("person_id", person.casefold())
            body = " ".join(text.casefold().replace("’", "'").split())
            if key in questions and (
                NON_ANSWER.search(body) or BARE_OK.fullmatch(body)
            ):
                replies[key] = text
            else:
                replies.pop(key, None)


def score(tries):
    verdicts = [
        attempt.get("passed")
        for attempt in tries
        if type(attempt.get("passed")) is bool
    ]
    return sum(verdicts), len(verdicts)


def classify(passed, scored):
    if not scored:
        return "unscored"
    if passed == scored:
        return "stable pass"
    return "coin-flip" if passed else "stable fail"


def hash_status(stories):
    digests = [story["digest"] for story in stories if story and story["digest"]]
    if any(
        not (a.startswith(b) or b.startswith(a)) for a, b in combinations(digests, 2)
    ):
        return "STORY FILE HASH DIFFERS"
    if len(digests) >= 2 and len(digests) == sum(
        story is not None for story in stories
    ):
        return "story file hash agrees"
    return "story file hash unverified"


def cost(tries):
    parts = []
    complete = True
    for field in ("agent_usd", "people_usd"):
        values = [attempt["summary"].get(field) for attempt in tries]
        known = [Decimal(str(value)) for value in values if value is not None]
        parts.extend(known)
        complete &= len(known) == len(values)
    if not parts:
        return "USD unavailable"
    recorded = "" if complete else " recorded (partial)"
    return f"USD {sum(parts):.6f}{recorded}"


def report_story(story):
    tries = story["tries"]
    passed, scored = score(tries)
    missing = len(tries) - scored
    unscored = f" | {missing} unscored" if missing else ""
    print(
        f"{passed}/{scored} passed | {classify(passed, scored)}{unscored} | {cost(tries)}"
    )
    for index, attempt in enumerate(tries, start=1):
        index = attempt.get("number", index)
        summary = attempt["summary"]
        checks = attempt.get("checks")
        failed = (
            ", ".join(check["check"] for check in checks if check["passed"] is False)
            or "none"
            if checks is not None
            else "unavailable"
        )
        counts = summary.get("questions_to")
        questions = ", ".join(
            f"{person} {count}" for person, count in sorted((counts or {}).items())
        )
        questions = questions or ("unavailable" if counts is None else "none")
        print(
            f"    try-{index} | questions {questions} | {cost([attempt])} | failed checks {failed}"
        )
        transcript = summary.get("transcript")
        if transcript is None:
            print("      Repeat check unavailable (no transcript)")
            continue
        for person, first, reply, again in repeat_questions(transcript):
            print(f"      Re-ask to {person} after a non-answer")
            for label, text in (
                ("Question", first),
                ("Reply", reply),
                ("Asked again", again),
            ):
                quoted = json.dumps(text, ensure_ascii=False)
                print(f"        {label} {quoted}")


def report(runs):
    print("Local saved scorecard runs only. haf330's runs are excluded.")
    print("Pass rates use saved verdicts. Re-asks are candidates for review.")
    print()
    for name, stories, finished in runs:
        tries = [attempt for story in stories.values() for attempt in story["tries"]]
        passed, scored = score(tries)
        missing = len(tries) - scored
        unscored = f" | {missing} unscored" if missing else ""
        stopped = " | results.json missing" if not finished else ""
        print(f"{name} | {passed}/{scored} passed{unscored} | {cost(tries)}{stopped}")
    for name in sorted({name for _, stories, _ in runs for name in stories}):
        stories = [stories.get(name) for _, stories, _ in runs]
        print(f"\n{name} [{hash_status(stories)}]")
        for (run, _, _), story in zip(runs, stories):
            if story is None:
                print(f"  {run} | story absent")
                continue
            print(f"  {run} | hash {story['digest'] or 'unavailable'} | ", end="")
            report_story(story)


def main(argv=None, run_root=RUN_ROOT):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "runs", nargs="+", help="run names or paths under WASEL/data/evaluation"
    )
    args = parser.parse_args(argv)
    root = run_root.resolve()
    folders = []
    try:
        for arg in args.runs:
            path = Path(arg)
            folder = (root / path if path == Path(path.name) else path).resolve()
            if folder.parent != root or not folder.is_dir():
                raise ValueError(
                    f"{arg}: expected a saved run folder directly under {root}"
                )
            folders.append(folder)
        if len(set(folders)) != len(folders) or len(folders) < 2:
            raise ValueError("Choose at least two distinct saved run folders")
        runs = [(folder.name, *load_run(folder)) for folder in folders]
        report(runs)
    except (
        OSError,
        ValueError,
        TypeError,
        KeyError,
        ArithmeticError,
        sqlite3.Error,
    ) as error:
        parser.exit(2, f"compare: {error}\n")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")
    raise SystemExit(main())

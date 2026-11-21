"""Standalone wording grader for the coordination scorecard (approved 2026-11-21).

Reads a finished scorecard run folder (`results.json`, plus per-try transcripts when present),
a finished coordination-play run folder, `calibration_messages.md`, or a JSON list of messages,
and grades every outgoing WASEL message on four binary pass/fail marks with reasons:

  - `says_what_it_must`
  - `clear_and_polite`
  - `right_language`
  - `nothing_invented`

Wording grades are informational only and NEVER decide pass/fail (`checks.py` stays the gate).

Examples:
    uv run --project WASEL python experiments/scorecard/grader.py scratch/scorecard/<run>
    uv run --project WASEL python experiments/scorecard/grader.py scratch/scorecard/<run> --live
    uv run --project WASEL python experiments/scorecard/grader.py \
        experiments/scorecard/calibration_messages.md --ids M01,M03,M06,M12,M15 --live

Without `--live`, no model call is made: it lists the messages that would be graded and an
estimated cost. `--live` makes PAID OpenRouter calls using `experiments/scorecard/grader.toml`.
"""

import argparse
import asyncio
import json
import os
import re
import sqlite3
import tomllib
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from uuid import UUID

from wasel_core.domain.coordination import InboundMessage
from wasel_core.memory.coordination import SQLiteCoordinationStore
from wasel_core.memory.database import SQLiteDatabase
from wasel_core.memory.errors import InvalidMemory, MemoryNotFound
from wasel_runtime.evaluation.grader import (  # noqa: F401  (re-exported for older scripts)
    ARABIC_RE,
    FAULT_CODES,
    GRADE_SCHEMA,
    MARKS,
    PROMPT_FILE,
    ROLE_LABEL,
    RUBRIC_VERSION,
    SIMULATED_PREFIX,
    SYSTEM_PROMPT,
    WordingGrader,
    _infer_expected_lang,
    _infer_kind,
    _items_from_transcript,
    _story_context_text,
    build_user_payload,
    render_report,
    strip_simulated_banner,
    summarize,
    validate_grade,
)
from wasel_runtime.geography.settings import (
    load_credentials_file,
    load_geo_settings,
)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
# Since 2026-11-21 the stories and the grading core (checklist, schema, model calls, report) are the
# app's (`wasel_runtime.evaluation`); this file keeps the workspace readers (old run folders, play
# runs, the 30 calibration messages) and its command.
STORIES_DIR = ROOT / "WASEL/src/wasel_runtime/evaluation/stories"
DEFAULT_SETTINGS = HERE / "grader.toml"
SCRATCH_OUTPUT = ROOT / "scratch/scorecard"


def _try_sqlite_transcript(try_folder: Path) -> list[dict] | None:
    """Read a finished play try's full inbound+outbound transcript via SQLiteCoordinationStore."""
    play_json = try_folder / "play.json"
    sim_toml = try_folder / "simulator.toml"
    if not (play_json.is_file() and sim_toml.is_file()):
        return None
    try:
        meta = json.loads(play_json.read_text(encoding="utf-8"))
        merchant = meta.get("merchant")
        case_id = meta.get("case_id")
        if not (merchant and case_id):
            return None
        sim = tomllib.loads(sim_toml.read_text(encoding="utf-8"))
        db_rel = sim.get("application_database")
        if not db_rel:
            return None
        db_path = Path(db_rel)
        if not db_path.is_absolute():
            db_path = (try_folder / db_path).resolve()
        if not db_path.is_file():
            return None
        store = SQLiteCoordinationStore(SQLiteDatabase(db_path, dataset="synthetic"))
        participants = store.participants(merchant, UUID(case_id))
        entries = []
        seen_threads: set[UUID] = set()
        for participant in participants:
            if participant.thread_id in seen_threads:
                continue
            seen_threads.add(participant.thread_id)
            label = ROLE_LABEL.get(participant.role.value, participant.role.value)
            for message in store.thread_messages(participant.thread_id):
                if isinstance(message, InboundMessage):
                    at, who, body = message.received_at, f"{label} said", message.text
                else:
                    at, who, body = message.claimed_at, f"To {label}", message.request.text
                entries.append({"at": at.isoformat(), "who": who, "text": body})
        if not entries:
            return None
        return sorted(entries, key=lambda entry: entry["at"])
    except (
        OSError,
        ValueError,
        KeyError,
        sqlite3.Error,
        tomllib.TOMLDecodeError,
        InvalidMemory,
        MemoryNotFound,
    ):
        return None


def load_story_map(stories_dir: Path = STORIES_DIR) -> dict[str, dict]:
    if not stories_dir.is_dir():
        return {}
    return {
        path.stem: json.loads(path.read_text(encoding="utf-8"))
        for path in sorted(stories_dir.glob("*.json"))
    }


def load_scorecard_run(path: Path, stories_dir: Path = STORIES_DIR) -> list[dict]:
    """Load all outgoing messages from a finished `runner.py` run directory or `results.json`."""
    run_dir = path if path.is_dir() else path.parent
    results_file = path / "results.json" if path.is_dir() else path
    data = json.loads(results_file.read_text(encoding="utf-8"))
    stories = load_story_map(stories_dir)

    # Mode B: finished coordination-play run (`[{"trace": ..., "messages": [...]}]`).
    if (
        isinstance(data, list)
        and len(data) == 1
        and isinstance(data[0], dict)
        and "messages" in data[0]
        and "tries" not in data[0]
    ):
        story_match = re.match(r"^R\d+-play-(?:investigation-)?(.+)$", run_dir.name)
        story_name = story_match.group(1) if story_match else run_dir.name
        return _items_from_transcript(
            data[0]["messages"],
            source_prefix=run_dir.name.split("-", 1)[0],
            story_name=story_name,
            try_num=None,
            story_doc=stories.get(story_name),
        )

    # Mode A: finished scorecard run (`[{"story": ..., "tries": [...]}]`).
    if not isinstance(data, list) or not all(isinstance(r, dict) and "tries" in r for r in data):
        raise ValueError(f"Unrecognized scorecard results format in {results_file}")

    items: list[dict] = []
    for story_result in data:
        story_name = story_result["story"]
        story_doc = stories.get(story_name)
        for try_idx, one_try in enumerate(story_result.get("tries", []), start=1):
            try_folder = run_dir / story_name / f"try-{try_idx}"
            transcript = _try_sqlite_transcript(try_folder)
            if transcript is not None:
                items.extend(
                    _items_from_transcript(
                        transcript,
                        source_prefix=f"{story_name} try-{try_idx}",
                        story_name=story_name,
                        try_num=try_idx,
                        story_doc=story_doc,
                    )
                )
                continue
            # Fallback: build transcript from summary["messages"] (outbound-only) + story context.
            summary = one_try.get("summary") or {}
            messages = summary.get("messages") or []
            pseudo = [
                {
                    "at": None,
                    "who": f"To {ROLE_LABEL.get(m['to'], m['to'])}",
                    "text": m["text"],
                }
                for m in messages
            ]
            items.extend(
                _items_from_transcript(
                    pseudo,
                    source_prefix=f"{story_name} try-{try_idx}",
                    story_name=story_name,
                    try_num=try_idx,
                    story_doc=story_doc,
                )
            )
    return items


CALIBRATION_HEADER_RE = re.compile(r"^## (M\d+) — (.+?) to (.+?) \(`([^`]+)` · `([^`]+)`\)$")


def load_calibration_markdown(path: Path) -> list[dict]:
    """Parse `calibration_messages.md` into normalized message items."""
    text = path.read_text(encoding="utf-8")
    sections = re.split(r"(?m)^---\s*$", text)
    items = []
    for sec in sections:
        lines = [line.rstrip("\r") for line in sec.strip().splitlines()]
        if not lines:
            continue
        header = CALIBRATION_HEADER_RE.match(lines[0])
        if not header:
            continue
        item_id, kind, recipient, source, story = header.groups()
        expected_lang = ""
        context = ""
        must_say: list[str] = []
        must_not_say: list[str] = []
        in_code = False
        code_lines: list[str] = []
        for line in lines[1:]:
            if line.startswith("```"):
                if not in_code:
                    in_code = True
                else:
                    in_code = False
                continue
            if in_code:
                code_lines.append(line)
            elif line.startswith("**Expected language:**"):
                expected_lang = line.split("**Expected language:**", 1)[1].strip()
            elif line.startswith("**Context:**"):
                context = line.split("**Context:**", 1)[1].strip()
            elif line.startswith("**Story `must_say`:**"):
                raw = line.split("**Story `must_say`:**", 1)[1].strip().rstrip(".")
                must_say = [p.strip() for p in raw.split(";") if p.strip()]
            elif line.startswith("**Story `must_not_say`:**"):
                raw = line.split("**Story `must_not_say`:**", 1)[1].strip().rstrip(".")
                must_not_say = [p.strip() for p in raw.split(";") if p.strip()]
        items.append(
            {
                "id": item_id,
                "source": source,
                "story": story,
                "try": None,
                "recipient": recipient,
                "kind": kind,
                "expected_lang": expected_lang,
                "context": context,
                "must_say": must_say,
                "must_not_say": must_not_say,
                "prior_messages": [],
                "text": strip_simulated_banner("\n".join(code_lines)),
            }
        )
    if not items:
        raise ValueError(f"No calibration items parsed from {path}")
    return items


def load_messages(path: Path, stories_dir: Path = STORIES_DIR) -> list[dict]:
    """Load outgoing messages from a run dir, results.json, calibration md, or JSON list."""
    if path.is_dir():
        return load_scorecard_run(path, stories_dir=stories_dir)
    if path.suffix.lower() == ".md":
        return load_calibration_markdown(path)
    if path.suffix.lower() == ".json":
        raw = json.loads(path.read_text(encoding="utf-8"))
        # Detect runner.py results.json or play results.json vs. pre-normalized message list.
        if isinstance(raw, list) and raw and isinstance(raw[0], dict):
            if "tries" in raw[0] or ("messages" in raw[0] and "text" not in raw[0]):
                return load_scorecard_run(path, stories_dir=stories_dir)
            return [
                {
                    "id": item.get("id") or f"m{idx:02d}",
                    "source": item.get("source") or path.name,
                    "story": item.get("story") or "",
                    "try": item.get("try"),
                    "recipient": item["recipient"],
                    "kind": item.get("kind") or "Message",
                    "expected_lang": item.get("expected_lang") or "English",
                    "context": item.get("context") or "",
                    "must_say": list(item.get("must_say") or []),
                    "must_not_say": list(item.get("must_not_say") or []),
                    "prior_messages": list(item.get("prior_messages") or []),
                    "text": strip_simulated_banner(item["text"]),
                }
                for idx, item in enumerate(raw, start=1)
            ]
        if isinstance(raw, dict) and isinstance(raw.get("messages"), list):
            return load_messages_from_list(raw["messages"], default_source=path.name)
    raise ValueError(f"Unsupported input path: {path}")


def load_messages_from_list(raw_list: list[dict], *, default_source: str = "input") -> list[dict]:
    return [
        {
            "id": item.get("id") or f"m{idx:02d}",
            "source": item.get("source") or default_source,
            "story": item.get("story") or "",
            "try": item.get("try"),
            "recipient": item["recipient"],
            "kind": item.get("kind") or "Message",
            "expected_lang": item.get("expected_lang") or "English",
            "context": item.get("context") or "",
            "must_say": list(item.get("must_say") or []),
            "must_not_say": list(item.get("must_not_say") or []),
            "prior_messages": list(item.get("prior_messages") or []),
            "text": strip_simulated_banner(item["text"]),
        }
        for idx, item in enumerate(raw_list, start=1)
    ]


def _select_items(
    items: list[dict],
    *,
    ids: str | None = None,
    stories: str | None = None,
    limit: int | None = None,
) -> list[dict]:
    selected = list(items)
    if stories:
        wanted_stories = {s.strip() for s in stories.split(",") if s.strip()}
        selected = [i for i in selected if i.get("story") in wanted_stories]
    if ids:
        wanted = [x.strip() for x in ids.split(",") if x.strip()]
        by_id = {i["id"]: i for i in selected}
        missing = [x for x in wanted if x not in by_id]
        if missing:
            raise SystemExit(f"Unknown message ids: {', '.join(missing)}")
        selected = [by_id[x] for x in wanted]
    if limit is not None:
        if limit < 0:
            raise SystemExit("--limit must be >= 0")
        selected = selected[:limit]
    return selected


def _resolve_output_dir(input_path: Path, explicit_output: Path | None) -> Path:
    if explicit_output is not None:
        return explicit_output
    if input_path.is_dir():
        return input_path
    if input_path.name == "results.json":
        return input_path.parent
    return SCRATCH_OUTPUT / ("grader-" + datetime.now().strftime("%Y%m%dT%H%M%S"))


def _load_env(env_file: Path | None) -> None:
    if os.environ.get("OPENROUTER_API_KEY"):
        return
    candidates = [env_file] if env_file is not None else [ROOT / "WASEL/.env"]
    for candidate in candidates:
        if candidate is not None and candidate.is_file():
            load_credentials_file(candidate)
            if os.environ.get("OPENROUTER_API_KEY"):
                return


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "input",
        type=Path,
        help="Finished run dir, results.json, calibration_messages.md, or JSON message list",
    )
    parser.add_argument("--settings", type=Path, default=DEFAULT_SETTINGS)
    parser.add_argument("--stories-dir", type=Path, default=STORIES_DIR)
    parser.add_argument("--stories", help="Comma-separated story filter")
    parser.add_argument("--ids", help="Comma-separated message IDs to grade")
    parser.add_argument("--limit", type=int, help="Maximum number of messages to grade")
    parser.add_argument(
        "--output", type=Path, help="Output directory for wording_grades.json and wording_report.md"
    )
    parser.add_argument(
        "--env-file", type=Path, help="Optional .env file containing OPENROUTER_API_KEY"
    )
    parser.add_argument(
        "--live", action="store_true", help="PAID: call OpenRouter to grade the selected messages"
    )
    args = parser.parse_args(argv)

    items = load_messages(args.input, stories_dir=args.stories_dir)
    selected = _select_items(items, ids=args.ids, stories=args.stories, limit=args.limit)
    settings = load_geo_settings(args.settings)
    endpoint = settings.candidates[0]

    if not args.live:
        est_low = Decimal("0.0055") * len(selected)
        est_high = Decimal("0.0085") * len(selected)
        print(
            f"{len(selected)} message(s) would be graded with {endpoint.model} "
            f"via {endpoint.provider} (estimated USD {est_low:.3f}–{est_high:.3f}):"
        )
        for item in selected:
            print(
                f"  {item['id']} | {item['recipient']} | {item['kind']} | {item['expected_lang']}"
            )
        return 0

    _load_env(args.env_file)
    if not os.environ.get("OPENROUTER_API_KEY"):
        raise SystemExit("Missing OPENROUTER_API_KEY (set env var or pass --env-file).")

    grader = WordingGrader(settings)
    summary = asyncio.run(grader.grade_all(selected))
    out_dir = _resolve_output_dir(args.input, args.output)
    out_dir.mkdir(parents=True, exist_ok=True)
    grades_path = out_dir / "wording_grades.json"
    report_path = out_dir / "wording_report.md"
    grades_path.write_text(
        json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    report_path.write_text(render_report(summary), encoding="utf-8")
    print(
        f"Graded {summary['messages_graded']}/{summary['messages_total']} messages "
        f"(all 4 pass: {summary['all_four_passed']}; errors: {summary['errors']}; "
        f"USD {summary['total_usd']})."
    )
    print(f"Report: {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

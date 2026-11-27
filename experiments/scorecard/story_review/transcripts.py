"""Write a readable page of what the agent actually said in a saved scorecard run.

For each story and try in a run folder (``<run>/<story>/try-N/application.sqlite3``) it prints
the story in short (true cause, expected ending, what the manager must hear), then every
message in order (WASEL to whom, and each person's reply), then the checks from the run's
``results.json`` when present, and the reviewer's verdict on whether the response made sense.
Read-only on the run folder.

Owner convention, 2026-11-25: transcripts are committed. The page goes to
``experiments/scorecard/runs/<run-name>/transcripts.md`` with a copy of the run's
``results.json`` and a compact ``transcripts.json`` (story, try, passed, messages) for comparing
runs. Verdicts live in ``verdicts.json`` in the same folder, are never overwritten, and are shown
on the page. Keys are ``"<story>/try-<N>"`` with ``{"verdict": "yes"|"partly"|"no", "notes": ""}``.
Raw try folders (sqlite, logs) stay out of Git.

    python experiments/scorecard/story_review/transcripts.py WASEL/data/evaluation/<run>
        [--name <run-name>] [--out-dir <folder>]
"""

from __future__ import annotations

import argparse
import json
import shutil
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path

try:
    from zoneinfo import ZoneInfo

    BEIRUT = ZoneInfo("Asia/Beirut")
except Exception:  # no time-zone data on this machine: Beirut is UTC+2 outside summer
    BEIRUT = timezone(timedelta(hours=2))

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
STORIES = ROOT / "WASEL" / "src" / "wasel_runtime" / "evaluation" / "stories"
RUNS = ROOT / "experiments" / "scorecard" / "runs"
SIM = "SIMULATED - no real delivery"
ROLES = {"parcel_holder": "driver", "branch_manager": "MANAGER"}
ENDINGS = {
    "report": "report to the branch manager",
    "watch_then_close": "watch the agreed step, then close (no report)",
    "report_after_watch": "watch the agreed step, then report when it is missed",
    "report_after_decision": "report, then report again when the decided step fails",
    "decision_then_close": "report, then close on the manager's decision",
}
VERDICTS = ("yes", "partly", "no")


EXPECTED_MODEL = "openai/gpt-6-luna"



def point_text(point) -> str:
    """A `must_say` point: a plain string, or {"report": n, "say": ...} (owner, 2026-11-27)."""
    return point if isinstance(point, str) else f"(report {point['report']}) {point['say']}"

def models_used(try_dir: Path) -> dict[str, int]:
    """Model calls per model, read from the try's decision diagnostics.

    The decision route falls back to Claude Haiku when OpenAI and Azure refuse a call. Plays
    decided by the fallback grade the wrong model (found 2026-11-26), so every try states
    which model made its calls and the page and exit code flag any other model.
    """
    counts: dict[str, int] = {}
    path = try_dir / "coordination-decision-diagnostics.jsonl"
    if not path.exists():
        return counts
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            events = json.loads(line).get("events") or []
        except ValueError:
            continue
        for event in events:
            if event.get("kind") == "model" and event.get("model"):
                counts[event["model"]] = counts.get(event["model"], 0) + 1
    return counts


def model_line(counts: dict[str, int], expected: str) -> tuple[str, bool]:
    if not counts:
        return "**Model: not recorded** (no decision diagnostics in this folder).", False
    listed = ", ".join(f"`{m}` × {n}" for m, n in sorted(counts.items()))
    if set(counts) == {expected}:
        return f"**Model: {listed}** (as expected).", True
    return (f"**⚠ WRONG MODEL: {listed}; expected only `{expected}`. "
            "Do not grade this try as that model's behaviour; replay it.**"), False


def quote(text: str) -> str:
    return "\n".join(f"> {line}" if line else ">" for line in text.splitlines())


def stamp(payload: dict) -> str:
    sent = payload.get("send_result") or {}
    return when(payload.get("received_at") or payload.get("claimed_at") or sent.get("recorded_at"))


def messages(db: Path) -> list[dict]:
    con = sqlite3.connect(f"file:{db.as_posix()}?mode=ro", uri=True)
    roles = {}
    for thread_id, payload in con.execute("select thread_id, payload from coordination_participants"):
        role = json.loads(payload).get("role", "")
        roles[thread_id] = ROLES.get(role, role)
    out = []
    rows = con.execute(
        "select m.direction, m.thread_id, t.recipient_reference, m.payload "
        "from coordination_messages m join coordination_threads t using(thread_id) "
        "order by m.sequence"
    )
    for direction, thread_id, ref, payload in rows:
        p = json.loads(payload)
        who = roles.get(thread_id) or ref.split(":")[-1]
        if direction == "outbound":
            text, frm, to = (p.get("request") or {}).get("text", ""), "WASEL", who
        else:
            text, frm, to = p.get("text", ""), who, "WASEL"
        out.append({"from": frm, "to": to, "at": stamp(p),
                    "text": (text or "").replace(SIM, "").strip()})
    con.close()
    return out


TRIGGERS = {
    "delay": "the company recorded a Delayed step",
    "rejected_cancellation": "the merchant rejected the driver's cancel request",
    "late_limit": "the parcel passed the company's late limit",
    "no_action_limit": "nobody acted on the parcel within the no-action limit",
}


def opening(try_dir: Path) -> list[str]:
    """What opened the case: the trigger(s), the company steps before it, the order record."""
    app, company = try_dir / "application.sqlite3", try_dir / "company.sqlite3"
    out = ["**What opened the case:**"]
    con = sqlite3.connect(f"file:{app.as_posix()}?mode=ro", uri=True)
    for (payload,) in con.execute("select payload from coordination_triggers"):
        t = json.loads(payload)
        line = f"- {when(t.get('recorded_at'))}: {TRIGGERS.get(t.get('trigger'), t.get('trigger'))}"
        reply = (t.get("data") or {}).get("merchant_reply")
        out.append(line + (f'. The merchant wrote: "{reply}"' if reply else ""))
    opened = [json.loads(p).get("opened_at_step") or 0
              for (p,) in con.execute("select payload from coordination_cases")]
    con.close()
    first = min(opened) if opened else 10**9
    if company.exists():
        con = sqlite3.connect(f"file:{company.as_posix()}?mode=ro", uri=True)
        out.append("- Company record when the case opened (later steps marked):")
        for (payload,) in con.execute("select payload from order_steps order by sequence"):
            s = json.loads(payload)
            holder = (s.get("holder") or {}).get("display_name") or (s.get("holder") or {}).get("kind")
            bits = [s.get("status"), s.get("reason"), s.get("detail"), holder and f"held by {holder}"]
            later = " *(added later, during the play)*" if s.get("sequence", 0) > first else ""
            out.append(f"  - {when(s.get('occurred_at'))}: " + " · ".join(b for b in bits if b)
                       + later)
        for current, submitted in con.execute("select current, submitted from order_details"):
            c, sub = json.loads(current), json.loads(submitted) if submitted else None
            fields = ("customer_phone", "address", "order_price")
            out.append("  - Order now: " + ", ".join(f"{f} {c.get(f)}" for f in fields))
            if sub and any(sub.get(f) != c.get(f) for f in fields):
                out.append("  - As the merchant submitted: "
                           + ", ".join(f"{f} {sub.get(f)}" for f in fields))
        con.close()
    return out + [""]


def when(value) -> str:
    """A saved UTC time as Beirut time (the stories' clock), e.g. '12-03 12:00'."""
    if not value:
        return ""
    moment = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    return moment.astimezone(BEIRUT).strftime("%m-%d %H:%M")


def checks_by_try(run: Path) -> dict[tuple[str, int], list[dict]]:
    path = run / "results.json"
    if not path.exists():
        return {}
    out = {}
    for story in json.loads(path.read_text(encoding="utf-8")):
        for number, tried in enumerate(story.get("tries", []), start=1):
            out[(story["story"], number)] = tried.get("checks", [])
    return out


def story_head(sid: str) -> list[str]:
    path = STORIES / f"{sid}.json"
    if not path.exists():
        return []
    d = json.loads(path.read_text(encoding="utf-8"))
    s, e = d["sheet"], d["expected"]
    lines = [f"- **Really happened:** {s.get('true_cause', '')}",
             f"- **Should end:** {ENDINGS.get(e.get('ending'), e.get('ending'))}"]
    if e.get("must_say"):
        lines.append("- **Manager must hear:** " + "; ".join(point_text(x) for x in e["must_say"]))
    if e.get("not_contacted"):
        lines.append("- **Must not contact:** " + ", ".join(e["not_contacted"]))
    return lines


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    parser.add_argument("--name", help="committed folder name (default: the run folder's name)")
    parser.add_argument("--out-dir", type=Path)
    parser.add_argument("--expect-model", default=EXPECTED_MODEL,
                        help="the only model the decisions may come from")
    args = parser.parse_args()
    wrong: list[str] = []
    run = args.run.resolve()
    out_dir = args.out_dir or RUNS / (args.name or run.name)
    checks = checks_by_try(run)
    vpath = out_dir / "verdicts.json"
    verdicts = json.loads(vpath.read_text(encoding="utf-8")) if vpath.exists() else {}
    md = [f"# What the agent said — `{args.name or run.name}`", "",
          "Generated by `story_review/transcripts.py`; verdicts come from `verdicts.json` here "
          "(edit that, not this page). Every story is invented and played against the simulated "
          "company. Read the story lines, then the conversation, and judge whether each WASEL "
          "message made sense.", ""]
    compact = []
    for story_dir in sorted(p for p in run.iterdir() if p.is_dir()):
        tries = sorted(story_dir.glob("try-*/application.sqlite3"))
        if not tries:
            continue
        md += [f"## {story_dir.name}", ""] + story_head(story_dir.name) + [""]
        for db in tries:
            number = int(db.parent.name.split("-")[1])
            found = checks.get((story_dir.name, number))
            failed = [c for c in found or [] if not c.get("passed") and c.get("gating", True)]
            if found is None:
                result = "checks not in this folder"
            elif not failed:
                result = "passed"
            else:
                result = "failed: " + ", ".join(
                    f"{c['check']} ({c['detail']})" if c.get("detail") else c["check"]
                    for c in failed)
            md += [f"### {story_dir.name} — try {number} — {result}", ""]
            counts = models_used(db.parent)
            line, model_ok = model_line(counts, args.expect_model)
            if counts and not model_ok:
                wrong.append(f"{story_dir.name}/try-{number}: {', '.join(sorted(counts))}")
            md += [line, ""]
            md += opening(db.parent)
            said = messages(db)
            for m in said:
                md += [f"**{m['from']} → {m['to']}** {m['at']}".rstrip(), "", quote(m["text"]), ""]
            if not said:
                md += ["*(no messages)*", ""]
            v = verdicts.get(f"{story_dir.name}/try-{number}") or {}
            boxes = " ".join(("☒ " if v.get("verdict") == o else "☐ ") + o for o in VERDICTS)
            md += [f"**Did WASEL's response make sense?** {boxes}", "",
                   f"**Notes:** {v.get('notes', '')}".rstrip(), "", "---", ""]
            compact.append({"story": story_dir.name, "try": number,
                            "passed": None if found is None else not failed,
                            "failed": [c["check"] for c in failed], "models": counts,
                            "messages": said})
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "transcripts.md").write_text("\n".join(md), encoding="utf-8", newline="\n")
    (out_dir / "transcripts.json").write_text(
        json.dumps(compact, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    if (run / "results.json").exists():
        shutil.copyfile(run / "results.json", out_dir / "results.json")
    print(f"wrote {out_dir} ({len(compact)} tries, {len(verdicts)} verdicts)")
    if wrong:
        print(f"WRONG MODEL (expected only {args.expect_model}): " + "; ".join(wrong))
        raise SystemExit(3)


if __name__ == "__main__":
    main()

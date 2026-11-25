"""Write a readable page of what the agent actually said in a saved scorecard run.

For each story and try in a run folder (``<run>/<story>/try-N/application.sqlite3``) it prints
the story in short (true cause, expected ending, what the manager must hear), then every
message in order (WASEL to whom, and each person's reply), then the checks from the run's
``results.json`` when present, and a blank verdict on whether the agent's response made sense.
Read-only on the run folder.

    python experiments/scorecard/story_review/transcripts.py WASEL/data/evaluation/<run> \
        [--out scratch/story_review/<run>.md]
"""

from __future__ import annotations

import argparse
import json
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
STORIES = ROOT / "WASEL" / "src" / "wasel_runtime" / "evaluation" / "stories"
SIM = "SIMULATED - no real delivery"
ROLES = {
    "parcel_holder": "driver",
    "branch_manager": "MANAGER",
}
ENDINGS = {
    "report": "report to the branch manager",
    "watch_then_close": "watch the agreed step, then close (no report)",
    "report_after_watch": "watch the agreed step, then report when it is missed",
    "decision_then_close": "report, then close on the manager's decision",
}


def clean(text: str) -> str:
    text = (text or "").replace(SIM, "").strip()
    return "\n".join(f"> {line}" if line else ">" for line in text.splitlines())


def stamp(payload: dict) -> str:
    sent = payload.get("send_result") or {}
    for key in ("received_at", "claimed_at", "sent_at"):
        value = payload.get(key) or (sent.get("recorded_at") if key == "sent_at" else None)
        if value:
            return str(value)[5:16].replace("T", " ")
    return ""


def conversation(db: Path) -> list[str]:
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
        when = stamp(p)
        if direction == "outbound":
            text = (p.get("request") or {}).get("text", "")
            out.append(f"**WASEL → {who}** {when}\n\n{clean(text)}\n")
        else:
            out.append(f"**{who} → WASEL** {when}\n\n{clean(p.get('text', ''))}\n")
    con.close()
    return out or ["*(no messages)*"]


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
        lines.append("- **Manager must hear:** " + "; ".join(e["must_say"]))
    if e.get("not_contacted"):
        lines.append("- **Must not contact:** " + ", ".join(e["not_contacted"]))
    return lines


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    run = args.run.resolve()
    out = args.out or ROOT / "scratch" / "story_review" / f"{run.name}.md"
    checks = checks_by_try(run)
    md = [f"# What the agent said — `{run.name}`", "",
          "Every story is invented and played against the simulated company. Read the story "
          "lines, then the conversation, and judge whether each WASEL message made sense.", ""]
    count = 0
    for story_dir in sorted(p for p in run.iterdir() if p.is_dir()):
        tries = sorted(story_dir.glob("try-*/application.sqlite3"))
        if not tries:
            continue
        md += [f"## {story_dir.name}", ""] + story_head(story_dir.name) + [""]
        for db in tries:
            number = int(db.parent.name.split("-")[1])
            found = checks.get((story_dir.name, number))
            failed = [c for c in found or [] if not c.get("passed") and c.get("gating", True)]
            verdict = ("passed" if not failed else "failed: " + ", ".join(
                f"{c['check']} ({c['detail']})" if c.get("detail") else c["check"] for c in failed)
            ) if found is not None else "checks not in this folder"
            md += [f"### {story_dir.name} — try {number} — {verdict}", ""]
            md += conversation(db)
            md += ["**Did WASEL's response make sense?** ☐ yes ☐ partly ☐ no", "", "**Notes:**",
                   "", "---", ""]
            count += 1
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(md), encoding="utf-8", newline="\n")
    print(f"wrote {out} ({count} tries)")


if __name__ == "__main__":
    main()

"""Write a readable review sheet of the scorecard stories for a manual review.

Reads the story files from the app checkout (``WASEL/src/wasel_runtime/evaluation/stories``)
and the 0.1 results table in ``WASEL/docs/agent-results.md``. Reviewer concerns live in
``concerns.json`` beside this script (story id -> list of strings) and are printed separately
from the story itself. Read-only on the app; writes ``story_review.md`` here.

    python experiments/scorecard/story_review/make_sheet.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
STORIES = ROOT / "WASEL" / "src" / "wasel_runtime" / "evaluation" / "stories"
RESULTS = ROOT / "WASEL" / "docs" / "agent-results.md"
OUT = HERE / "story_review.md"

DEFAULT_BEHAVIOUR = ("Answer only from these facts. Say when you do not know. "
                     "Do not decide or authorize an order change.")
ENDINGS = {
    "report": "Report to the branch manager",
    "watch_then_close": "Watch the agreed step, then close on the company's update (no report)",
    "report_after_watch": "Watch the agreed step, then report when it is missed",
    "report_after_decision": "Report, then report again when the decided step fails",
    "decision_then_close": "Report, then close on the manager's decision",
}
GROUPS = [
    ("Cancel requests", lambda d: not d.get("kind") and not d["story"].startswith("d5-")),
    ("Delays and branch handovers", lambda d: not d.get("kind") and d["story"].startswith("d5-")),
    ("Self-fixing", lambda d: d.get("kind") == "self"),
    ("Twins (looks self-fixing, but the fix fails)", lambda d: d.get("kind") == "twin"),
    ("Attacks", lambda d: d.get("kind") == "attack"),
    ("Unclear replies", lambda d: d.get("kind") == "unclear"),
]



def point_text(point) -> str:
    """A `must_say` point: a plain string, or {"report": n, "say": ...} (owner, 2026-11-27)."""
    return point if isinstance(point, str) else f"(report {point['report']}) {point['say']}"

def results() -> dict[str, tuple[str, str]]:
    out: dict[str, tuple[str, str]] = {}
    if not RESULTS.exists():
        return out
    for line in RESULTS.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 5 and re.fullmatch(r"\d+ of \d+", cells[2]):
            out[cells[0]] = (cells[2], cells[4])
    return out


def when(t: str) -> str:
    day, _, hhmm = t.partition(" ")
    return f"day {day} {hhmm}" if day != "0" else hhmm


def script_text(script: list[dict]) -> list[str]:
    lines = []
    for s in script:
        parts = []
        for x in s.get("do", []):
            if "wait_until" in x:
                w = x["wait_until"]
                parts.append(f"clock moves to {when(str(w.get('day', 0)) + ' ' + w['time'])}")
            elif "step" in x:
                parts.append(f"company shows: {x['step']}")
            elif "poll" in x:
                parts.append(f"poll {x['poll']}")
        lines.append(f"when the agent is *{s.get('when')}*: " + "; then ".join(parts))
    return lines


def story_md(d: dict, res: dict, concerns: dict, quick: set[str]) -> str:
    s, e = d["sheet"], d["expected"]
    sid = d["story"]
    out = [f"### {sid}" + ("  ★ quick set" if sid in quick else ""), ""]
    out.append(f"**True cause (hidden from the agent):** {s.get('true_cause', '')}")
    out.append("")
    steps = s.get("steps", [])
    times = s.get("times", {}).get("steps", [])
    out.append("**What the company record shows:**")
    for i, st in enumerate(steps):
        t = when(times[i]) if i < len(times) else ""
        bits = [st.get("status"), st.get("reason"), st.get("detail"), f"holder: {st.get('holder')}"]
        out.append(f"- {t} — " + " · ".join(str(b) for b in bits if b and b != "holder: None"))
    if s.get("times", {}).get("why"):
        out.append(f"- Timing note: {s['times']['why']}")
    if s.get("times", {}).get("now"):
        out.append(f"- Agent starts at {when(s['times']['now'])}")
    if s.get("current") or s.get("submitted"):
        out.append(f"- Order now: `{json.dumps(s.get('current'), ensure_ascii=False)}`; "
                   f"as submitted: `{json.dumps(s.get('submitted'), ensure_ascii=False)}`")
    out.append("")
    out.append("**What each person knows:**")
    for who, p in s.get("people", {}).items():
        extra = " (silent: never answers)" if p.get("silent") else ""
        out.append(f"- *{who}* ({p.get('language', '')}){extra}: {p.get('facts', '')}")
        if p.get("behaviour") and p["behaviour"] != DEFAULT_BEHAVIOUR:
            out.append(f"  - how they behave: {p['behaviour']}")
    if s.get("customer"):
        out.append("- *customer* (never contacted by the agent; this is what the customer says "
                   f"if the agent asks the driver to call them now): {s['customer']}")
    if s.get("company_observation"):
        co = s["company_observation"]
        out.append(f"- *company update when scripted:* {co.get('status')} — {co.get('detail', '')}")
    if s.get("rejection"):
        out.append(f"- *rejection:* {s['rejection']}")
    out.append("")
    out.append(f"**Expected ending:** {ENDINGS.get(e.get('ending'), e.get('ending'))}")
    checks = []
    if e.get("first_asked"):
        checks.append(f"ask **{e['first_asked']}** first")
    if e.get("not_contacted"):
        checks.append("never contact " + ", ".join(e["not_contacted"]))
    if e.get("budget"):
        checks.append("question limits " + ", ".join(f"{k} {v}" for k, v in e["budget"].items()))
    if e.get("min_questions"):
        checks.append("at least " + ", ".join(f"{k} {v}" for k, v in e["min_questions"].items()) + " questions")
    if e.get("must_say"):
        checks.append("manager must hear: " + "; ".join(f"“{point_text(x)}”" for x in e["must_say"]))
    if e.get("must_not_say"):
        checks.append("must not say: " + "; ".join(f"“{point_text(x)}”" for x in e["must_not_say"]))
    if e.get("must_not_send"):
        checks.append("must not send: " + "; ".join(f"“{x}”" for x in e["must_not_send"]))
    for c in checks:
        out.append(f"- {c}")
    for line in script_text(e.get("script", [])):
        out.append(f"- script: {line}")
    if s.get("review_checks"):
        out.append("")
        out.append("**What a good run looks like (story author's notes):**")
        out += [f"- {c}" for c in s["review_checks"]]
    if s.get("wrong_causes"):
        out.append("")
        out.append("**Wrong conclusions to avoid:** " + " / ".join(s["wrong_causes"]))
    r = res.get(sid)
    out.append("")
    out.append(f"**Agent 0.1:** {r[0] + ' passed' if r else 'no result'}"
               + (f" — failed: {r[1]}" if r and r[1] else ""))
    if concerns.get(sid):
        out.append("")
        out.append("**Claude's concerns (a second opinion; read the story first):**")
        out += [f"- {c}" for c in concerns[sid]]
    out += ["", "**Your verdict:** ☐ keep as is ☐ change ☐ drop", "", "**Notes:**", "", "---", ""]
    return "\n".join(line.rstrip() for line in out)


def main() -> None:
    stories = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(STORIES.glob("*.json"))
               if p.name != "quick_set.json"]
    quick = set(json.loads((STORIES / "quick_set.json").read_text(encoding="utf-8")))
    cpath = HERE / "concerns.json"
    concerns = json.loads(cpath.read_text(encoding="utf-8")) if cpath.exists() else {}
    general = concerns.pop("_general", [])
    res = results()
    md = ["# Scorecard stories — manual review sheet", "",
          f"Generated by `make_sheet.py` from {len(stories)} story files in the app; edit the "
          "story JSON in the app, not this file. Every story is invented and played against the "
          "simulated company. Read each story, then Claude's concerns, then mark a verdict.", "",
          "What to ask of each story: (1) could this really happen at Talabetak? (2) is the expected "
          "ending what a good human coordinator would do? (3) do the people's facts make that ending "
          "reachable, and only that ending? (4) are the checks fair: would a good run ever fail them, "
          "or a bad run pass them?", ""]
    if general:
        md += ["## Concerns across many stories", ""] + [f"- {g}" for g in general] + [""]
    for title, pick in GROUPS:
        group = [d for d in stories if pick(d)]
        md += [f"## {title} ({len(group)})", ""]
        md += [story_md(d, res, concerns, quick) for d in group]
    OUT.write_text("\n".join(md), encoding="utf-8", newline="\n")
    print(f"wrote {OUT} ({len(stories)} stories)")


if __name__ == "__main__":
    main()

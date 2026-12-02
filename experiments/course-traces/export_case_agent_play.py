"""Export one case-agent scorecard play (a tuning story's try folder) for course evidence.

Usage: uv run --project WASEL python experiments/course-traces/export_case_agent_play.py \
           WASEL <play folder, e.g. scratch/<run>/<story>/try-1> <output folder>

Writes traces.txt (timed trees), spans.jsonl (every span, model inputs and outputs),
case-steps.jsonl (the case's own step log: tool calls, refusals, reader checks, facts, plans),
final-state.json (case record, every message, the company record's steps and changes, the
scorecard verdict fields and cost split between WASEL and the played people).
"""
import json
import sqlite3
import subprocess
import sys
from pathlib import Path

app, play, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)
spans = sqlite3.connect(play / "spans.sqlite3")
store = sqlite3.connect(play / "application.sqlite3")
company = sqlite3.connect(play / "company.sqlite3")

(case_id, order, closed_at, case_payload), = store.execute(
    "select case_id, company_order_number, closed_at, payload from coordination_cases").fetchall()

traces = [t for (t,) in spans.execute(
    "select trace_id from spans group by trace_id order by min(start_ns)")]

trees = []
for t in traces:
    shown = subprocess.run(
        ["uv", "run", "--offline", "python", "-m", "wasel_runtime.tracing", "show", t,
         "--store", str(play / "spans.sqlite3")],
        cwd=app, capture_output=True, text=True, encoding="utf-8", check=True)
    trees.append(shown.stdout.rstrip())
(out / "traces.txt").write_text("\n\n".join(trees) + "\n", encoding="utf-8")

cols = [c[1] for c in spans.execute("pragma table_info(spans)")]
cost = {"wasel_agent_and_reader": 0.0, "played_people": 0.0}
roots = {}
with (out / "spans.jsonl").open("w", encoding="utf-8") as f:
    for t in traces:
        for row in spans.execute("select * from spans where trace_id=? order by start_ns", (t,)):
            rec = dict(zip(cols, row))
            for k in ("attributes", "events", "links"):
                rec[k] = json.loads(rec[k]) if rec[k] else rec[k]
            roots.setdefault(t, rec["name"])
            if rec["name"] == "model_try":
                bucket = "played_people" if roots[t].endswith("played_person") else "wasel_agent_and_reader"
                cost[bucket] += float(rec["attributes"].get("wasel.cost_usd") or 0)
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

with (out / "case-steps.jsonl").open("w", encoding="utf-8") as f:
    for seq, payload in store.execute(
            "select sequence, payload from coordination_trace where case_id=? order by sequence", (case_id,)):
        f.write(json.dumps({"n": seq, **json.loads(payload)}, ensure_ascii=False) + "\n")

msgs = store.execute(
    """select m.sequence, m.direction, m.state, m.payload from coordination_messages m
       join coordination_message_cases c on c.message_id = m.message_id
       where c.case_id = ? order by m.sequence""", (case_id,)).fetchall()
threads = {json.loads(p)["thread_id"]: json.loads(p)["request"]["recipient"]["recipient_reference"]
           for _, d, _, p in msgs if d == "outbound"}
messages = []
for seq, direction, st, payload in msgs:
    p = json.loads(payload)
    if direction == "outbound":
        req = p["request"]
        messages.append({"n": seq, "from": "WASEL", "to": req["recipient"]["recipient_reference"],
                         "state": st, "at": p.get("claimed_at"), "text": req["text"]})
    else:
        messages.append({"n": seq, "from": threads.get(p["thread_id"], "unknown"),
                         "at": p.get("received_at"), "text": p.get("text")})

summary = json.loads((play / "summary.json").read_text(encoding="utf-8"))
keep = ["phase", "reports", "decided", "closed", "closed_on_step", "closed_on_status",
        "closed_on_detail", "flag", "handed_to_staff", "hours", "agent_usd", "people_usd",
        "expected_model", "reports_text"]
state = {
    "story": play.parent.name, "case_id": case_id, "order": order, "closed_at": closed_at,
    "traces": traces,
    "model_cost_usd_from_spans": {k: round(v, 6) for k, v in cost.items()},
    "scorecard_summary": {k: summary.get(k) for k in keep},
    "case": json.loads(case_payload),
    "messages": messages,
    "company_record": {
        "steps": [json.loads(p) for (p,) in company.execute(
            "select payload from order_steps where number=? order by sequence", (order,))],
        "details": [json.loads(c) for (c,) in company.execute(
            "select current from order_details where number=?", (order,))],
        "changes": [dict(zip([d[0] for d in cur.description], r)) for cur in
                    [company.execute("select * from order_changes")] for r in cur.fetchall()],
    },
}
(out / "final-state.json").write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
print(out, len(traces), "traces", state["model_cost_usd_from_spans"], summary.get("agent_usd"))

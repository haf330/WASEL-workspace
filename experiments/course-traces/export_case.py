"""Export one coordination case's traces and final state from the local demo store."""
import json
import sqlite3
import subprocess
import sys
from pathlib import Path

app, case_id, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)
spans = sqlite3.connect(app / "data/demo/usage/spans.sqlite3")
store = sqlite3.connect(app / "data/demo/wasel.sqlite3")

traces = [t for (t,) in spans.execute(
    """select trace_id from spans where trace_id in
       (select distinct trace_id from spans where attributes like ?)
       group by trace_id order by min(start_ns)""", (f"%{case_id}%",))]

# Timed trees, as `python -m wasel_runtime.tracing show` prints them.
trees = []
for t in traces:
    shown = subprocess.run(
        ["uv", "run", "--offline", "python", "-m", "wasel_runtime.tracing", "show", t,
         "--store", "data/demo/usage/spans.sqlite3"],
        cwd=app, capture_output=True, text=True, encoding="utf-8", check=True)
    trees.append(shown.stdout.rstrip())
(out / "traces.txt").write_text("\n\n".join(trees) + "\n", encoding="utf-8")

# Every span row of those traces, content included (invented data only).
cols = [c[1] for c in spans.execute("pragma table_info(spans)")]
cost = 0.0
with (out / "spans.jsonl").open("w", encoding="utf-8") as f:
    for t in traces:
        for row in spans.execute("select * from spans where trace_id=? order by start_ns", (t,)):
            rec = dict(zip(cols, row))
            for k in ("attributes", "events", "links"):
                rec[k] = json.loads(rec[k]) if rec[k] else rec[k]
            if rec["name"] == "model_try":
                cost += float(rec["attributes"].get("wasel.cost_usd") or 0)
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

# Final state: the case record and every message, in order.
case = store.execute(
    "select case_id, company_order_number, closed_at, payload from coordination_cases where case_id=?",
    (case_id,)).fetchone()
msgs = store.execute(
    """select m.sequence, m.direction, m.state, m.payload from coordination_messages m
       join coordination_message_cases c on c.message_id = m.message_id
       where c.case_id = ? order by m.sequence""", (case_id,)).fetchall()
stamps = {json.loads(a).get("wasel.version.commit") for (a,) in spans.execute(
    f"select attributes from spans where parent_id is null and trace_id in ({','.join('?'*len(traces))})",
    traces)}
state = {
    "case_id": case[0], "order": case[1], "closed_at": case[2],
    "app_commit_stamps": sorted(s for s in stamps if s),
    "traces": traces, "model_cost_usd_from_spans": round(cost, 6),
    "case": json.loads(case[3]),
    "messages": [],
}
threads = {json.loads(p)["thread_id"]: json.loads(p)["request"]["recipient"]["recipient_reference"]
           for _, d, _, p in msgs if d == "outbound"}
for seq, direction, st, payload in msgs:
    p = json.loads(payload)
    if direction == "outbound":
        req = p["request"]
        state["messages"].append({"n": seq, "from": "WASEL", "to": req["recipient"]["recipient_reference"],
                                  "state": st, "text": req["text"]})
    else:
        state["messages"].append({"n": seq, "from": threads.get(p["thread_id"], "unknown"), "at": p.get("received_at"),
                                  "text": p.get("text")})
(out / "final-state.json").write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
print(out, len(traces), "traces", round(cost, 6), "USD", state["app_commit_stamps"])

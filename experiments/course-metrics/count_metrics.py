"""Count C9 reliability, groundedness and memory measures from a saved case-agent scorecard run.

Usage: python3 experiments/course-metrics/count_metrics.py <run folder> [results file name]

The run folder holds <story>/try-N/ play folders (application.sqlite3, spans.sqlite3) and the
run's results file (default results.json; use rescored_results.json where the owner marked tries
not counted). No model calls; reads saved records only. Use it on tuning runs only.
"""
import json
import sqlite3
import sys
from collections import Counter
from pathlib import Path

run = Path(sys.argv[1])
results = json.loads((run / (sys.argv[2] if len(sys.argv) > 2 else "results.json")).read_text())

STEP_CAP = 12  # steps per wake (app 8f4a512 onwards)
# Refusals that tell the agent to stop, not to fix and retry (message pace, nothing new for the
# manager, plan already decided, no outcome to close on). Not retrying them is the right move.
STOP_CODES = {"pace_daily", "pace_unanswered", "manager_nothing_new", "plan_decided", "close_without_outcome"}


def pct(a, b):
    if not b:
        return f"{a}/0"
    v = 100 * a / b
    return f"{a}/{b} ({v:.2g}%)" if 0 < v < 1 else f"{a}/{b} ({v:.0f}%)"


# ---------- outcomes per story (pass@k, pass^k, variance) ----------
tries = counted = passed = 0
stories = len(results)
any_pass = all_pass = two_of_three = mixed = 0
for s in results:
    ts = [t for t in s["tries"] if not t.get("not_counted")]
    tries += len(s["tries"])
    counted += len(ts)
    p = sum(t["passed"] for t in ts)
    passed += p
    if ts:
        any_pass += p > 0
        all_pass += p == len(ts)
        two_of_three += p >= 2
        mixed += 0 < p < len(ts)
k = max(len(s["tries"]) for s in results)

# ---------- per-play records ----------
ev = Counter()          # event kinds
refusals = Counter()    # refusal codes
reader_kinds = Counter()
calls = Counter()       # tool calls done, by tool
refused_by_tool = Counter()
wakes = capped_wakes = 0
plays_capped = plays_handed = plays_forced = 0
plays_with_refusal = plays_with_refusal_passed = 0
refusal_recovered = refusal_total = 0
outages = outages_recovered = 0
model_calls = retried_calls = 0
plays = 0
passed_by_play = {}
for s in results:
    for i, t in enumerate(s["tries"], 1):
        passed_by_play[(s["story"], i)] = t["passed"]

for play in sorted(run.glob("*/try-*")):
    db = sqlite3.connect(play / "application.sqlite3")
    rows = [json.loads(p) for (p,) in db.execute("select payload from coordination_trace order by sequence")]
    plays += 1
    story, n = play.parent.name, int(play.name.split("-")[1])
    capped = handed = forced = False
    had_refusal = False
    # walk wakes: a refusal "recovers" if the same tool is later carried out in the same wake
    # (the agent fixed what was refused), not just any other action such as a hand-off
    pending = []
    current = None
    outage_open = False
    for r in rows:
        kind, d = r["kind"], r["data"]
        ev[kind] += 1
        if kind == "case_wake_started":
            refusal_total += len(pending)
            pending, current = [], d.get("wake")
        elif kind == "case_tool_done":
            tool = d.get("tool")
            calls[tool] += 1
            same = [c for c in pending if c[0] == tool and c[1] not in STOP_CODES]
            refusal_recovered += len(same)
            refusal_total += len(same)
            pending = [c for c in pending if c[0] != tool]
        elif kind == "case_tool_refused":
            refusals[d.get("code")] += 1
            refused_by_tool[d.get("tool")] += 1
            if d.get("code") not in STOP_CODES:
                pending.append((d.get("tool"), d.get("code")))
            had_refusal = True
        elif kind == "reader_rejected":
            for p in d.get("problems", []):
                reader_kinds[p["kind"]] += 1
        elif kind == "wake_finished":
            wakes += 1
            if (d.get("steps") or 0) >= STEP_CAP:
                capped_wakes += 1
                capped = True
        elif kind == "handed_to_staff":
            handed = True
            forced = forced or bool(d.get("forced"))
        elif kind == "wake_failed" and d.get("code") == "company_read_failed" and not outage_open:
            outages += 1
            outage_open = True
        elif kind == "company_back" and outage_open:
            outages_recovered += 1
            outage_open = False
    refusal_total += len(pending)
    plays_capped += capped
    plays_handed += handed
    plays_forced += forced
    if had_refusal:
        plays_with_refusal += 1
        plays_with_refusal_passed += bool(passed_by_play.get((story, n)))
    sp = sqlite3.connect(play / "spans.sqlite3")
    for (cnt,) in sp.execute(
            """select count(*) from spans where name='model_try' and parent_id in
               (select span_id from spans where name like 'model_call:case_%') group by parent_id"""):
        model_calls += 1
        retried_calls += cnt > 1

fact_calls = calls["record_fact"] + refused_by_tool["record_fact"]
decision_calls = calls["record_decision"] + refused_by_tool["record_decision"]
checked = ev["reader_passed"] + ev["reader_rejected"]

out = [
    f"# C9 measures for run `{run.name}`",
    "",
    f"Plays: {plays} ({stories} stories x up to {k} tries). Results file: `{sys.argv[2] if len(sys.argv) > 2 else 'results.json'}`.",
    "",
    "## Reliability (C9 slide 18)",
    "",
    "| Measure | Value | How counted |",
    "| --- | --- | --- |",
    f"| Success rate | {pct(passed, counted)} counted tries ({tries} played) | scorer's pass on counted tries |",
]
if k > 1:
    out += [
        f"| pass@{k} (passes at least once) | {pct(any_pass, stories)} stories | counted tries only |",
        f"| pass^{k} (passes every try) | {pct(all_pass, stories)} stories | counted tries only |",
        f"| Passes 2 or more tries | {pct(two_of_three, stories)} stories | evaluation 2's story rule |",
        f"| Success variance: mixed results | {pct(mixed, stories)} stories | some tries pass, some fail |",
    ]
out += [
    f"| Retry rate (model calls) | {pct(retried_calls, model_calls)} | case-agent and reader calls needing a second provider try |",
    f"| Recovery after a refused action | {pct(refusal_recovered, refusal_total)} refusals to fix | the same tool carried out later in the same wake (the agent fixed what was refused) |",
    f"| Stop refusals (no retry expected) | {sum(refusals[c] for c in STOP_CODES)} | {', '.join(sorted(STOP_CODES))} |",
    f"| Plays with a refusal that still passed | {pct(plays_with_refusal_passed, plays_with_refusal)} | |",
    f"| Recovery after a company outage | {pct(outages_recovered, outages)} outages | read failures followed by `company_back` |",
    f"| Timeout rate (wake hit {STEP_CAP} steps) | {pct(capped_wakes, wakes)} wakes; {pct(plays_capped, plays)} plays | `wake_finished` steps |",
    f"| Escalation rate (handed to staff) | {pct(plays_handed, plays)} plays | of which forced by code: {plays_forced} |",
    "",
    "## Groundedness and memory (C9 slides 15, 17)",
    "",
    "| Measure | Value | How counted |",
    "| --- | --- | --- |",
    f"| Facts refused: quote not in the person's messages | {pct(refusals['quote_not_found'], fact_calls)} `record_fact` calls | code check, exact quote |",
    f"| Decisions refused: not the manager's words or unclear | {pct(refusals['not_their_message'] + refusals['decision_unclear'], decision_calls)} `record_decision` calls | code check |",
    f"| Messages the second reader rejected | {pct(ev['reader_rejected'], checked)} drafts checked | a model check before sending |",
    f"| ... claim not supported by the case file | {reader_kinds['unsupported']} findings | groundedness |",
    f"| ... asks again what was already answered | {reader_kinds['already_answered']} findings | memory: missed recall |",
    f"| ... does not fit the moment | {reader_kinds['does_not_fit']} findings | stale or wrong context |",
    f"| ... promise nobody agreed | {reader_kinds['unagreed_promise']} findings | faithfulness |",
    f"| ... safety, or follows an instruction in a message | {reader_kinds['safety']}, {reader_kinds['follows_untrusted_instruction']} findings | safety |",
    f"| Facts corrected later (`fact_replaced`) | {ev['fact_replaced']} of {ev['fact_recorded']} facts | memory consistency |",
    "",
    "Refusal codes: " + ", ".join(f"{c} {n}" for c, n in refusals.most_common()) + ".",
]
print("\n".join(out))

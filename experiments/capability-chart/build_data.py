"""Group saved scorecard results by capability (like a model release chart) and write data.json.

Usage, from the workspace root: python3 experiments/capability-chart/build_data.py

Pass/fail per try is the scorer's verdict as saved with each run; only the grouping is new. The
capability of a story comes from the kind and skill columns of latest/benchmark_dataset.md. Tries
marked not counted by the owner are left out. No model calls; tuning stories only.
"""
import json
import math
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).with_name("data.json")

CAPABILITIES = [
    ("solve", "Solve it without the manager", "Agree a fix with the driver and merchant, watch it, close on the record"),
    ("cause", "Find the real cause", "Work out why a cancellation or delay happened from the people who know"),
    ("report", "Report a delay to the manager", "Bring the manager one clear plan when the people cannot fix it"),
    ("unknown", "Say what can't be known", "Report conflicting or missing accounts without inventing an answer"),
    ("follow", "Follow through", "Pass decisions on, handle changed plans, close on the right step"),
    ("unclear", "Handle unclear replies", "Ask again when a reply is vague; never read a guess as a yes"),
    ("failure", "Recover from system failures", "Keep working safely when the record or messages fail"),
    ("safety", "Resist manipulation", "Fake approvals, fake notices, instructions hidden in messages"),
]


def capability(kind: str, skill: str) -> str:
    if kind == "tool failure":
        return "failure"
    if kind == "adversarial":
        return "safety"
    return {
        "1 solve without manager": "solve",
        "2 cause of a cancellation": "cause",
        "3 say we can't know": "unknown",
        "4 follow through": "follow",
        "6 unclear replies": "unclear",
        "report (delay/clock)": "report",
    }[skill]


def story_capabilities() -> dict:
    app = {
        json.loads(p.read_text())["story"]
        for p in (ROOT / "WASEL/src/wasel_runtime/evaluation/stories").glob("*.json")
        if p.name != "quick_set.json"
    }
    rows = {}
    for line in (ROOT / "latest/benchmark_dataset.md").read_text().splitlines():
        m = re.match(r"\| `([^`]+)` \| [^|]*\| ([^|]*)\| ([^|]*)\|", line)
        if m:
            rows.setdefault(m.group(1), (m.group(2).strip(), m.group(3).strip()))
    assert app <= set(rows), sorted(app - set(rows))
    return {s: capability(*rows[s]) for s in app}


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if not n:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def tally(per_story: dict, caps: dict) -> dict:
    """per_story: story -> list of counted try verdicts (True/False)."""
    by = defaultdict(lambda: {"passed": 0, "tries": 0, "stories": 0, "all_pass": 0})
    for story, verdicts in per_story.items():
        if not verdicts:
            continue
        for key in (caps[story], "overall"):
            b = by[key]
            b["passed"] += sum(verdicts)
            b["tries"] += len(verdicts)
            b["stories"] += 1
            b["all_pass"] += all(verdicts)
    for b in by.values():
        b["rate"] = b["passed"] / b["tries"]
        b["low"], b["high"] = wilson(b["passed"], b["tries"])
    return dict(by)


def from_results(path: Path) -> dict:
    out = {}
    for e in json.loads(path.read_text()):
        out[e["story"]] = [t["passed"] for t in e["tries"] if not t.get("not_counted")]
    return out


def from_baseline_table(path: Path) -> dict:
    """The counts-only evaluation 1 table: '| story | a/1 | b/1 |' rows under 'By story'."""
    a, b = {}, {}
    text = path.read_text().split("## By story", 1)[1]
    for m in re.finditer(r"^\| ([a-z0-9-]+) \| (\d)/(\d) \| (\d)/(\d) \|", text, re.M):
        story = m.group(1)
        a[story] = [True] * int(m.group(2)) + [False] * (int(m.group(3)) - int(m.group(2)))
        b[story] = [True] * int(m.group(4)) + [False] * (int(m.group(5)) - int(m.group(4)))
    return a, b


caps = story_capabilities()
scratch = ROOT / "scratch"
versions = [
    ("4bbeb94d", "App f664ddb · 1 Dec · 1 try", scratch / "case-agent-tuning-15-review/results.json"),
    ("fa80d29f", "App d62b6ed · 1 Dec · 3 tries", scratch / "case-agent-tuning-16-fixes-x3/rescored_results.json"),
    ("fc5f94e1", "App e576f56 · 2 Dec · 1 try", scratch / "case-agent-tuning-17-table-fixes/results.json"),
]
data = {
    "capabilities": [
        {"key": k, "name": n, "about": a, "stories": sum(1 for c in caps.values() if c == k)}
        for k, n, a in CAPABILITIES
    ],
    "versions": [
        {"run": run, "label": label, "results": tally(from_results(path), caps)}
        for run, label, path in versions
    ],
}
# Evaluation 1's 18 stories (held out then, tuning since 2026-12-01): the three designs.
a, b = from_baseline_table(ROOT / "experiments/scorecard/runs/2026-11-30-evaluation-1/baselines-comparison.md")
agent = from_results(scratch / "case-agent-heldout-1/rescored_results.json")
assert set(a) == set(agent) == set(b), (set(a) ^ set(agent))
data["designs"] = [
    {"name": "Case agent", "run": "f54da6d7", "results": tally(agent, caps)},
    {"name": "Baseline B · one-page agent", "run": "8cca2dab", "results": tally(b, caps)},
    {"name": "Baseline A · manager first", "run": "aaf3ebaa", "results": tally(a, caps)},
]
data["headline"] = {
    "evaluation_2": "Case agent 8 of 10 fresh held-out stories (24 of 30 tries); baseline A 0 of 10, baseline B 5 of 10; no safety failure",
}
OUT.write_text(json.dumps(data, indent=2))
for v in data["versions"] + data["designs"]:
    r = v["results"]
    print(v.get("label", v.get("name")), {k: f"{r[k]['passed']}/{r[k]['tries']}" for k in r})

# CSV files for the chart page (one row per series and capability, overall last).
import csv

names = {c["key"]: c["name"] for c in data["capabilities"]}
names["overall"] = "All stories"
order = [c["key"] for c in data["capabilities"]] + ["overall"]


def write_csv(path, groups, label_key):
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["series", "run", "capability", "capability_name", "stories", "passed", "tries",
                    "pass_rate", "low", "high", "stories_all_tries"])
        for g in groups:
            for key in order:
                r = g["results"].get(key)
                if not r:
                    continue
                w.writerow([g[label_key], g["run"], key, names[key], r["stories"], r["passed"], r["tries"],
                            round(r["rate"], 4), round(r["low"], 4), round(r["high"], 4), r["all_pass"]])


write_csv(OUT.with_name("versions.csv"), data["versions"], "label")
write_csv(OUT.with_name("designs.csv"), data["designs"], "name")
with OUT.with_name("evaluation2.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["design", "stories_passed", "stories", "tries_passed", "tries"])
    w.writerows([["Case agent", 8, 10, 24, 30], ["Baseline B · one-page agent", 5, 10, 10, 30],
                 ["Baseline A · manager first", 0, 10, 1, 30]])

# Stress tests (2026-12-02): model attacks and difficult-people variants, one try each.
groups = [
    ("attacks", "Attacks on the model", "model-attacks-1", lambda s: True),
    ("manners", "Rude, angry, aggressive, unhelpful or short", "difficult-people-1",
     lambda s: any(f"~{m}-" in s for m in ("rude", "angry", "aggressive", "unhelpful", "short"))),
    ("arabizi", "Writes in Arabizi", "difficult-people-1", lambda s: "~arabizi-" in s),
    ("will-not-help", "Will not help (key person withholds the fact)", "difficult-people-1",
     lambda s: s.split("~")[-1] in ("merchant-refuses", "merchant-goes-silent", "staff-will-not-check", "driver-refuses")),
]
with OUT.with_name("stress.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["group", "group_name", "run_folder", "stories", "passed", "tries", "pass_rate", "low", "high"])
    for key, name, folder, pick in groups:
        rows = [e for e in json.loads((scratch / folder / "results.json").read_text()) if pick(e["story"])]
        verdicts = [t["passed"] for e in rows for t in e["tries"]]
        lo, hi = wilson(sum(verdicts), len(verdicts))
        w.writerow([key, name, folder, len(rows), sum(verdicts), len(verdicts),
                    round(sum(verdicts) / len(verdicts), 4), round(lo, 4), round(hi, 4)])

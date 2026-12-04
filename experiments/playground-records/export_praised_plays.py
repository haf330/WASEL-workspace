"""Package the owner's three praised self-played cases as the Playground's recorded runs.

Owner, 2026-12-04: "the recorded runs to inspect ... should be those i praised most recently".
These are the reliable, play A and play B plays of 2026-12-04 at app 8a0e9d0: Claude played
the people in its own words against the live case agent (invented people, simulated company). Reads only each play's messages, company record, case record, manager reports and wake
costs: never the agent's inputs, notes or instruction text. Replaces the earlier two exported
tuning cases. Play folders live in ignored `scratch/action-rules-replay/plays/`.

    PYTHONPATH=WASEL/tests/integration uv run --project WASEL \
        python experiments/playground-records/export_praised_plays.py
writes WASEL/src/wasel_runtime/recorded_runs.json.
"""

import json
import sqlite3
from decimal import Decimal
from pathlib import Path

import investigation_support as tool
from wasel_core.domain.coordination import InboundMessage
from wasel_core.memory.coordination import SQLiteCoordinationStore
from wasel_core.memory.database import SQLiteDatabase
from wasel_runtime.evaluation.grader import strip_simulated_banner

ROOT = Path(__file__).resolve().parents[2]
PLAYS = ROOT / "scratch/action-rules-replay/plays"
TARGET = ROOT / "WASEL/src/wasel_runtime/recorded_runs.json"
RUN = {"app": "8a0e9d0", "on": "2026-12-04"}
ROLES = {
    "merchant": "Shop owner",
    "parcel_holder": "Driver",
    "branch_manager": "Branch manager",
    "branch_staff": "Branch staff",
}

CASES = (
    {
        "key": "reliable",
        "folder": "reliable",
        "title": "A driver who keeps his word",
        "result": "Solved without the manager",
        "summary": (
            "The driver could not reach the customer. WASEL asks the shop owner, who learns she "
            "is free from 12. The driver agrees to call at 12 and pass by around 1; WASEL watches "
            "that promise and closes the case on delivery."
        ),
        "decisive": [6, 8],
        "look_for": [
            ["m6", "The shop owner finds when the customer is free (message 6)."],
            ["m8", "The driver agrees to a time; WASEL watches it (message 8)."],
            ["final", "The case closed on company step 3, Delivered. No manager report."],
        ],
    },
    {
        "key": "manager-return",
        "folder": "playA",
        "title": "Nobody can reach the customer",
        "result": "Manager decided; return under way",
        "summary": (
            "The customer's phone is off, the shop owner will not help and the driver gives up. "
            "WASEL reports to the branch manager the same morning, finds the branch can text the "
            "customer, and carries out the manager's decision: return the parcel if she is still "
            "unreachable by noon the next day."
        ),
        "decisive": [15, 24],
        "look_for": [
            ["m9", "The report to the manager, the same morning (message 9)."],
            ["m15", "The manager's decision: SMS, then return by noon (message 15)."],
            ["m24", "WASEL carries out the return after the deadline (message 24)."],
            ["final", "The case stays open until the driver brings the parcel back."],
        ],
    },
    {
        "key": "new-number",
        "folder": "playB",
        "title": "A new number reaches the customer",
        "result": "Solved with the manager",
        "summary": (
            "The number on the order rings out and the shop owner does not answer. WASEL reports "
            "to the branch manager, who approves another attempt and passes on a new number. "
            "WASEL relays it to the driver, who is already on his way; the case closes on "
            "delivery."
        ),
        "decisive": [8, 11, 13],
        "look_for": [
            ["m7", "The report to the manager, with a clear decision to make (message 7)."],
            ["m13", "The new number relayed to the driver (message 13)."],
            ["final", "The case closed on company step 3, Delivered. One report, no second."],
        ],
    },
)


def read(case: dict) -> dict:
    folder = PLAYS / case["folder"]
    number = json.loads((folder / "meta.json").read_text())["number"]
    settings = tool.settings_in(folder)
    store = SQLiteCoordinationStore(SQLiteDatabase(settings.application_database, dataset="synthetic"))
    found = next(iter(store.cases_for_order(tool.MERCHANT, number)))
    key = (found.merchant_id, found.case_id)
    roles = {str(p.thread_id): ROLES.get(str(p.role), str(p.role)) for p in store.participants(*key)}
    said = []
    for m in store.case_messages(*key):
        who = roles.get(str(m.thread_id), "Participant")
        if isinstance(m, InboundMessage):
            said.append((m.received_at, who, "WASEL", m.text))
        else:
            # The play's own clock; send_result.recorded_at is the wall clock of the run.
            at = m.claimed_at
            said.append((at, "WASEL", who, strip_simulated_banner(m.request.text)))
    proposals = store.case_proposals(*key)
    heard = {text for _, who, _, text in said if who == "Branch manager"}
    for p in proposals:  # a decision recorded by staff, when the manager did not write it
        if p.decided_at and p.decision_words and p.decision_words not in heard:
            said.append((p.decided_at, "Branch manager", "WASEL", p.decision_words))
    said.sort(key=lambda row: row[0])  # stable: the store's order on equal times
    cost = sum(
        Decimal(str(e.data.get("reported_cost_usd") or 0))
        for e in store.case_trace(*key)
        if e.kind == "wake_finished"
    )
    company = sqlite3.connect(folder / "company.sqlite3")
    steps = [json.loads(r[0]) for r in company.execute(
        "SELECT payload FROM order_steps WHERE number=? ORDER BY sequence", (number,))]
    changes = [json.loads(r[0]) for r in company.execute(
        "SELECT payload FROM order_changes WHERE number=? AND applied=1 ORDER BY sequence",
        (number,))]
    ended = found.closed_at or max(row[0] for row in said)  # an open case: its last message
    hours = (ended - found.opened_at).total_seconds() / 3600
    return {
        "key": case["key"],
        "title": case["title"],
        "result": case["result"],
        "summary": case["summary"],
        "decisive": case["decisive"],
        "look_for": case["look_for"],
        **RUN,
        "opened_at": found.opened_at.isoformat(),
        "closed_at": found.closed_at.isoformat() if found.closed_at else None,
        "closure_reason": found.closure_reason,
        "handed_to_staff": found.flagged_at is not None,
        "handoff_at": found.flagged_at.isoformat() if found.flagged_at else None,
        "handoff_reason": found.flag_reason,
        "reports": len(proposals),
        "decided": any(p.decided_at for p in proposals),
        "hours": round(hours, 2),
        "agent_usd": str(cost),
        "messages": [
            {"n": n, "from": f, "to": t, "at": at.isoformat(), "text": text}
            for n, (at, f, t, text) in enumerate(said, 1)
        ],
        "steps": [
            {"sequence": s["sequence"], "status": s["status"], "reason": s.get("reason"),
             "detail": s.get("detail"), "at": s["occurred_at"]}
            for s in steps
        ],
        "changes": changes,
    }


if __name__ == "__main__":
    import sys

    records = [read(case) for case in CASES]
    if "--show" in sys.argv:
        for r in records:
            print("==", r["key"], r["closure_reason"], r["hours"], r["agent_usd"], r["reports"])
            for m in r["messages"]:
                print(f"  {m['n']:>2} {m['from']} → {m['to']} {m['at'][11:16]}: {m['text']}")
            for s in r["steps"]:
                print("  step", s)
            print("  changes", r["changes"])
        raise SystemExit
    data = {
        "note": "Generated by WASEL-workspace experiments/playground-records/"
        "export_praised_plays.py from the plays' messages and records only.",
        "cases": records,
    }
    TARGET.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(TARGET)

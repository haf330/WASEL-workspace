"""Alert drill on the local simulator (operations monitoring plan step 6; owner, 2026-12-03).

Causes each alert once on purpose on a local simulator service, then checks every rule in
`deploy/grafana/monitoring.toml` against the service's own numbers (`monitoring.local_alerts`),
the same numbers the service sends to Grafana each minute. Records when each rule fired, how
long the check took, and what the page showed. Offline: scripted models, a stand-in judge, no
paid call, nothing sent to Grafana (the drill does not load rules into the Grafana stack).

Run from the app folder:

    uv run --no-sync pytest -q -s -p no:cacheprovider ../experiments/alert-drill/test_alert_drill.py

The record is written to `../scratch/alert-drill/drill.json` (ignored); the summary is in
`latest/alert_drill_2026-12-03.md`.
"""

import json
import sys
import time
from datetime import UTC, datetime, timedelta
from pathlib import Path
from uuid import uuid4

APP = Path(__file__).resolve().parents[2] / "WASEL"
sys.path[:0] = [str(APP / "tests"), str(APP / "tests" / "integration")]

from test_monitoring_quality import StandInJudge  # noqa: E402
from test_service_coordination import world  # noqa: E402, F401  (fixture)
from test_spaces import client  # noqa: E402

from wasel_core.domain.coordination import CaseDeadline, CoordinationCase  # noqa: E402
from wasel_core.domain.messaging import MessageRecipient  # noqa: E402
from wasel_core.memory.coordination import SQLiteCoordinationStore  # noqa: E402
from wasel_runtime import (  # noqa: E402
    case_sample,
    grafana,
    monitoring,
    quality_signals,
    releases,
    spaces,
    targets,
)

OUT = APP.parent / "scratch" / "alert-drill" / "drill.json"


def test_alert_drill(world, monkeypatch, tmp_path):  # noqa: F811
    service = world.service
    spec = grafana.load()
    store = SQLiteCoordinationStore(service.database)
    web = client(service)
    now = service.clock()
    fingerprint = service.version["fingerprint"]
    releases.release(service, actor="Drill", override=True, reason="drill: local simulator",
                     agent_version="0.1", note="Drill release")  # fmt: skip
    extra: dict = {}
    record = []

    def check(step: str, cause: str, expect: set[str], page: str = "", said: str = ""):
        started = time.perf_counter()
        numbers = monitoring.service_numbers(service) | extra
        found = monitoring.local_alerts(numbers, spec)
        took = time.perf_counter() - started
        firing = {a["key"] for a in found if a["firing"]}
        shown = ""
        if page:
            text = web.get(page).text
            shown = said if said in text else f"NOT FOUND: {said}"
        record.append({
            "step": step, "cause": cause, "at": datetime.now(UTC).isoformat(timespec="seconds"),
            "checked_in_s": round(took, 3), "expected": sorted(expect),
            "firing": sorted(firing), "fired": sorted(expect & firing),
            "missing": sorted(expect - firing), "page": page, "page_shows": shown,
        })  # fmt: skip
        return firing

    def opened(number: str, trigger: str = "delay", at=None) -> CoordinationCase:
        case = store.open_case(CoordinationCase(
            merchant_id="shop", company_order_number=number, trigger=trigger,
            trigger_reference=number, opened_at=at or now))[0]  # fmt: skip
        store.trace(case, "wake_started", at or now, version=fingerprint)
        return case

    # 0. A worker stopped: the service's workers are not started yet.
    check("worker stopped", "service built but its workers not started", {"worker-stopped"})
    monkeypatch.setattr(monitoring, "service_numbers", _with_workers(monitoring.service_numbers))
    base = check("baseline", "workers counted as running", set())

    # 1. A case waits for a person for 3 hours.
    waiting = opened("DRILL-1", at=now - timedelta(hours=4))
    store.flag_case("shop", waiting.case_id, reason="Driver unreachable",
                    at=now - timedelta(hours=3))  # fmt: skip
    check("needs you waiting", "flagged a case 3 hours ago", {"needs-you-waiting"},
          "/operations", "DRILL-1")  # fmt: skip

    # 2. An agent check 45 minutes overdue.
    late = opened("DRILL-2")
    thread = store.thread_for(
        MessageRecipient(channel="whatsapp", recipient_reference="synthetic:drill-driver"), at=now
    )
    store.add_participant("shop", late.case_id, thread.thread_id, "parcel_holder", at=now)
    store.schedule_deadline("shop", CaseDeadline(
        case_id=late.case_id, kind="reminder", thread_id=thread.thread_id,
        due_at=now - timedelta(minutes=45), created_at=now - timedelta(hours=1)))  # fmt: skip
    check("checks overdue", "a check due 45 minutes ago", {"checks-overdue"},
          "/operations", "Overdue")  # fmt: skip

    # 3. A message that broke a rule reached a person.
    broke = opened("DRILL-3")
    store.add_participant("shop", broke.case_id, thread.thread_id, "parcel_holder", at=now)
    message, _ = store.claim_outbound(thread.thread_id, (("shop", broke.case_id),),
                                      "DRILL-3: The parcel holder will call you back.",
                                      dedupe_key=str(uuid4()), at=now)  # fmt: skip
    store.mark_outbound_sent(message.message_id, actor="drill", at=now)
    check("rule broken", "a sent message with a system label", {"rule-broken"},
          "/operations/quality", "DRILL-3")  # fmt: skip

    # 4. A stuck case.
    stuck = opened("DRILL-4")
    store.flag_case("shop", stuck.case_id, reason="agent_stalled", at=now)
    check("cases stuck", "a case flagged as stalled", {"cases-stuck"},
          "/operations/quality", "DRILL-4")  # fmt: skip

    # 5. A message claimed but never sent.
    store.claim_outbound(thread.thread_id, (("shop", late.case_id),), "DRILL-2: Any news?",
                         dedupe_key=str(uuid4()), at=now - timedelta(minutes=30))  # fmt: skip
    check("messages unsent", "a message claimed and not sent", {"messages-unsent"})

    # 6. Slow replies: spans written to a span file, read as the service reads them.
    from test_insights import Spans

    spans = Spans(tmp_path / "spans.sqlite3")
    spans.at = int((now - timedelta(hours=5)).timestamp() * 1e9)
    for n in range(60):
        spans.add("burst_turn", 40_000 if n < 20 else 1_000, layer="conversation")
    spans.at = int((now - timedelta(minutes=20)).timestamp() * 1e9)
    for _ in range(10):
        spans.add("burst_turn", 40_000, layer="conversation")
    extra["targets"] = targets.windows(tmp_path / "spans.sqlite3", None, now)
    check("targets burning", "slow replies over 6 hours and in the last hour",
          {"target-fast-burn", "target-burning", "target-missed"})  # fmt: skip
    extra.pop("targets")

    # 7. Quality drift: a stand-in judge fails 6 closed hand-offs (always sampled).
    closed = []
    for n in range(6):
        case = opened(f"DRILL-Q{n}", at=now - timedelta(hours=8))
        store.flag_case("shop", case.case_id, reason="Handed to staff", at=now - timedelta(hours=7))
        store.close_case("shop", case.case_id, closed_by="agent", reason="company step done",
                         at=now - timedelta(hours=6 - n))  # fmt: skip
        closed.append(case)
    members = [StandInJudge("fail", faults=["6"]) for _ in range(3)]
    graded = case_sample.grade(service, members, now=service.clock())
    check("quality drift", f"stand-in judge failed {graded['graded']} sampled cases",
          {"quality-drift"}, "/operations/quality", "More than 10 points below")  # fmt: skip

    # 8. Judge trust: the recorded 13 of 15 is below 90% (already true).
    check("judge trust", "the last measured agreement (13 of 15)", {"judge-trust"},
          "/operations/quality", "87% agreement")  # fmt: skip

    # 9. Case mix: the tuning set is read without its delay stories.
    real = quality_signals.tuning_mix()
    without = real | {"kinds": real["kinds"] - type(real["kinds"])({"delay": 10_000})}
    monkeypatch.setattr(quality_signals, "tuning_mix", lambda: without)
    check("case mix moved", "tuning set read without delay stories", {"case-mix-moved"},
          "/operations/quality", "Not in tuning")  # fmt: skip
    monkeypatch.setattr(quality_signals, "tuning_mix", lambda: real)

    # 10. Cost per solved case over target 3 days in a row.
    for day in range(3):
        case = opened(f"DRILL-C{day}", at=now - timedelta(days=day, hours=2))
        store.close_case("shop", case.case_id, closed_by="agent", reason="company step done",
                         at=now - timedelta(days=day, hours=1))  # fmt: skip
    monkeypatch.setattr(spaces, "_cost_by_case",
                        lambda path, start, end: _expensive(service))  # fmt: skip
    check("cost per solved", "every case charged USD 0.50", {"cost-per-solved"},
          "/operations/outcomes", "Cost per solved case")  # fmt: skip

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"made": datetime.now(UTC).isoformat(timespec="seconds"),
                               "baseline_firing": sorted(base), "steps": record},
                              indent=1) + "\n", encoding="utf-8")  # fmt: skip
    for step in record:
        print(f"{step['step']}: fired {step['fired']} missing {step['missing']} "
              f"in {step['checked_in_s']} s; page: {step['page_shows']!r}")  # fmt: skip
    assert all(not s["missing"] for s in record), [s for s in record if s["missing"]]


def _with_workers(real):
    def numbers(service):
        found = real(service)
        found["workers"] = {k: 1 for k in found["workers"]}
        return found

    return numbers


def _expensive(service):
    from collections import defaultdict
    from decimal import Decimal

    with service.database.transaction() as db:
        ids = [r[0] for r in db.execute("SELECT case_id FROM coordination_cases")]
    return defaultdict(Decimal, {i: Decimal("0.5") for i in ids})

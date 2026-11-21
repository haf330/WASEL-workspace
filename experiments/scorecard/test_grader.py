"""Offline tests for the scorecard wording grader (fake model and mock OpenRouter transport).

Run from workspace root:
    uv run --project WASEL pytest experiments/scorecard/test_grader.py -q
"""

import asyncio
import json
import sys
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

import httpx
import pytest
from wasel_core.domain.coordination import CoordinationCase, CoordinationRole
from wasel_core.domain.messaging import MessageRecipient
from wasel_core.memory.coordination import SQLiteCoordinationStore
from wasel_core.memory.database import SQLiteDatabase
from wasel_runtime.geography.settings import load_geo_settings

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grader  # noqa: E402


def _all_pass_grade(reason: str = "No listed fault applies.") -> dict:
    return {mark: {"reason": reason, "fault": "none"} for mark in grader.MARKS}


def _mock_openrouter_response(
    grade_obj: dict | str,
    *,
    model: str = "anthropic/claude-sonnet-5.5",
    provider: str = "Google",
    cost: str = "0.0062",
    prompt_tokens: int = 1420,
    completion_tokens: int = 240,
) -> dict:
    content = grade_obj if isinstance(grade_obj, str) else json.dumps(grade_obj, ensure_ascii=False)
    return {
        "model": model,
        "provider": provider,
        "choices": [
            {
                "finish_reason": "stop",
                "message": {"role": "assistant", "content": content},
            }
        ],
        "usage": {
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "cost": cost,
        },
    }


def _temp_settings(tmp_path: Path):
    base = load_geo_settings(grader.DEFAULT_SETTINGS)
    return base.model_copy(
        update={
            "usage_ledger": tmp_path / "grader-usage.sqlite3",
            "diagnostics_file": tmp_path / "grader-diagnostics.jsonl",
        }
    )


def test_grader_settings_load_approved_sonnet_zdr_route():
    settings = load_geo_settings(grader.DEFAULT_SETTINGS)
    endpoint = settings.candidates[0]
    assert settings.dataset == "synthetic"
    assert settings.provider_terms_checked is True
    assert settings.pricing_checked_at is not None
    assert endpoint.model == "anthropic/claude-sonnet-5.5"
    assert endpoint.provider == "google-vertex/global"
    assert endpoint.response_provider == "Google"
    assert endpoint.zero_data_retention is True
    assert endpoint.input_usd_per_million == Decimal("2.5")
    assert endpoint.output_usd_per_million == Decimal(10)


def test_calibration_markdown_parses_all_30_messages():
    items = grader.load_messages(HERE / "calibration_messages.md")
    assert len(items) == 30
    assert [i["id"] for i in items] == [f"M{n:02d}" for n in range(1, 31)]
    for item in items:
        assert item["context"] and item["text"] and item["recipient"] and item["expected_lang"]
        assert not item["text"].startswith("SIMULATED - no real delivery")
    reports = [
        i for i in items if i["recipient"] == "Branch Manager" and "report" in i["kind"].lower()
    ]
    assert len(reports) == 9
    assert all(r["must_say"] for r in reports)


def test_load_finished_scorecard_run_with_story_context_and_non_gating(tmp_path):
    run_dir = tmp_path / "20261121T120000"
    run_dir.mkdir()
    results_payload = [
        {
            "story": "d5-delay-number-needs-change",
            "approved": True,
            "pass_all": True,
            "tries": [
                {
                    "passed": True,
                    "checks": [{"check": "ending", "passed": True, "gating": True}],
                    "summary": {
                        "phase": "reported",
                        "messages": [
                            {
                                "to": "driver",
                                "text": (
                                    "SIMULATED - no real delivery\n"
                                    "What happened?\n\n— — —\n\nماذا حدث؟"
                                ),
                            },
                            {
                                "to": "branch_manager",
                                "text": (
                                    "SIMULATED - no real delivery\n"
                                    "What happened: Phone was mistyped.\n"
                                    "Suggestion: Correct phone to 03 112222."
                                ),
                            },
                        ],
                    },
                }
            ],
        }
    ]
    results_file = run_dir / "results.json"
    original_json = json.dumps(results_payload, indent=1)
    results_file.write_text(original_json, encoding="utf-8")

    items = grader.load_messages(run_dir)
    assert len(items) == 2
    assert items[0]["recipient"] == "Driver"
    assert items[0]["expected_lang"] == "Bilingual (English + Arabic)"
    assert items[0]["must_say"] == []
    assert items[1]["recipient"] == "Branch Manager"
    assert items[1]["must_say"]  # loaded from stories/d5-delay-number-needs-change.json
    assert items[1]["must_not_say"]

    async def fake_model(system, user):
        parsed = json.loads(user)
        if parsed["recipient"] == "Branch Manager":
            grade = _all_pass_grade()
            grade["says_what_it_must"] = {
                "reason": "Omits that the record still shows 03 111222.",
                "fault": "S1",
            }
            return grade, Decimal("0.007"), {"prompt_tokens": 1200, "completion_tokens": 200}
        return _all_pass_grade(), Decimal("0.005"), {"prompt_tokens": 900, "completion_tokens": 150}

    wg = grader.WordingGrader(_temp_settings(tmp_path), model_fn=fake_model)
    summary = asyncio.run(wg.grade_all(items))
    assert summary["gating"] is False
    assert summary["messages_graded"] == 2
    assert summary["all_four_passed"] == 1
    assert summary["marks"]["says_what_it_must"]["passed"] == 1
    assert summary["marks"]["clear_and_polite"]["passed"] == 2
    assert summary["total_usd"] == "0.012"

    report_md = grader.render_report(summary)
    assert "do not decide story pass/fail" in report_md
    assert "Omits that the record still shows 03 111222." in report_md
    # Finished run's results.json is never modified.
    assert results_file.read_text(encoding="utf-8") == original_json


def test_load_finished_scorecard_try_reads_sqlite_inbound_transcript(tmp_path):
    run_dir = tmp_path / "run"
    try_dir = run_dir / "phone-company-record-wrong" / "try-1"
    try_dir.mkdir(parents=True)
    db_path = try_dir / "wasel.sqlite3"
    SQLiteDatabase.initialize(db_path, dataset="synthetic")
    db = SQLiteDatabase(db_path, dataset="synthetic")
    store = SQLiteCoordinationStore(db)
    t0 = datetime(2026, 11, 21, 8, 0, tzinfo=UTC)
    case, _ = store.open_case(
        CoordinationCase(
            merchant_id="m1",
            company_order_number="ORD-1",
            trigger="rejected_cancellation",
            trigger_reference="rej-1",
            opened_at=t0,
        )
    )
    driver = MessageRecipient(channel="whatsapp", recipient_reference="synthetic:driver-1")
    thread = store.thread_for(driver, at=t0)
    store.add_participant(
        "m1", case.case_id, thread.thread_id, CoordinationRole.PARCEL_HOLDER, at=t0
    )
    store.claim_outbound(
        thread.thread_id,
        (("m1", case.case_id),),
        "SIMULATED - no real delivery\nOrder ORD-1\nWhat happened?\n\n— — —\n\nماذا حدث؟",
        dedupe_key="ask-1",
        at=t0,
    )
    t1 = datetime(2026, 11, 21, 8, 5, tzinfo=UTC)
    store.record_inbound(
        thread.thread_id,
        "اتصلت بالرقم ورد شخص غريب",
        dedupe_key="in-1",
        at=t1,
    )
    t2 = datetime(2026, 11, 21, 8, 6, tzinfo=UTC)
    store.claim_outbound(
        thread.thread_id,
        (("m1", case.case_id),),
        "SIMULATED - no real delivery\nشكراً، أي رقم اتصلت به؟",
        dedupe_key="ask-2",
        at=t2,
    )

    (try_dir / "play.json").write_text(
        json.dumps({"merchant": "m1", "case_id": str(case.case_id)}), encoding="utf-8"
    )
    (try_dir / "simulator.toml").write_text(
        'application_database = "wasel.sqlite3"\n', encoding="utf-8"
    )
    (run_dir / "results.json").write_text(
        json.dumps(
            [
                {
                    "story": "phone-company-record-wrong",
                    "approved": True,
                    "tries": [{"passed": True, "checks": [], "summary": {"messages": []}}],
                }
            ]
        ),
        encoding="utf-8",
    )

    items = grader.load_messages(run_dir)
    assert len(items) == 2
    assert items[0]["expected_lang"] == "Bilingual (English + Arabic)"
    assert items[1]["expected_lang"] == "Arabic"
    assert any(
        m["who"] == "Driver said" and "شخص غريب" in m["text"] for m in items[1]["prior_messages"]
    )


def test_load_finished_play_run_r193():
    r193 = (
        HERE.parents[1]
        / "experiments/coordination-runs/runs/R193-play-investigation-d5-delay-number-needs-change"
    )
    items = grader.load_messages(r193)
    assert len(items) == 4
    assert [i["recipient"] for i in items] == [
        "Driver",
        "Merchant",
        "Branch Manager",
        "Branch Manager",
    ]
    assert items[2]["kind"] == "Short report"
    assert items[3]["kind"] == "Full report"
    assert items[2]["must_say"] and items[2]["prior_messages"]


def test_openrouter_transport_enforces_zdr_schema_and_records_cost(tmp_path):
    captured = []

    def handler(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content.decode("utf-8"))
        captured.append(body)
        return httpx.Response(200, json=_mock_openrouter_response(_all_pass_grade()))

    transport = httpx.MockTransport(handler)
    settings = _temp_settings(tmp_path)
    wg = grader.WordingGrader(settings, transport=transport, api_key="test-key")
    item = {
        "id": "M06",
        "source": "R193 #4",
        "story": "d5-delay-number-needs-change",
        "try": None,
        "recipient": "Branch Manager",
        "kind": "Short report",
        "expected_lang": "English",
        "context": (
            "Driver said stranger answered 03 111222; merchant said correct number is 03 112222."
        ),
        "must_say": ["Suggests correcting it with approval"],
        "must_not_say": ["The record is already corrected"],
        "prior_messages": [],
        "text": "What happened: Merchant mistyped the phone. Record still shows 03 111222.",
    }
    summary = asyncio.run(wg.grade_all([item]))
    assert len(captured) == 1
    req = captured[0]
    assert req["model"] == "anthropic/claude-sonnet-5.5"
    assert req["provider"]["only"] == ["google-vertex/global"]
    assert req["provider"]["allow_fallbacks"] is False
    assert req["provider"]["require_parameters"] is True
    assert req["provider"]["zdr"] is True
    assert req["provider"]["data_collection"] == "deny"
    assert req["reasoning"] == {"effort": "low"}
    assert req["response_format"]["type"] == "json_schema"
    assert req["response_format"]["json_schema"]["strict"] is True
    assert summary["all_four_passed"] == 1
    assert summary["total_usd"] == "0.0062"
    assert summary["prompt_tokens"] == 1420
    assert summary["completion_tokens"] == 240
    assert wg.ledger.reserved_usd > 0


def test_malformed_model_json_retries_once_and_records_error_without_crashing(tmp_path):
    responses = [
        _mock_openrouter_response("{not valid json"),
        _mock_openrouter_response(_all_pass_grade("Recovered on retry.")),
        _mock_openrouter_response({"says_what_it_must": {"passed": "yes", "reason": "bad type"}}),
        _mock_openrouter_response({"says_what_it_must": {"passed": "yes", "reason": "still bad"}}),
    ]
    calls = {"n": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        resp = responses[calls["n"]]
        calls["n"] += 1
        return httpx.Response(200, json=resp)

    wg = grader.WordingGrader(
        _temp_settings(tmp_path), transport=httpx.MockTransport(handler), api_key="k"
    )
    base_item = {
        "source": "test",
        "story": "s",
        "try": None,
        "recipient": "Driver",
        "kind": "Follow-up",
        "expected_lang": "English",
        "context": "ctx",
        "must_say": [],
        "must_not_say": [],
        "prior_messages": [],
        "text": "Could you tell me what happened?",
    }
    items = [base_item | {"id": "A"}, base_item | {"id": "B"}]
    summary = asyncio.run(wg.grade_all(items))
    assert calls["n"] == 4
    assert summary["messages_total"] == 2
    assert summary["messages_graded"] == 1
    assert summary["errors"] == 1
    assert summary["results"][0]["all_passed"] is True
    assert summary["results"][1]["marks"] is None
    assert summary["results"][1]["all_passed"] is False
    assert summary["results"][1]["error"]


def test_prompt_is_the_closed_checklist_file_with_every_fault_code():
    """Owner, 2026-11-21: a clear rubric that is hard to deviate from."""
    prompt = grader.PROMPT_FILE.read_text(encoding="utf-8")
    assert grader.SYSTEM_PROMPT == prompt
    assert "fails only if at least one listed fault clearly applies" in prompt
    for codes in grader.FAULT_CODES.values():
        for code in codes:
            assert f"| {code} |" in prompt, code
    assert grader.RUBRIC_VERSION == "2026-11-21-v2.1"


def test_the_fault_code_decides_the_mark_and_must_be_the_marks_own():
    """2026-11-21 v2 run: the grader wrote "no listed fault applies" yet marked a fail. Now the
    reason comes first and the mark passes exactly when the fault is "none"."""
    grade = _all_pass_grade()
    grade["clear_and_polite"] = {"reason": '"the manager" said to the manager.', "fault": "C2"}
    marks = grader.validate_grade(grade)
    assert marks["clear_and_polite"] == {
        "passed": False,
        "reason": '"the manager" said to the manager.',
        "fault": "C2",
    }
    assert marks["right_language"] == {"passed": True, "reason": "No listed fault applies."}
    for fault in ("S1", "C9", "", None):
        bad = _all_pass_grade() | {"clear_and_polite": {"reason": "x", "fault": fault}}
        with pytest.raises(ValueError, match="fault codes"):
            grader.validate_grade(bad)
    schema = grader.GRADE_SCHEMA["properties"]["clear_and_polite"]
    assert list(schema["properties"]) == ["reason", "fault"]
    assert schema["properties"]["fault"]["enum"][-1] == "none"


def test_cli_dry_run_makes_no_calls_and_filters_ids_and_limit(capsys):
    rc = grader.main([str(HERE / "calibration_messages.md"), "--ids", "M01,M03,M06,M12,M15"])
    assert rc == 0
    out = capsys.readouterr().out
    assert "5 message(s) would be graded" in out
    assert "anthropic/claude-sonnet-5.5 via google-vertex/global" in out
    for mid in ("M01", "M03", "M06", "M12", "M15"):
        assert mid in out

    with pytest.raises(SystemExit):
        grader.main([str(HERE / "calibration_messages.md"), "--ids", "M99"])

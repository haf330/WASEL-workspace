"""Offline checks with synthetic areas and a scripted model; no network or company data."""

import asyncio
import json
from decimal import Decimal
from types import SimpleNamespace

import pytest
from company_search import Area, CompanySearch, skeleton, tokens
from loop import resolve
from score import classify


@pytest.mark.parametrize("google_enabled", [True, False])
def test_current_runner_records_ablation_mode_and_excludes_google_findings(
    monkeypatch, google_enabled
):
    import run
    from wasel_core.domain.geographic_resolution import CompanyGeoSnapshot
    from wasel_core.geography.execution import UsageAllowance

    instances = []

    class Runtime:
        def __init__(self, settings, *, google_places_enabled):
            instances.append(google_places_enabled)
            self.reference = SimpleNamespace(
                snapshot_for=lambda order: CompanyGeoSnapshot(
                    source_references=("fixture",),
                    scope_description="Synthetic",
                    coverage_complete=False,
                    mapping_version="fixture",
                )
            )
            self.geography_settings = SimpleNamespace(
                google_request_upper_usd=Decimal(".017")
            )

        async def resolve_with_context(self, request, *, diagnostics, trace):
            diagnostics(
                {
                    "model_attempts": 1,
                    "evidence_http_requests": 0,
                    "events": [{"kind": "road_conflict_guard"}],
                }
            )
            trace(
                {
                    "kind": "tool_loop_step",
                    "action": "google_place",
                    "query": "Synthetic",
                    "observation": {"places": ["must not persist"]},
                }
            )
            result = SimpleNamespace(
                status=SimpleNamespace(value="unresolved"),
                locality=None,
                route_id=None,
                reasons=[],
            )
            return result, request.company_geography

    monkeypatch.setattr(run, "IntakeGeography", Runtime)
    monkeypatch.setattr(run.IntakeGeographySettings, "load", lambda path: None)
    records = []
    asyncio.run(
        run.run_current(
            [{"reference": "fixture", "original_address": "Synthetic"}],
            1,
            UsageAllowance(),
            records.append,
            google_enabled=google_enabled,
        )
    )
    assert instances == [google_enabled]
    assert records[0]["google_enabled"] is google_enabled
    assert records[0]["google_http_requests"] == 0
    assert records[0]["road_conflict_guard_rejections"] == 1
    assert records[0]["google_request_upper_usd"] == "0.017"
    assert "must not persist" not in json.dumps(records)


def test_google_off_is_rejected_for_the_legacy_experiment_before_credentials(
    monkeypatch,
):
    import run

    monkeypatch.setattr("sys.argv", ["run.py", "loop", "--no-google"])
    monkeypatch.setattr(
        run, "load_credentials_file", lambda path: pytest.fail("no credentials read")
    )
    with pytest.raises(SystemExit, match="2"):
        run.main()


def test_saved_trace_keeps_locality_and_scope_but_excludes_google_findings():
    from run import safe_trace

    record = safe_trace(
        {
            "kind": "tool_loop_step",
            "action": "google_place",
            "query": "Local landmark",
            "locality": "Stated town",
            "observation": {
                "places": [{"name": "private Google content"}],
                "query": "Local landmark",
                "locality_context": "Stated town",
                "scope": "Interpret against the stated locality",
            },
        }
    )
    assert (
        record["locality"] == record["observation"]["locality_context"] == "Stated town"
    )
    assert record["observation"]["scope"] == "Interpret against the stated locality"
    assert "private Google content" not in json.dumps(record)
    company = safe_trace(
        {
            "action": "search_company",
            "observation": {"results": [{"area": "Fixture", "match": "name_mention"}]},
        }
    )
    assert company["observation"]["results"][0]["match"] == "name_mention"


AREAS = [
    Area("Achrafiye - الاشرفية", "Beirut", "R1", "East", "row-1"),
    Area("El Achrafiye - أشرفية المية ومية", "Sour", "R9", "South", "row-2"),
    Area("Jounieh Kaslik - جونيه كسليك", "Keserwan", "R4", "North", "row-3"),
    Area("Hazmiye - حازمية", "Beirut", "R8", "Baabda", "row-4"),
    Area("Dahr Broummana - ضهر برمانا", "Maten", "R3", "Hills", "row-5"),
    Area("Broumana - برمانا المتن", "Maten", "R5", "Metn", "row-6"),
]
SEARCH = CompanySearch(AREAS)


def labels(query):
    return [hit.area.label for hit in SEARCH.search(query)]


def test_spelling_variants_share_a_skeleton():
    assert skeleton("achrafieh") == skeleton("achrafiye") == skeleton("ashrafieh")
    assert tokens("الحازمية") == ["حازميه"]
    assert tokens("El Hazmiye") == ["hazmiye"]


def test_search_finds_spelling_article_and_partial_name():
    assert labels("Achrafieh")[0] == "Achrafiye - الاشرفية"
    assert labels("الحازمية")[0] == "Hazmiye - حازمية"
    assert labels("Kaslik") == ["Jounieh Kaslik - جونيه كسليك"]


def test_whole_name_spelling_outranks_longer_label():
    assert labels("Broummana")[0] == "Broumana - برمانا المتن"


def scripted(*turns):
    replies = iter(json.dumps({"thought": "t", **turn}) for turn in turns)

    async def complete(messages):
        return next(replies)

    return complete


async def no_google(query):
    raise AssertionError("google not expected")


def run(*turns, google=no_google):
    return asyncio.run(resolve("address", scripted(*turns), SEARCH, google))


def test_finish_takes_route_from_the_searched_area():
    result = run(
        {"action": "search_company", "query": "Achrafieh"},
        {"action": "finish", "status": "resolved", "area": "Achrafiye - الاشرفية"},
    )
    assert (result["status"], result["route"]) == ("resolved", "R1")


def test_unsearched_area_is_refused_and_model_can_recover():
    result = run(
        {"action": "finish", "status": "resolved", "area": "Achrafiye - الاشرفية"},
        {"action": "search_company", "query": "Achrafieh"},
        {"action": "finish", "status": "resolved", "area": "Achrafiye - الاشرفية"},
    )
    assert result["status"] == "resolved"
    assert "error" in result["steps"][0]["observation"]


def test_only_the_first_of_several_actions_is_used():
    first = json.dumps(
        {"thought": "t", "action": "search_company", "query": "Achrafieh"}
    )
    guess = json.dumps({"thought": "t", "action": "finish", "status": "unresolved"})
    replies = iter(
        [
            first + "\n\n" + guess,
            json.dumps(
                {
                    "thought": "t",
                    "action": "finish",
                    "status": "resolved",
                    "area": "Achrafiye - الاشرفية",
                }
            ),
        ]
    )
    seen_messages = []

    async def complete(messages):
        seen_messages.append(list(messages))
        return next(replies)

    result = asyncio.run(resolve("address", complete, SEARCH, no_google))
    assert result["status"] == "resolved"
    assert result["steps"][0]["discarded_extra_output"] is True
    assert '"unresolved"' not in seen_messages[1][2]["content"]


def test_invalid_json_and_step_limit_fail_safely():
    async def garbage(messages):
        return "not json"

    result = asyncio.run(resolve("address", garbage, SEARCH, no_google, max_steps=3))
    assert result["status"] == "failed"


def test_google_results_are_passed_back_and_limited():
    calls = []

    async def google(query):
        calls.append(query)
        return [{"name": "Hotel", "areas": ["locality: Broummana"]}]

    result = run(
        {"action": "google_place", "query": "Printania Broummana"},
        {"action": "google_place", "query": "again"},
        {"action": "finish", "status": "unresolved"},
        google=google,
    )
    assert result["google_calls"] == 2 and calls == ["Printania Broummana", "again"]


def test_score_uses_route_and_acceptable_alternatives():
    case = {
        "expected": {"status": "resolved", "areas": ["A"], "route": "R1"},
        "also_acceptable": [{"status": "unresolved"}],
    }
    assert classify(case, {"status": "resolved", "route": "R1"}) == "correct"
    assert classify(case, {"status": "resolved", "route": "R2"}) == "wrong_route"
    assert classify(case, {"status": "unresolved"}) == "correct"
    assert (
        classify({"expected": case["expected"]}, {"status": "unresolved"}) == "missed"
    )
    assert classify(case, {"status": "failed"}) == "failed"

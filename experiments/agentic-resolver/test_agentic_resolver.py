"""Offline checks with synthetic areas and a scripted model; no network or company data."""

import asyncio
import json

from company_search import Area, CompanySearch, skeleton, tokens
from loop import resolve
from score import classify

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

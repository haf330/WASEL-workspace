"""Synthetic replays of model actions observed in live probes."""

import pytest
from end_to_end import Assessment, check


def match(source, field, mode="exact", origin="original"):
    return {"source": source, "field": field, "mode": mode, "origin": origin}


def selected():
    return Assessment(
        action="choose_candidate",
        candidate_reference="a",
        search_query=None,
        reason="test",
    )


def test_conflicting_original_area_clue_is_not_silently_accepted():
    options = [
        {"reference": "a", "matches": [match("المرج", "area")]},
        {"reference": "b", "matches": [match("Tripoli", "area")]},
    ]
    with pytest.raises(ValueError, match="conflicting_original_area"):
        check(selected(), options)


def test_shared_city_with_multiple_plausible_fuzzy_areas_is_not_silently_accepted():
    options = [
        {
            "reference": "a",
            "matches": [match("Riyaq", "old_city"), match("El Marf", "area", "fuzzy")],
        },
        {
            "reference": "b",
            "matches": [match("Riyaq", "old_city"), match("El Marf", "area", "fuzzy")],
        },
    ]
    with pytest.raises(ValueError, match="ambiguous_fuzzy_area"):
        check(selected(), options)


def test_conflict_outside_displayed_shortlist_is_still_checked():
    selected_candidate = {"reference": "a", "matches": [match("المرج", "area")]}
    hidden = {"matches": [match("Tripoli", "area")]}
    with pytest.raises(ValueError, match="conflicting_original_area"):
        check(selected(), [selected_candidate], [selected_candidate, hidden])


def test_broad_city_plus_single_fuzzy_district_is_not_automatically_rejected():
    selected_candidate = {
        "reference": "a",
        "matches": [
            match("Tripoli", "old_city"),
            match("Dam Wal Farez", "area", "fuzzy"),
        ],
    }
    city = {
        "reference": "b",
        "matches": [match("Tripoli", "area"), match("Tripoli", "old_city")],
    }
    assert check(selected(), [selected_candidate, city]).candidate_reference == "a"


def test_model_suggestions_do_not_create_independent_conflict():
    selected_candidate = {"reference": "a", "matches": [match("Riyaq", "old_city")]}
    suggested = {
        "reference": "b",
        "matches": [match("unrelated", "area", origin="model_suggestion")],
    }
    assert check(selected(), [selected_candidate, suggested]).candidate_reference == "a"


def test_invalid_model_format_gets_one_correction_and_returns_valid_action():
    import asyncio

    from end_to_end import parse_with_format_retry

    class Model:
        async def complete(self, messages, context):
            assert "required schema" in messages[-1]["content"]
            return Assessment(
                action="unresolved",
                candidate_reference=None,
                search_query=None,
                reason="uncertain",
            ).model_dump_json()

    class Context:
        def start_model(self):
            pass

    calls = {"model": 0}
    parsed = asyncio.run(
        parse_with_format_retry("invalid", Model(), Context(), [], calls)
    )
    assert parsed.action == "unresolved"
    assert calls["model"] == 1


def test_two_invalid_formats_produce_no_decision():
    import asyncio

    from end_to_end import parse_with_format_retry

    class Model:
        async def complete(self, messages, context):
            return "invalid again"

    class Context:
        def start_model(self):
            pass

    calls = {"model": 0}
    assert (
        asyncio.run(parse_with_format_retry("invalid", Model(), Context(), [], calls))
        is None
    )
    assert calls["model"] == 1

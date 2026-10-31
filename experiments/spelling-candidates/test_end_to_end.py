import pytest
from end_to_end import Assessment, check, google_area_clues, merge_results


def test_unknown_candidate_cannot_be_selected():
    decision = Assessment(
        action="choose_candidate",
        candidate_reference="unknown",
        search_query=None,
        reason="test",
    )
    with pytest.raises(ValueError, match="invalid_candidate"):
        check(decision, [{"reference": "known"}])


def test_floor_is_rejected_from_google_query():
    decision = Assessment(
        action="lookup",
        candidate_reference=None,
        search_query="Tripoli floor 3",
        reason="test",
    )
    with pytest.raises(ValueError, match="floor_in_search"):
        check(decision, [])


def test_google_place_text_only_generates_clue():
    records = [{"area": "Tripoli - طرابلس", "old_city": "Tripoli", "route": "Route"}]
    places = [
        {"displayName": {"text": "School"}, "formattedAddress": "Tripoli, Lebanon"}
    ]
    clues = google_area_clues(places, records)
    assert [x.source_text for x in clues] == ["Tripoli - طرابلس"]


def test_google_provenance_is_not_original():
    entry = {
        "area": "A",
        "old_city": "City",
        "route": "R",
        "matches": [{"origin": "original"}],
    }
    merged = merge_results([], [entry])
    assert merged[0]["matches"][0]["origin"] == "google_place_text"


def test_competing_exact_area_is_flagged_if_selected_record_cannot_explain_it():
    from end_to_end import conflicting_original_area_clues

    marj = {
        "matches": [
            {"origin": "original", "source": "المرج", "field": "area", "mode": "exact"}
        ]
    }
    tripoli = {
        "matches": [
            {
                "origin": "original",
                "source": "Tripoli",
                "field": "area",
                "mode": "exact",
            }
        ]
    }
    assert conflicting_original_area_clues(marj, [marj, tripoli]) == ["Tripoli"]


def test_city_context_explained_by_selected_record_is_not_a_conflict():
    from end_to_end import conflicting_original_area_clues

    district = {
        "matches": [
            {
                "origin": "original",
                "source": "Tripoli",
                "field": "old_city",
                "mode": "exact",
            }
        ]
    }
    city = {
        "matches": [
            {
                "origin": "original",
                "source": "Tripoli",
                "field": "area",
                "mode": "exact",
            }
        ]
    }
    assert conflicting_original_area_clues(district, [district, city]) == []

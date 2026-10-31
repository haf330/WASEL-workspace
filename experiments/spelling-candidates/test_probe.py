import pytest
from probe import ExtractedClue, Prepared, candidates, validate_prepared

RECORDS = [
    {"area": "El Marj - المرج", "old_city": "Riyaq", "route": "El Marj · Bar Elias"},
    {"area": "El Marji - مرج", "old_city": "Keserwan", "route": "Jbail"},
    {"area": "El Harf", "old_city": "Tripoli", "route": "Tripoli"},
]


def test_original_and_suggested_terms_have_distinct_provenance():
    prepared = Prepared(
        clues=[
            ExtractedClue(
                source_text="El Marf", kind="area", search_variants=["El Marj"]
            )
        ]
    )
    hits = candidates(prepared, RECORDS)
    marj = next(x for x in hits if x["area"] == "El Marj - المرج")
    assert any(
        m["origin"] == "original" and m["mode"] == "fuzzy" for m in marj["matches"]
    )
    assert any(
        m["origin"] == "model_suggestion" and m["mode"] == "exact"
        for m in marj["matches"]
    )
    assert len(hits) > 1  # Similarity is candidate discovery, never a choice.


def test_other_label_does_not_drop_uncertain_place():
    prepared = Prepared(
        clues=[ExtractedClue(source_text="El Marf", kind="other", search_variants=[])]
    )
    assert any(x["area"] == "El Marj - المرج" for x in candidates(prepared, RECORDS))


def test_floor_is_not_used_even_if_mislabeled():
    prepared = Prepared(
        clues=[
            ExtractedClue(
                source_text="floor 3", kind="area", search_variants=["El Marj"]
            )
        ]
    )
    assert candidates(prepared, RECORDS) == []


def test_fabricated_excerpts_are_rejected():
    raw = Prepared(
        clues=[ExtractedClue(source_text="El Marj", kind="area", search_variants=[])]
    ).model_dump_json()
    with pytest.raises(ValueError, match="clue_not_in_address"):
        validate_prepared("Riyaq, El Marf", raw)

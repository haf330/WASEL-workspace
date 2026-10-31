from cross_field import compare
from prototype import Clue, CompanyArea

RECORDS = [
    CompanyArea("El Marj - المرج", "Riyaq", "Bar Elias · El Marj", "Branch A"),
    CompanyArea("Other", "Riyaq", "Another route", "Branch A"),
    CompanyArea("Tripoli - طرابلس", "Tripoli", "Tripoli Route", "Branch B"),
]


def test_model_specific_label_for_old_city_does_not_block_area():
    result = compare(
        [
            Clue("Riyaq", "specific_area"),
            Clue("البقاع", "broad_area"),
            Clue("المرج", "specific_area"),
            Clue("طريق الكاسكادا مول", "landmark"),
        ],
        RECORDS,
    )
    assert result["action"] == "candidate"
    assert result["record"].area == "El Marj - المرج"
    assert result["evidence"][0]["matches"] == [
        {"clue": "Riyaq", "fields": ["old_city"]},
        {"clue": "المرج", "fields": ["area"]},
    ]


def test_unmatched_specific_clue_triggers_google_even_with_city_area():
    result = compare(
        [Clue("Tripoli", "broad_area"), Clue("Unknown Quarter", "specific_area")],
        RECORDS,
    )
    assert (result["action"], result["reason"]) == ("google", "unmatched_specific_clue")


def test_route_only_and_old_city_only_do_not_select_area():
    for clue in ("Bar Elias", "Riyaq"):
        result = compare([Clue(clue, "specific_area")], RECORDS)
        assert (result["action"], result["reason"]) == ("google", "no_area_match")


def test_single_area_name_can_be_candidate_without_broad_context():
    assert compare([Clue("Tripoli", "broad_area")], RECORDS)["action"] == "candidate"


def test_typo_alone_does_not_resolve():
    assert (
        compare(
            [Clue("Riyaq", "broad_area"), Clue("El Marf", "specific_area")], RECORDS
        )["action"]
        == "google"
    )


def test_conflicting_area_matches_require_investigation():
    result = compare(
        [Clue("المرج", "specific_area"), Clue("Tripoli", "broad_area")], RECORDS
    )
    assert (result["action"], result["reason"]) == ("google", "multiple_area_matches")


def test_same_area_text_different_context_uses_unique_context():
    records = [
        CompanyArea("Marj - المرج", "Riyaq", "A", "A"),
        CompanyArea("Marji - مرج", "Keserwan", "B", "B"),
    ]
    result = compare(
        [Clue("Riyaq", "specific_area"), Clue("المرج", "specific_area")], records
    )
    assert result["action"] == "candidate"
    assert result["record"].old_city == "Riyaq"


def test_same_area_text_without_context_remains_ambiguous():
    records = [
        CompanyArea("Marj - المرج", "Riyaq", "A", "A"),
        CompanyArea("Marji - مرج", "Keserwan", "B", "B"),
    ]
    result = compare([Clue("المرج", "specific_area")], records)
    assert result["reason"] == "multiple_area_matches"

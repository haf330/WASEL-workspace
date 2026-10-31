from prototype import Clue, CompanyArea, evaluate

RECORDS = [
    CompanyArea("El Marj - المرج", "Riyaq", "Route A", "Branch A"),
    CompanyArea("Another area", "Riyaq", "Route B", "Branch A"),
    CompanyArea("Tripoli - طرابلس", "Tripoli", "Route C", "Branch B"),
    CompanyArea("Dam Wal Farz - الضم و الفرز", "Tripoli", "Route D", "Branch B"),
]


def test_specific_area_wins_over_old_city_only():
    out = evaluate(
        [Clue("Riyaq", "broad_area"), Clue("المرج", "specific_area")], RECORDS
    )
    assert (out["action"], out["area"], out["route"]) == (
        "candidate",
        "El Marj - المرج",
        "Route A",
    )


def test_typo_alone_is_not_proof():
    assert (
        evaluate(
            [Clue("Riyaq", "broad_area"), Clue("El Marf", "specific_area")], RECORDS
        )["reason"]
        == "unmatched_specific_area"
    )


def test_typo_can_support_independently_exact_specific_area():
    out = evaluate(
        [
            Clue("Riyaq", "broad_area"),
            Clue("El Marf", "specific_area"),
            Clue("المرج", "specific_area"),
        ],
        RECORDS,
    )
    assert (out["action"], out["area"]) == ("candidate", "El Marj - المرج")


def test_unknown_specific_neighborhood_does_not_collapse_to_city():
    assert (
        evaluate(
            [Clue("Tripoli", "broad_area"), Clue("Unknown Quarter", "specific_area")],
            RECORDS,
        )["reason"]
        == "unmatched_specific_area"
    )


def test_conflicting_specific_areas_need_evidence():
    assert (
        evaluate(
            [Clue("المرج", "specific_area"), Clue("Dam Wal Farz", "specific_area")],
            RECORDS,
        )["reason"]
        == "conflicting_specific_areas"
    )


def test_broad_city_without_specific_is_not_enough_in_this_sketch():
    assert (
        evaluate([Clue("Tripoli", "broad_area")], RECORDS)["reason"]
        == "no_specific_area"
    )


def test_duplicate_area_names_with_no_context_are_ambiguous():
    records = [
        CompanyArea("Marj", "A", "One", "A"),
        CompanyArea("Marj", "B", "Two", "B"),
    ]
    assert (
        evaluate([Clue("Marj", "specific_area")], records)["reason"]
        == "ambiguous_candidates"
    )

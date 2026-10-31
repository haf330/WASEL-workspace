from google_fallback import place_clues
from prototype import CompanyArea


def test_company_area_in_google_address_is_candidate_clue_not_assignment():
    records = [CompanyArea("Tripoli - طرابلس", "Tripoli", "Route A", "Branch A")]
    places = [
        {
            "displayName": {"text": "Example School"},
            "formattedAddress": "Tripoli, Lebanon",
        }
    ]
    found = place_clues(places, records)
    assert [(clue.text, clue.kind) for clue in found] == [
        ("Tripoli - طرابلس", "specific_area")
    ]


def test_similar_place_name_is_not_exact_match():
    records = [
        CompanyArea("Dam Wal Farz - الضم و الفرز", "Tripoli", "Route A", "Branch A")
    ]
    places = [
        {"displayName": {"text": "Dam w Farez"}, "formattedAddress": "Tripoli, Lebanon"}
    ]
    assert place_clues(places, records) == []

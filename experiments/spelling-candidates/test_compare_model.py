import pytest
from compare_model import Decision, check_decision, shortlist


def test_model_cannot_choose_unknown_candidate():
    result = Decision(
        action="choose_candidate",
        candidate_reference="missing",
        reason="test",
        evidence=[],
    )
    with pytest.raises(ValueError, match="unknown_candidate"):
        check_decision(result.model_dump_json(), [{"reference": "candidate-1"}])


def test_more_evidence_cannot_carry_a_selection():
    result = Decision(
        action="more_evidence",
        candidate_reference="candidate-1",
        reason="test",
        evidence=[],
    )
    with pytest.raises(ValueError, match="unexpected_candidate"):
        check_decision(result.model_dump_json(), [{"reference": "candidate-1"}])


def test_shortlist_reports_truncation_and_prioritizes_distinct_original_sources():
    values = [
        {
            "area": "A",
            "old_city": "City",
            "matches": [
                {"field": "area", "source": "X", "origin": "original", "mode": "exact"}
            ],
        },
        {
            "area": "B",
            "old_city": "City",
            "matches": [
                {"field": "area", "source": "X", "origin": "original", "mode": "fuzzy"},
                {
                    "field": "old_city",
                    "source": "Y",
                    "origin": "original",
                    "mode": "exact",
                },
            ],
        },
    ]
    result, count = shortlist(values, cap=1)
    assert count == 2
    assert result[0]["area"] == "B"

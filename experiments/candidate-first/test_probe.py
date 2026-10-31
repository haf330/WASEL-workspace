from types import SimpleNamespace

from probe import find_candidates


def reference():
    def item(name, route):
        return {"normal": SimpleNamespace(reference=name, route_name=route)}

    return SimpleNamespace(
        groups={
            ("Riyaq", "El Marj - المرج"): item("marj", "Bar Elias · El Marj"),
            ("Riyaq", "Aaiha"): item("aaiha", "Rachaiya"),
            ("Elsewhere", "Other"): item("other", "El Marj · Somewhere"),
        }
    )


def test_specific_area_ranks_above_context_or_route_only():
    candidates, count = find_candidates(reference(), "Riyaq, المرج")
    assert count == 2
    assert candidates[0]["reference"] == "marj"
    assert candidates[0]["matched_fields"] == ["area", "old_city"]
    assert candidates[1]["matched_fields"] == ["old_city"]


def test_route_field_is_searchable_without_area_match():
    candidates, count = find_candidates(reference(), "Somewhere")
    assert count == 1
    assert candidates[0]["reference"] == "other"
    assert candidates[0]["matched_fields"] == ["route_name"]


def test_limit_does_not_hide_total_matches():
    candidates, count = find_candidates(reference(), "Riyaq", limit=1)
    assert len(candidates) == 1
    assert count == 2

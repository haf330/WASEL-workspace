"""Experimental company-field comparison, not a production route resolver."""

import re

from prototype import equal_name, similar_name


def compare(clues, records):
    """Compare each geographic clue to every field; labels are only review hints."""
    geographic = [c for c in clues if c.kind != "other"]
    evidence = []
    for record in records:
        fields = []
        for clue in geographic:
            matched = []
            if equal_name(clue.text, record.area):
                matched.append("area")
            if equal_name(clue.text, record.old_city):
                matched.append("old_city")
            if any(
                equal_name(clue.text, part)
                for part in re.split(r"\s*·\s*", record.route)
            ):
                matched.append("route")
            if matched:
                fields.append({"clue": clue.text, "fields": matched})
        if fields:
            evidence.append({"record": record, "matches": fields})
    area_candidates = [
        e for e in evidence if any("area" in m["fields"] for m in e["matches"])
    ]
    if not area_candidates:
        return {"action": "google", "reason": "no_area_match", "evidence": evidence}
    if len(area_candidates) > 1:
        area_clues = [
            {m["clue"] for m in e["matches"] if "area" in m["fields"]}
            for e in area_candidates
        ]
        city_matches = [
            e
            for e in area_candidates
            if any("old_city" in m["fields"] for m in e["matches"])
        ]
        # Same matched area text plus one matching context may disambiguate;
        # different area clues still need more investigation.
        if (
            all(names == area_clues[0] for names in area_clues)
            and len(city_matches) == 1
        ):
            area_candidates = city_matches
        else:
            return {
                "action": "google",
                "reason": "multiple_area_matches",
                "evidence": evidence,
            }
    selected = area_candidates[0]["record"]
    # Unmatched specific clues might indicate a narrower place; fuzzy can only
    # corroborate an area independently identified by another exact clue.
    for clue in geographic:
        if clue.kind != "specific_area":
            continue
        represented = any(m["clue"] == clue.text for m in area_candidates[0]["matches"])
        if not represented and not similar_name(clue.text, selected.area):
            return {
                "action": "google",
                "reason": "unmatched_specific_clue",
                "evidence": evidence,
            }
    return {"action": "candidate", "record": selected, "evidence": evidence}

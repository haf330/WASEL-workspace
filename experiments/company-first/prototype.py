"""Offline company-first decision sketch using pre-classified synthetic clues.

This does not replace model extraction, search, or the live resolver.
"""

from dataclasses import dataclass
from difflib import SequenceMatcher

from wasel_runtime.routing_reference import name_variants, normalized


@dataclass(frozen=True)
class CompanyArea:
    area: str
    old_city: str
    route: str
    branch: str


@dataclass(frozen=True)
class Clue:
    text: str
    kind: str


def equal_name(left, right):
    return bool(
        {normalized(x) for x in name_variants(left)}
        & {normalized(x) for x in name_variants(right)}
    )


def similar_name(left, right):
    return any(
        min(len(a), len(b)) >= 5 and SequenceMatcher(None, a, b).ratio() >= 0.8
        for a in (normalized(x) for x in name_variants(left))
        for b in (normalized(x) for x in name_variants(right))
    )


def evaluate(clues, records):
    """Only a unique exact specific-area match with consistent context can proceed."""
    specific = [c for c in clues if c.kind == "specific_area"]
    broad = [c for c in clues if c.kind == "broad_area"]
    if not specific:
        return {"action": "google", "reason": "no_specific_area"}
    matches = [[r for r in records if equal_name(c.text, r.area)] for c in specific]
    exact_matches = [items for items in matches if items]
    if not exact_matches:
        return {"action": "google", "reason": "unmatched_specific_area"}
    common = [r for r in records if all(r in items for items in exact_matches)]
    if not common:
        return {"action": "google", "reason": "conflicting_specific_areas"}
    unmatched = [
        clue for clue, items in zip(specific, matches, strict=True) if not items
    ]
    # Fuzzy text can corroborate an exact match; it cannot select a record alone.
    if unmatched:
        common = [
            r for r in common if all(similar_name(c.text, r.area) for c in unmatched)
        ]
        if not common:
            return {"action": "google", "reason": "unmatched_specific_area"}
    if broad:
        common = [
            r for r in common if any(equal_name(c.text, r.old_city) for c in broad)
        ]
        if not common:
            return {"action": "google", "reason": "context_mismatch"}
    if len(common) != 1:
        return {"action": "google", "reason": "ambiguous_candidates"}
    return {
        "action": "candidate",
        "area": common[0].area,
        "route": common[0].route,
        "branch": common[0].branch,
    }

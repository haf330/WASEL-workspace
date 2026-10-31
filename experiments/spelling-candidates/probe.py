"""Synthetic spelling candidate experiment; suggestions are not corrected addresses."""

import asyncio
import json
import re
from difflib import SequenceMatcher
from pathlib import Path
from typing import Literal

import httpx
from pydantic import BaseModel, Field, ValidationError
from wasel_core.geography.execution import EvaluationContext, UsageAllowance
from wasel_core.geography.resolver import FLOOR_DETAIL
from wasel_runtime.geography.http import JsonHTTP
from wasel_runtime.geography.openrouter import OpenRouterModel
from wasel_runtime.geography.settings import (
    credentials,
    load_credentials_file,
    load_geo_settings,
)
from wasel_runtime.intake_geography import IntakeGeographySettings
from wasel_runtime.routing_reference import RoutingReference, name_variants, normalized

ROOT = Path(__file__).resolve().parents[2]
CASES = {
    "corroborated": "Riyaq, El Marf, المرج, near Cascada, floor 3",
    "typo_only": "Riyaq, El Marf",
    "district": "Tripoli, Dam Wal Farez, near school, floor 2",
}


class ExtractedClue(BaseModel):
    source_text: str
    kind: Literal["area", "street", "landmark", "other"]
    search_variants: list[str] = Field(max_length=4)


class Prepared(BaseModel):
    clues: list[ExtractedClue] = Field(max_length=20)


def validate_prepared(address, raw):
    prepared = Prepared.model_validate_json(raw)
    for clue in prepared.clues:
        if not clue.source_text.strip() or clue.source_text not in address:
            raise ValueError("clue_not_in_address")
        if any(not x.strip() or len(x) > 100 for x in clue.search_variants):
            raise ValueError("invalid_search_variant")
    return prepared


def candidates(prepared, records):
    """Return untrusted retrieval evidence; never make a delivery decision."""
    result = []
    for record in records:
        matched = []
        fields = {
            "area": [record["area"]],
            "old_city": [record["old_city"]],
            "route": re.split(r"\s*·\s*", record["route"]),
        }
        for clue in prepared.clues:
            # Keep uncertain excerpts available for local matching; exclude known
            # floor details even if the model classified them incorrectly.
            if FLOOR_DETAIL.search(clue.source_text):
                continue
            terms = [(clue.source_text, "original")] + [
                (x, "model_suggestion") for x in clue.search_variants
            ]
            for term, origin in terms:
                value = normalized(term)
                if len(value) < 4:
                    continue
                for field, names in fields.items():
                    for name in names:
                        for alias in name_variants(name):
                            target = normalized(alias)
                            if not target:
                                continue
                            if value == target:
                                mode = "exact"
                            elif (
                                min(len(value), len(target)) >= 5
                                and SequenceMatcher(None, value, target).ratio() >= 0.8
                            ):
                                mode = "fuzzy"
                            else:
                                continue
                            entry = {
                                "source": clue.source_text,
                                "term": term,
                                "origin": origin,
                                "field": field,
                                "mode": mode,
                            }
                            if entry not in matched:
                                matched.append(entry)
                            break
        if matched:
            result.append({**record, "matches": matched})
    return result


def load_records():
    settings = IntakeGeographySettings.load(ROOT / "WASEL/examples/routing-intake.toml")
    reference = RoutingReference.load(settings.routing_data, settings.policy)
    return [
        {"area": area, "old_city": city, "route": sv["normal"].route_name}
        for (city, area), sv in reference.groups.items()
    ]


async def run():
    load_credentials_file(ROOT / "WASEL/.env")
    key, _ = credentials()
    settings = load_geo_settings(ROOT / "WASEL/examples/geography-luna.toml")
    allowance = UsageAllowance()
    records = load_records()
    async with httpx.AsyncClient(trust_env=False, follow_redirects=False) as client:
        model = OpenRouterModel(
            JsonHTTP(client),
            key,
            settings.candidates[0],
            schema=Prepared.model_json_schema(),
        )
        for name, address in CASES.items():
            ctx = EvaluationContext(settings.limits, allowance)
            messages = [
                {
                    "role": "system",
                    "content": (
                        "Extract exact original address excerpts as clues. For geographic clues, suggest only plausible "
                        "alternate spellings or transliterations as search terms. They are unverified hypotheses, not "
                        "address corrections. Mark floor or apartment details other and give them no search variants. "
                        "Never invent landmarks or erase the original. Return the required JSON schema."
                    ),
                },
                {
                    "role": "user",
                    "content": json.dumps({"address": address}, ensure_ascii=False),
                },
            ]
            ctx.start_model()
            raw = await model.complete(messages, ctx)
            print("CASE", name, "ADDRESS", address, flush=True)
            try:
                prepared = validate_prepared(address, raw)
            except (ValidationError, ValueError) as error:
                print("INVALID", type(error).__name__, raw[:2000], flush=True)
                continue
            print("PREPARED", prepared.model_dump_json(), flush=True)
            matches = candidates(prepared, records)
            useful = [
                m for m in matches if any(x["field"] == "area" for x in m["matches"])
            ]
            print("COUNTS", len(matches), "area_matches", len(useful), flush=True)
            for item in useful[:12]:
                print("CANDIDATE", json.dumps(item, ensure_ascii=False), flush=True)
        print("MODEL RESERVATIONS", allowance.reserved_usd, flush=True)


if __name__ == "__main__":
    asyncio.run(run())

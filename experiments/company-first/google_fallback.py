"""Synthetic company-first Google Places and model probe; not product behavior."""

import argparse
import asyncio
import json
from pathlib import Path

import httpx
from cross_field import compare
from prototype import Clue, CompanyArea
from pydantic import ValidationError
from wasel_core.geography.execution import EvaluationContext, UsageAllowance
from wasel_core.geography.resolver import parse_reasoning_turn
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
    "typo": (
        "Riyaq, El Marf",
        [Clue("Riyaq", "broad_area"), Clue("El Marf", "specific_area")],
    ),
    "district": (
        "Tripoli, Dam Wal Farz, near the school",
        [
            Clue("Tripoli", "broad_area"),
            Clue("Dam Wal Farz", "specific_area"),
            Clue("near the school", "landmark"),
        ],
    ),
}


def local_records():
    settings = IntakeGeographySettings.load(ROOT / "WASEL/examples/routing-intake.toml")
    reference = RoutingReference.load(settings.routing_data, settings.policy)
    return [
        CompanyArea(
            area, city, services["normal"].route_name, services["normal"].branch_name
        )
        for (city, area), services in reference.groups.items()
    ]


def place_clues(places, records):
    """Find exact company-area names in returned place names/addresses; not proof of destination."""
    names = set()
    for place in places:
        text = normalized(
            " ".join(
                [
                    place.get("displayName", {}).get("text", ""),
                    place.get("formattedAddress", ""),
                ]
            )
        )
        for record in records:
            if any(
                len(n) >= 3 and " " + n + " " in " " + text + " "
                for n in map(normalized, name_variants(record.area))
            ):
                names.add(record.area)
    return [Clue(name, "specific_area") for name in sorted(names)]


async def run(case):
    load_credentials_file(ROOT / "WASEL/.env")
    model_key, google_key = credentials()
    settings = load_geo_settings(ROOT / "WASEL/examples/geography-luna.toml")
    records = local_records()
    address, clues = CASES[case]
    first = compare(clues, records)
    print(
        "ADDRESS", address, "INITIAL", first["action"], first.get("reason"), flush=True
    )
    if first["action"] != "google":
        print(
            "NO FALLBACK: initial company comparison selected a candidate", flush=True
        )
        return
    allowance = UsageAllowance()
    async with httpx.AsyncClient(
        trust_env=False, follow_redirects=False, timeout=20
    ) as client:
        print("GOOGLE SEARCH", address, flush=True)
        response = await client.post(
            "https://places.googleapis.com/v1/places:searchText",
            headers={
                "X-Goog-Api-Key": google_key,
                "X-Goog-FieldMask": "places.id,places.displayName,places.formattedAddress,places.location,places.googleMapsUri,places.types",
            },
            json={"textQuery": address + ", Lebanon", "maxResultCount": 5},
        )
        print("GOOGLE STATUS", response.status_code, flush=True)
        if response.status_code != 200:
            print(
                "GOOGLE ERROR",
                response.json().get("error", {}).get("status", "unknown"),
            )
            return
        places = response.json().get("places", [])
        for place in places:
            print("PLACE", json.dumps(place, ensure_ascii=False), flush=True)
        discovered = place_clues(places, records)
        print("COMPANY AREA NAMES IN RESULTS", [c.text for c in discovered], flush=True)
        second = compare(clues + discovered, records)
        print("RECHECK", second["action"], second.get("reason"), flush=True)
        area_hits = [
            e
            for e in second["evidence"]
            if any("area" in m["fields"] for m in e["matches"])
        ]
        candidates = [
            {
                "reference": "company-" + str(i + 1),
                "area": e["record"].area,
                "old_city": e["record"].old_city,
                "route": e["record"].route,
                "branch": e["record"].branch,
                "matches": e["matches"],
            }
            for i, e in enumerate(area_hits[:8])
        ]
        print("CANDIDATES", json.dumps(candidates, ensure_ascii=False), flush=True)
        model = OpenRouterModel(JsonHTTP(client), model_key, settings.candidates[0])
        context = EvaluationContext(settings.limits, allowance)
        messages = [
            {
                "role": "system",
                "content": (
                    "Assess geographic evidence for an invented delivery address. Return exactly one JSON action. "
                    "Place names may be landmarks, not the delivery location, and company matches and proximity do not "
                    "prove coverage. If more evidence is needed use action lookup with a focused query. "
                    "Otherwise finish unresolved unless the evidence supports the chosen company area. "
                    "Do not invent company identifiers or facts."
                ),
            },
            {
                "role": "user",
                "content": json.dumps(
                    {
                        "address": address,
                        "places": places,
                        "company_candidates": candidates,
                    },
                    ensure_ascii=False,
                ),
            },
        ]
        for attempt in range(3):
            context.start_model()
            raw = await model.complete(messages, context)
            try:
                turn, _ = parse_reasoning_turn(raw)
            except ValidationError:
                print("INVALID MODEL RESPONSE", raw[:3000], flush=True)
                if attempt != 0:
                    break
                messages.extend(
                    [
                        {"role": "assistant", "content": raw},
                        {
                            "role": "user",
                            "content": "Return exactly one valid lookup or finish action. Do not include clues in a lookup.",
                        },
                    ]
                )
                continue
            print("MODEL", turn.model_dump_json(), flush=True)
            if turn.action != "lookup" or not turn.query or attempt == 2:
                break
            print("FOLLOWUP QUERY", turn.query, flush=True)
            followup = await client.post(
                "https://places.googleapis.com/v1/places:searchText",
                headers={
                    "X-Goog-Api-Key": google_key,
                    "X-Goog-FieldMask": "places.id,places.displayName,places.formattedAddress,places.location,places.googleMapsUri,places.types",
                },
                json={"textQuery": turn.query + ", Lebanon", "maxResultCount": 5},
            )
            print("FOLLOWUP STATUS", followup.status_code, flush=True)
            if followup.status_code != 200:
                break
            found = followup.json().get("places", [])
            print("FOLLOWUP PLACES", json.dumps(found, ensure_ascii=False), flush=True)
            messages.extend(
                [
                    {"role": "assistant", "content": raw},
                    {
                        "role": "user",
                        "content": json.dumps(
                            {"followup_places": found}, ensure_ascii=False
                        ),
                    },
                ]
            )
        print("SEPARATE MODEL RESERVED", allowance.reserved_usd, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", choices=CASES, required=True)
    args = parser.parse_args()
    asyncio.run(run(args.case))

"""Manual Places API capability probe; no WASEL ledger or product changes."""

import argparse
import asyncio
import json
from pathlib import Path

import httpx
from wasel_runtime.geography.settings import credentials, load_credentials_file

ROOT = Path(__file__).resolve().parents[2]
CASES = {
    "marj": "ChIJy-WI8AczHxURrjsT_61vuVI",
    "tripoli": "ChIJ1X2yYaH2IRURZLRsawFOcEI",
}


async def run(case, search_text):
    load_credentials_file(ROOT / "WASEL/.env")
    _, key = credentials()
    base_headers = {"X-Goog-Api-Key": key}
    async with httpx.AsyncClient(
        trust_env=False, follow_redirects=False, timeout=20
    ) as client:
        print("CALL 1 place details", flush=True)
        response = await client.get(
            "https://places.googleapis.com/v1/places/" + CASES[case],
            headers=base_headers
            | {"X-Goog-FieldMask": "id,displayName,formattedAddress,location,types"},
        )
        print("STATUS", response.status_code, flush=True)
        if response.status_code != 200:
            print("ERROR", response.json().get("error", {}).get("status", "unknown"))
            return
        place = response.json()
        print("ANCHOR", json.dumps(place, ensure_ascii=False), flush=True)
        if "location" not in place:
            print("STOP anchor has no coordinates")
            return
        print("CALL 2 nearby search", flush=True)
        response = await client.post(
            "https://places.googleapis.com/v1/places:searchNearby",
            headers=base_headers
            | {
                "X-Goog-FieldMask": "places.id,places.displayName,places.formattedAddress,places.location,places.types"
            },
            json={
                "maxResultCount": 20,
                "rankPreference": "DISTANCE",
                "locationRestriction": {
                    "circle": {"center": place["location"], "radius": 500}
                },
            },
        )
        print("STATUS", response.status_code, flush=True)
        if response.status_code != 200:
            print("ERROR", response.json().get("error", {}).get("status", "unknown"))
            return
        places = response.json().get("places", [])
        print("COUNT", len(places), flush=True)
        for item in places:
            print("PLACE", json.dumps(item, ensure_ascii=False), flush=True)
        if search_text:
            print("CALL 3 location-biased text search", flush=True)
            response = await client.post(
                "https://places.googleapis.com/v1/places:searchText",
                headers=base_headers
                | {
                    "X-Goog-FieldMask": "places.id,places.displayName,places.formattedAddress,places.location,places.types"
                },
                json={
                    "textQuery": search_text,
                    "locationBias": {
                        "circle": {"center": place["location"], "radius": 10000}
                    },
                },
            )
            print("STATUS", response.status_code, flush=True)
            if response.status_code == 200:
                for item in response.json().get("places", []):
                    print(
                        "TEXT PLACE", json.dumps(item, ensure_ascii=False), flush=True
                    )
            else:
                print(
                    "ERROR", response.json().get("error", {}).get("status", "unknown")
                )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", required=True, choices=CASES)
    parser.add_argument("--search-text", help="Optional nearby text query")
    args = parser.parse_args()
    asyncio.run(run(args.case, args.search_text))

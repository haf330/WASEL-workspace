"""Live synthetic company-first experiment; never submits or changes product orders."""

import argparse
import asyncio
import json
from pathlib import Path
from typing import Literal

import httpx
from compare_model import shortlist
from probe import ExtractedClue, Prepared, candidates, load_records, validate_prepared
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
from wasel_runtime.routing_reference import name_variants, normalized

ROOT = Path(__file__).resolve().parents[2]
CASES = {
    "marj": "Riyaq, El Marf, المرج, near Cascada, floor 3",
    "typo": "Riyaq, El Marf",
    "conflict": "Tripoli, المرج, near Cascada",
    "district": "Tripoli, Dam Wal Farez, near school, floor 2",
    "unlisted": "Tripoli, Hay Al Ward, near the bakery",
}


class Assessment(BaseModel):
    action: Literal["choose_candidate", "lookup", "unresolved"]
    candidate_reference: str | None
    search_query: str | None
    reason: str = Field(max_length=1200)


def check(assessment, options, all_candidates=None):
    refs = {o["reference"] for o in options}
    if assessment.action == "choose_candidate":
        if (
            assessment.candidate_reference not in refs
            or assessment.search_query is not None
        ):
            raise ValueError("invalid_candidate")
        selected = next(
            o for o in options if o["reference"] == assessment.candidate_reference
        )
        pool = all_candidates if all_candidates is not None else options
        if conflicting_original_area_clues(selected, pool):
            raise ValueError("conflicting_original_area")
        if ambiguous_fuzzy_area(selected, pool):
            raise ValueError("ambiguous_fuzzy_area")
    elif assessment.action == "lookup":
        if assessment.candidate_reference is not None or not assessment.search_query:
            raise ValueError("invalid_lookup")
        if FLOOR_DETAIL.search(assessment.search_query):
            raise ValueError("floor_in_search")
    elif (
        assessment.candidate_reference is not None
        or assessment.search_query is not None
    ):
        raise ValueError("invalid_unresolved")
    return assessment


def conflicting_original_area_clues(selected, options):
    """Detect an exact original area clue unexplained by the chosen record."""
    explained = {m["source"] for m in selected["matches"] if m["origin"] == "original"}
    return sorted(
        {
            m["source"]
            for option in options
            for m in option["matches"]
            if m["origin"] == "original"
            and m["field"] == "area"
            and m["mode"] == "exact"
            and m["source"] not in explained
        }
    )


def ambiguous_fuzzy_area(selected, options):
    """Flag alternatives sharing an exact context and the same fuzzy area clue."""
    original = [m for m in selected["matches"] if m["origin"] == "original"]
    if any(m["field"] == "area" and m["mode"] == "exact" for m in original):
        return False
    weak = {
        m["source"] for m in original if m["field"] == "area" and m["mode"] == "fuzzy"
    }
    context = {
        m["source"]
        for m in original
        if m["field"] == "old_city" and m["mode"] == "exact"
    }
    if not weak or not context:
        return False
    for option in options:
        if option is selected or option.get("matches") is selected.get("matches"):
            continue
        other = [m for m in option["matches"] if m["origin"] == "original"]
        other_weak = {
            m["source"] for m in other if m["field"] == "area" and m["mode"] == "fuzzy"
        }
        other_context = {
            m["source"]
            for m in other
            if m["field"] == "old_city" and m["mode"] == "exact"
        }
        if weak & other_weak and context & other_context:
            return True
    return False


async def parse_with_format_retry(raw, judge_model, ctx, messages, calls):
    """Retry a malformed response once; never retry a rejected selection here."""
    try:
        return Assessment.model_validate_json(raw)
    except ValidationError:
        print("MODEL FORMAT correction requested", flush=True)
        ctx.start_model()
        calls["model"] += 1
        messages = [
            *messages,
            {"role": "assistant", "content": raw},
            {
                "role": "user",
                "content": "Return one object in the required schema, with action, candidate_reference, search_query and reason. Use null for unused fields.",
            },
        ]
        corrected = await judge_model.complete(messages, ctx)
        try:
            return Assessment.model_validate_json(corrected)
        except ValidationError:
            return None


def google_area_clues(places, records):
    """Candidate discovery only: nearby place addresses do not prove area coverage."""
    found = set()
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
                for n in map(normalized, name_variants(record["area"]))
            ):
                found.add(record["area"])
    return [
        ExtractedClue(source_text=name, kind="area", search_variants=[])
        for name in sorted(found)
    ]


def merge_results(original, google):
    merged = {(x["area"], x["old_city"], x["route"]): x for x in original}
    for entry in google:
        key = (entry["area"], entry["old_city"], entry["route"])
        for match in entry["matches"]:
            match["origin"] = "google_place_text"
        if key in merged:
            merged[key]["matches"].extend(entry["matches"])
        else:
            merged[key] = entry
    return list(merged.values())


async def run(case):
    load_credentials_file(ROOT / "WASEL/.env")
    model_key, google_key = credentials()
    settings = load_geo_settings(ROOT / "WASEL/examples/geography-luna.toml")
    allowance = UsageAllowance()
    records = load_records()
    address = CASES[case]
    calls = {"model": 0, "google": 0}
    async with httpx.AsyncClient(
        trust_env=False, follow_redirects=False, timeout=20
    ) as client:
        http = JsonHTTP(client)
        prep_model = OpenRouterModel(
            http, model_key, settings.candidates[0], schema=Prepared.model_json_schema()
        )
        judge_model = OpenRouterModel(
            http,
            model_key,
            settings.candidates[0],
            schema=Assessment.model_json_schema(),
        )
        ctx = EvaluationContext(settings.limits, allowance)
        ctx.start_model()
        calls["model"] += 1
        raw = await prep_model.complete(
            [
                {
                    "role": "system",
                    "content": "Extract exact original excerpts. Suggest plausible alternate spellings only as unverified search terms. Mark floors other. Do not invent address text.",
                },
                {
                    "role": "user",
                    "content": json.dumps({"address": address}, ensure_ascii=False),
                },
            ],
            ctx,
        )
        print("CASE", case, "ADDRESS", address, flush=True)
        try:
            prepared = validate_prepared(address, raw)
        except (ValidationError, ValueError):
            print("INVALID PREPARATION", raw[:1500], flush=True)
            return
        print("PREPARED", prepared.model_dump_json(), flush=True)
        original = candidates(prepared, records)
        combined = original
        google_evidence = []
        for step in range(3):
            options, total = shortlist(combined)
            print("CANDIDATES", json.dumps(options, ensure_ascii=False), flush=True)
            print("AREA MATCHES", total, "SHOWN", len(options), flush=True)
            ctx.start_model()
            calls["model"] += 1
            prompt = (
                "Assess this address against company candidates and any Google place findings. "
                "Model spelling suggestions and fuzzy matches are hypotheses, not independent evidence. "
                "Use all original clues together. A landmark absent from company records alone is not a conflict. "
                "A broad city does not explain an unknown specific clue; conflicts require further evidence. "
                "Google place results may be landmarks and cannot alone prove company area coverage. "
                "If evidence supports an area choose its exact supplied reference; if useful search is needed, "
                "request a concise Google Places text query with location context and no floor or recipient details. "
                "If evidence remains insufficient or a search returned nothing useful, return unresolved. "
                "Do not invent identifiers. Report exactly one action."
            )
            user = {
                "address": address,
                "prepared": prepared.model_dump(mode="json"),
                "candidates": options,
                "total_candidates": total,
                "google_evidence": google_evidence,
            }
            messages = [
                {"role": "system", "content": prompt},
                {"role": "user", "content": json.dumps(user, ensure_ascii=False)},
            ]
            raw = await judge_model.complete(messages, ctx)
            parsed = await parse_with_format_retry(
                raw, judge_model, ctx, messages, calls
            )
            if parsed is None:
                print(
                    "FINAL unresolved: invalid model format after correction",
                    flush=True,
                )
                break
            try:
                decision = check(parsed, options, combined)
            except ValueError as error:
                print("FINAL unresolved: validation", str(error)[:200], flush=True)
                break
            print("DECISION", decision.model_dump_json(), flush=True)
            if decision.action == "choose_candidate":
                item = next(
                    x for x in options if x["reference"] == decision.candidate_reference
                )
                print(
                    "SELECTED",
                    item["area"],
                    "OLD CITY",
                    item["old_city"],
                    "ROUTE",
                    item["route"],
                    flush=True,
                )
                break
            if decision.action == "unresolved" or step == 2:
                print("FINAL unresolved", flush=True)
                break
            print("GOOGLE QUERY", decision.search_query, flush=True)
            calls["google"] += 1
            response = await client.post(
                "https://places.googleapis.com/v1/places:searchText",
                headers={
                    "X-Goog-Api-Key": google_key,
                    "X-Goog-FieldMask": "places.id,places.displayName,places.formattedAddress,places.location,places.googleMapsUri,places.types",
                },
                json={
                    "textQuery": decision.search_query + ", Lebanon",
                    "maxResultCount": 5,
                },
            )
            print("GOOGLE STATUS", response.status_code, flush=True)
            if response.status_code != 200:
                print("FINAL unresolved: provider failed", flush=True)
                break
            places = response.json().get("places", [])
            google_evidence.append({"query": decision.search_query, "places": places})
            print("GOOGLE PLACES", json.dumps(places, ensure_ascii=False), flush=True)
            discovered = google_area_clues(places, records)
            print(
                "GOOGLE AREA CANDIDATES",
                [c.source_text for c in discovered],
                flush=True,
            )
            google_candidates = candidates(Prepared(clues=discovered), records)
            combined = merge_results(candidates(prepared, records), google_candidates)
        print(
            "REQUEST COUNTS",
            json.dumps(calls),
            "MODEL RESERVATION",
            allowance.reserved_usd,
            flush=True,
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", choices=CASES, required=True)
    asyncio.run(run(parser.parse_args().case))

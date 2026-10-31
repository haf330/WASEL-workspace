"""Synthetic candidate-first geographic experiment; does not modify application behavior."""

from __future__ import annotations

import argparse
import asyncio
import json
import re
from pathlib import Path

import httpx
from pydantic import ValidationError
from wasel_core.domain.geographic_evidence import GeoEvidenceRequest
from wasel_core.geography.execution import EvaluationContext, active_evaluation
from wasel_core.geography.resolver import parse_reasoning_turn
from wasel_runtime.geography.grounding import GroundedGoogleEvidenceProvider
from wasel_runtime.geography.http import JsonHTTP
from wasel_runtime.geography.openrouter import OpenRouterModel
from wasel_runtime.geography.settings import credentials, load_credentials_file
from wasel_runtime.intake_geography import IntakeGeography, IntakeGeographySettings
from wasel_runtime.routing_reference import name_variants, normalized

ROOT = Path(__file__).resolve().parents[2]
CASES = {
    "marj": "Riyaq, El Marf المرع, البقاع, المرج, طريق الكاسكادا مول",
    "tripoli": "Tripoli, Dam Wal Farz",
    "hamra": "Beirut, El Hamra",
}


def match_field(address, phrases):
    address = " " + normalized(address) + " "
    return any(
        len(p) >= 3 and " " + p + " " in address for p in map(normalized, phrases)
    )


def find_candidates(reference, address, limit=5):
    matches = []
    for (old_city, area), services in reference.groups.items():
        item = services["normal"]
        # The benchmark is a retrieval experiment, not a service/weight decision.
        area_hit = match_field(address, name_variants(area))
        route_hit = match_field(address, re.split(r"\s*·\s*", item.route_name))
        city_hit = match_field(address, [old_city])
        if not (area_hit or route_hit or city_hit):
            continue
        matches.append(
            {
                "reference": item.reference,
                "area": area,
                "old_city": old_city,
                "route_name": item.route_name,
                "matched_fields": [
                    name
                    for name, hit in [
                        ("area", area_hit),
                        ("route_name", route_hit),
                        ("old_city", city_hit),
                    ]
                    if hit
                ],
                "_rank": (area_hit, route_hit, city_hit),
            }
        )
    matches.sort(
        key=lambda x: (tuple(-int(v) for v in x["_rank"]), x["area"], x["old_city"])
    )
    for item in matches:
        del item["_rank"]
    return matches[:limit], len(matches)


async def run_case(runtime, case, allow_live):
    address = CASES[case]
    candidates, total = find_candidates(runtime.reference, address)
    print(
        "\nCASE",
        case,
        "\nADDRESS",
        address,
        "\nCANDIDATES",
        json.dumps(candidates, ensure_ascii=False),
        "\nRETRIEVED_COUNT",
        total,
        flush=True,
    )
    if not allow_live or not candidates:
        return
    openrouter_key, google_key = credentials()
    settings = runtime.geography_settings
    ctx = EvaluationContext(settings.limits, runtime.ledger)
    ctx.trace_google = lambda event: print(
        "GOOGLE RESPONSE METADATA", json.dumps(event), flush=True
    )
    tok = active_evaluation.set(ctx)
    query = (
        "Compare these possible company delivery areas against the address. Identify the actual "
        "geographic places, how they relate to the address and landmarks, and which candidate "
        "best fits only if map evidence supports it. If uncertain say so. "
        + "Address: "
        + address
        + ". Candidates: "
        + json.dumps(
            [{k: c[k] for k in ("area", "old_city", "route_name")} for c in candidates],
            ensure_ascii=False,
            separators=(",", ":"),
        )
    )
    print("GOOGLE QUERY", query, flush=True)
    try:
        async with httpx.AsyncClient(trust_env=False, follow_redirects=False) as client:
            http = JsonHTTP(client)
            provider = GroundedGoogleEvidenceProvider(
                http,
                google_key,
                natural_text_query=True,
                locating_information=False,
                request_upper_usd=settings.google_request_upper_usd,
                limits=settings.limits,
            )

            async def lookup(text):
                ctx.start_lookup()
                req = GeoEvidenceRequest(
                    query=text, country_context="LB", result_limit=5
                )
                result = await provider.lookup_evidence(req)
                print(
                    "GOOGLE STATUS",
                    result.status.value,
                    "REASON",
                    result.reason,
                    flush=True,
                )
                for finding in result.findings:
                    print("FINDING", finding.reference, finding.label, flush=True)
                return result

            result = await lookup(query)
            model = OpenRouterModel(http, openrouter_key, runtime.endpoint)
            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are evaluating a synthetic candidate-first geographic experiment. "
                        "Output exactly one JSON action matching the supplied schema. Compare only the supplied "
                        "address, company candidates and actual findings. Do not invent place relationships or "
                        "company routes. If more geographic evidence is needed, request action lookup with a "
                        "specific geographic query. Otherwise finish as unresolved if the evidence is insufficient. "
                        "Use null for unused fields."
                    ),
                },
                {
                    "role": "user",
                    "content": json.dumps(
                        {
                            "address": address,
                            "candidates": candidates,
                            "google": result.model_dump(mode="json"),
                        },
                        ensure_ascii=False,
                    ),
                },
            ]
            for turn in range(2):
                ctx.start_model()
                raw = await model.complete(messages, ctx)
                try:
                    action, _ = parse_reasoning_turn(raw)
                except ValidationError:
                    print(
                        "MODEL ACTION invalid structured response",
                        raw[:3000],
                        flush=True,
                    )
                    return
                print("MODEL ACTION", action.action, flush=True)
                if action.action == "lookup" and action.query and turn == 0:
                    print("FOLLOWUP REQUEST", action.query, flush=True)
                    result = await lookup(
                        "Address context: " + address + ". Question: " + action.query
                    )
                    messages.extend(
                        [
                            {"role": "assistant", "content": raw},
                            {
                                "role": "user",
                                "content": json.dumps(
                                    {"followup_google": result.model_dump(mode="json")},
                                    ensure_ascii=False,
                                ),
                            },
                        ]
                    )
                elif action.action == "finish":
                    print(
                        "MODEL CONCLUSION",
                        action.conclusion.model_dump(mode="json"),
                        flush=True,
                    )
                    return
                else:
                    print(
                        "EXPERIMENT STOPPED: no further lookup in this probe",
                        flush=True,
                    )
                    return
    finally:
        active_evaluation.reset(tok)
        print("CAMPAIGN RESERVED", runtime.ledger.reserved_usd, flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--live", action="store_true", help="Make paid synthetic Google/model calls"
    )
    parser.add_argument("--case", choices=CASES, default="marj")
    args = parser.parse_args()
    if args.live:
        load_credentials_file(ROOT / "WASEL/.env")
        runtime = IntakeGeography(
            IntakeGeographySettings.load(ROOT / "WASEL/examples/routing-intake.toml")
        )
        asyncio.run(run_case(runtime, args.case, True))
    else:
        from wasel_runtime.routing_reference import RoutingReference

        settings = IntakeGeographySettings.load(
            ROOT / "WASEL/examples/routing-intake.toml"
        )
        reference = RoutingReference.load(settings.routing_data, settings.policy)
        candidates, count = find_candidates(reference, CASES[args.case])
        print(
            json.dumps(
                {"case": args.case, "candidates": candidates, "total": count},
                ensure_ascii=False,
                indent=2,
            )
        )


if __name__ == "__main__":
    main()

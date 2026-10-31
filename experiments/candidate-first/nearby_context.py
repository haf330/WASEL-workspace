"""Bounded Google-only probe for geographic context; no resolver changes."""

import argparse
import asyncio
import json
from pathlib import Path

import httpx
from wasel_core.domain.geographic_evidence import GeoEvidenceRequest
from wasel_core.geography.execution import (
    EvaluationContext,
    LimitReached,
    active_evaluation,
)
from wasel_runtime.geography.grounding import GroundedGoogleEvidenceProvider
from wasel_runtime.geography.http import JsonHTTP
from wasel_runtime.geography.settings import credentials, load_credentials_file
from wasel_runtime.intake_geography import IntakeGeography, IntakeGeographySettings

ROOT = Path(__file__).resolve().parents[2]
CASES = {
    "marj": "Riyaq, El Marf المرع, البقاع, المرج, طريق الكاسكادا مول",
    "tripoli": "Tripoli, Dam Wal Farz, near the school",
}


async def probe(case):
    load_credentials_file(ROOT / "WASEL/.env")
    runtime = IntakeGeography(
        IntakeGeographySettings.load(ROOT / "WASEL/examples/routing-intake.toml")
    )
    settings = runtime.geography_settings
    _, key = credentials()
    context = EvaluationContext(settings.limits, runtime.ledger)
    context.trace_google = lambda event: print(
        "METADATA", json.dumps(event), flush=True
    )
    token = active_evaluation.set(context)
    question = (
        "Locate the following address in Lebanon. Report nearby named areas, streets, "
        "and landmarks found on the map, and their relationship to the location. "
        "Distinguish places found on the map from names merely supplied in the address. "
        "Do not infer company delivery routes. Address: " + CASES[case]
    )
    print("QUERY", question, flush=True)
    try:
        async with httpx.AsyncClient(trust_env=False, follow_redirects=False) as client:
            provider = GroundedGoogleEvidenceProvider(
                JsonHTTP(client),
                key,
                natural_text_query=True,
                locating_information=False,
                request_upper_usd=settings.google_request_upper_usd,
                limits=settings.limits,
            )
            context.start_lookup()
            result = await provider.lookup_evidence(
                GeoEvidenceRequest(query=question, country_context="LB", result_limit=5)
            )
            print("RESULT", result.model_dump_json(), flush=True)
            print("ATTRIBUTIONS", json.dumps(context.source_attributions), flush=True)
    except LimitReached as error:
        print("LIMIT", str(error), flush=True)
    finally:
        active_evaluation.reset(token)
        print("RESERVED", runtime.ledger.reserved_usd, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", choices=CASES, required=True)
    args = parser.parse_args()
    asyncio.run(probe(args.case))

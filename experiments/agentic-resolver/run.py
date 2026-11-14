"""Run the product runtime or the experiment loop on answer-key addresses; paid live calls.

`current` runs whatever IntakeGeography wires: the original resolver until
2026-10-31, the product tool loop since.

From the workspace root, with the application environment:
  uv run --project WASEL python experiments/agentic-resolver/run.py loop --cases dev --runs 1

Results go to ignored scratch/agentic-resolver/. Usage uses a separate in-memory
allowance as a safety stop; the shared geographic ledger is not touched.
"""

import argparse
import asyncio
import json
import time
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

import httpx
from company_search import CompanySearch
from loop import Action, resolve
from wasel_core.domain.geographic_resolution import GeoResolutionRequest
from wasel_core.domain.models import CanonicalOrderDraft
from wasel_core.geography.execution import (
    DependencyFailure,
    EvaluationContext,
    GeographicLimits,
    UsageAllowance,
)
from wasel_runtime.geography.http import JsonHTTP
from wasel_runtime.geography.openrouter import OpenRouterModel
from wasel_runtime.geography.settings import (
    credentials,
    load_credentials_file,
    load_geo_settings,
)
from wasel_runtime.intake_geography import IntakeGeography, IntakeGeographySettings

ROOT = Path(__file__).resolve().parents[2]
KEY = ROOT / "experiments/geography-answer-key/cases.json"
REFERENCE = ROOT / "scratch/routing-data/wasel-routing-test-v1.json"
OUTPUT = ROOT / "scratch/agentic-resolver"
LEBANON = {
    "rectangle": {
        "low": {"latitude": 33.05, "longitude": 35.10},
        "high": {"latitude": 34.70, "longitude": 36.65},
    }
}
AREA_TYPES = (
    "neighborhood",
    "sublocality_level_1",
    "sublocality",
    "locality",
    "administrative_area_level_2",
    "administrative_area_level_1",
)
PARALLEL = 2
LOOP_LIMITS = GeographicLimits(
    total_seconds=240, model_seconds=60, model_attempts=14, model_retries=2
)


def safe_trace(event):
    """Keep decisions and tool feedback without persisting Google place content."""
    fields = (
        "kind",
        "action",
        "thought",
        "query",
        "locality",
        "status",
        "area",
        "partial_area",
        "unresolved_because",
        "reason",
        "code",
    )
    record = {key: event[key] for key in fields if key in event}
    if "observation" in event:
        allowed = {
            "results",
            "scope",
            "error",
            "hint",
            "truncated",
            "query",
            "locality_context",
            "locality_results",
            "locality_truncated",
            "company_context",
        }
        record["observation"] = {
            key: value for key, value in event["observation"].items() if key in allowed
        }
    return record


def select(cases, which):
    if which == "all":
        return cases
    if which in ("dev", "final"):
        return [c for c in cases if c["reference"].startswith(which + "-")]
    wanted = set(which.split(","))
    return [c for c in cases if c["reference"] in wanted]


def google_tool(client, key):
    async def search(query):
        response = await client.post(
            "https://places.googleapis.com/v1/places:searchText",
            headers={
                "X-Goog-Api-Key": key,
                "X-Goog-FieldMask": "places.displayName,places.formattedAddress,"
                "places.addressComponents,places.types",
            },
            json={
                "textQuery": query,
                "maxResultCount": 5,
                "languageCode": "en",
                "regionCode": "LB",
                "locationRestriction": LEBANON,
            },
        )
        if response.status_code != 200:
            return [{"error": f"google_http_{response.status_code}"}]
        places = []
        for place in response.json().get("places", []):
            areas = []
            for component in place.get("addressComponents", []):
                kind = next(
                    (t for t in AREA_TYPES if t in component.get("types", [])), None
                )
                if kind:
                    areas.append(f"{kind}: {component.get('longText')}")
            places.append(
                {
                    "name": place.get("displayName", {}).get("text"),
                    "address": place.get("formattedAddress"),
                    "areas": areas,
                }
            )
        return places or [{"note": "no Google result"}]

    return search


async def run_loop(cases, runs, allowance, write):
    model_key, google_key = credentials()
    settings = load_geo_settings(ROOT / "WASEL/examples/geography-luna.toml")
    endpoint = settings.candidates[0]
    search = CompanySearch.from_reference(
        json.loads(REFERENCE.read_text(encoding="utf-8"))
    )
    gate = asyncio.Semaphore(PARALLEL)
    async with httpx.AsyncClient(
        trust_env=False, follow_redirects=False, timeout=60
    ) as client:
        model = OpenRouterModel(
            JsonHTTP(client), model_key, endpoint, schema=Action.model_json_schema()
        )
        google = google_tool(client, google_key)

        async def complete(messages, context):
            # Provider throttling is temporary; wait and retry before giving up.
            for delay in (3, 8, 20, 40, None):
                try:
                    return await model.complete(messages, context)
                except DependencyFailure as error:
                    if not error.temporary or delay is None:
                        raise
                    await asyncio.sleep(delay)

        async def one(run, case):
            async with gate:
                context = EvaluationContext(LOOP_LIMITS, allowance)
                started = time.monotonic()
                try:
                    result = await resolve(
                        case["original_address"],
                        lambda messages: complete(messages, context),
                        search,
                        google,
                    )
                except Exception as error:  # noqa: BLE001 - record and continue the campaign
                    result = {
                        "status": "failed",
                        "error": type(error).__name__ + str(error),
                    }
                cost = sum(
                    Decimal(e["reported_cost_usd"])
                    for e in context.events
                    if e.get("kind") == "model" and e.get("reported_cost_usd")
                )
                write(
                    {
                        "system": "loop",
                        "run": run,
                        "reference": case["reference"],
                        "result": result,
                        "model_calls": sum(
                            e.get("kind") == "model" for e in context.events
                        ),
                        "model_cost_usd": str(cost),
                        "elapsed_seconds": round(time.monotonic() - started, 1),
                    }
                )

        await asyncio.gather(*(one(run, case) for run in range(runs) for case in cases))


async def run_current(
    cases, runs, allowance, write, parallel=False, *, google_enabled=True
):
    runtime = IntakeGeography(
        IntakeGeographySettings.load(ROOT / "WASEL/examples/routing-intake.toml"),
        google_places_enabled=google_enabled,
    )
    runtime.ledger = allowance
    # The original product resolver ran one address at a time (it had no throttling
    # backoff); the product tool loop runs two at a time like the experiment loop.
    gate = asyncio.Semaphore(PARALLEL if parallel else 1)

    async def one(run, case):
        async with gate:
            order = CanonicalOrderDraft(
                merchant_id="synthetic",
                created_by="synthetic",
                entry_mode="merchant",
                source_channel="whatsapp",
                customer_name="Synthetic",
                customer_phone="+12025550123",
                original_address=case["original_address"],
                order_price="12",
                currency="USD",
                parcel_service="normal",
            )
            request = GeoResolutionRequest(
                order=order,
                country_context="LB",
                company_geography=runtime.reference.snapshot_for(order),
            )
            reports, trace = [], []
            started = time.monotonic()
            attempts = 0
            # The product resolver retries once without waiting, so provider
            # throttling fails it outright. Retry only that technical failure,
            # after a pause, so both systems are compared on their answers.
            for delay in (10, 30, 60, None):
                attempts += 1
                try:
                    result, _ = await runtime.resolve_with_context(
                        request, diagnostics=reports.append, trace=trace.append
                    )
                    summary = {
                        "status": result.status.value,
                        "area": result.locality,
                        "route": result.route_id,
                        "reasons": [r.value for r in result.reasons],
                    }
                except Exception as error:  # noqa: BLE001 - record and continue the campaign
                    summary = {
                        "status": "failed",
                        "error": type(error).__name__ + str(error),
                    }
                throttled = summary.get("reasons") == ["provider_unavailable"]
                if not throttled or delay is None:
                    break
                await asyncio.sleep(delay)
            summary["attempts"] = attempts
            events = [e for r in reports for e in r.get("events", [])]
            write(
                {
                    "system": "current",
                    "google_enabled": google_enabled,
                    "specificity_guard_rejections": sum(
                        e.get("kind") == "specificity_guard" for e in events
                    ),
                    "road_conflict_guard_rejections": sum(
                        e.get("kind") == "road_conflict_guard" for e in events
                    ),
                    "google_request_upper_usd": str(
                        runtime.geography_settings.google_request_upper_usd
                    ),
                    "run": run,
                    "reference": case["reference"],
                    "result": summary,
                    "model_calls": sum(r.get("model_attempts", 0) for r in reports),
                    "google_http_requests": sum(
                        r.get("evidence_http_requests", 0) for r in reports
                    ),
                    "model_cost_usd": str(
                        sum(
                            Decimal(e["reported_cost_usd"])
                            for e in events
                            if e.get("kind") == "model" and e.get("reported_cost_usd")
                        )
                    ),
                    "elapsed_seconds": round(time.monotonic() - started, 1),
                    # Retain tool scope and company matches, never raw Google findings.
                    "trace": [safe_trace(event) for event in trace],
                }
            )

    await asyncio.gather(*(one(run, case) for run in range(runs) for case in cases))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("system", choices=("loop", "current"))
    parser.add_argument("--cases", default="dev", help="dev, final, all or ids a,b")
    parser.add_argument("--runs", type=int, default=1)
    parser.add_argument("--label", default=None)
    parser.add_argument("--safety-usd", default="25")
    parser.add_argument(
        "--no-google",
        action="store_true",
        help="current system: disable the Google Places tool for a paired ablation",
    )
    parser.add_argument(
        "--parallel",
        action="store_true",
        help="current system: two addresses at a time",
    )
    args = parser.parse_args()
    if args.no_google and args.system != "current":
        parser.error("--no-google is supported only for current (IntakeGeography)")
    load_credentials_file(ROOT / "WASEL/.env")
    cases = select(json.loads(KEY.read_text(encoding="utf-8"))["cases"], args.cases)
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    path = OUTPUT / f"{args.label or args.system}-{stamp}.jsonl"
    allowance = UsageAllowance(limit_usd=Decimal(args.safety_usd))

    with path.open("w", encoding="utf-8") as file:

        def write(record):
            file.write(json.dumps(record, ensure_ascii=False) + "\n")
            file.flush()
            print(
                record["reference"],
                record["run"],
                record["result"].get("status"),
                flush=True,
            )

        if args.system == "loop":
            asyncio.run(run_loop(cases, args.runs, allowance, write))
        else:
            asyncio.run(
                run_current(
                    cases,
                    args.runs,
                    allowance,
                    write,
                    args.parallel,
                    google_enabled=not args.no_google,
                )
            )
    print("RESULTS", path)
    print("UPPER-BOUND RESERVED USD", allowance.reserved_usd)


if __name__ == "__main__":
    main()

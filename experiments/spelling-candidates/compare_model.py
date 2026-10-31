"""Real-model comparison of synthetic address candidates; no product changes."""

import asyncio
import json
from pathlib import Path
from typing import Literal

import httpx
from probe import Prepared, candidates, load_records, validate_prepared
from pydantic import BaseModel, Field, ValidationError
from wasel_core.geography.execution import EvaluationContext, UsageAllowance
from wasel_runtime.geography.http import JsonHTTP
from wasel_runtime.geography.openrouter import OpenRouterModel
from wasel_runtime.geography.settings import (
    credentials,
    load_credentials_file,
    load_geo_settings,
)

ROOT = Path(__file__).resolve().parents[2]
CASES = {
    "corroborated": "Riyaq, El Marf, المرج, near Cascada, floor 3",
    "typo_only": "Riyaq, El Marf",
    "conflicting": "Tripoli, المرج, near Cascada",
    "district": "Tripoli, Dam Wal Farez, near school, floor 2",
}


class Decision(BaseModel):
    action: Literal["choose_candidate", "more_evidence"]
    candidate_reference: str | None
    reason: str = Field(max_length=1200)
    evidence: list[str] = Field(max_length=8)


def shortlist(results, cap=12):
    area_hits = [
        item for item in results if any(m["field"] == "area" for m in item["matches"])
    ]

    def rank(item):
        original = {m["source"] for m in item["matches"] if m["origin"] == "original"}
        exact = {
            m["source"]
            for m in item["matches"]
            if m["origin"] == "original" and m["mode"] == "exact"
        }
        return (-len(original), -len(exact), item["area"], item["old_city"])

    area_hits.sort(key=rank)
    return [
        {"reference": "candidate-" + str(i + 1), **item}
        for i, item in enumerate(area_hits[:cap])
    ], len(area_hits)


def check_decision(raw, options):
    decision = Decision.model_validate_json(raw)
    valid = {x["reference"] for x in options}
    if (
        decision.action == "choose_candidate"
        and decision.candidate_reference not in valid
    ):
        raise ValueError("unknown_candidate")
    if decision.action == "more_evidence" and decision.candidate_reference is not None:
        raise ValueError("unexpected_candidate")
    return decision


async def run():
    load_credentials_file(ROOT / "WASEL/.env")
    key, _ = credentials()
    settings = load_geo_settings(ROOT / "WASEL/examples/geography-luna.toml")
    allowance = UsageAllowance()
    records = load_records()
    async with httpx.AsyncClient(trust_env=False, follow_redirects=False) as client:
        http = JsonHTTP(client)
        extract = OpenRouterModel(
            http, key, settings.candidates[0], schema=Prepared.model_json_schema()
        )
        assess = OpenRouterModel(
            http, key, settings.candidates[0], schema=Decision.model_json_schema()
        )
        for case, address in CASES.items():
            ctx = EvaluationContext(settings.limits, allowance)
            msgs = [
                {
                    "role": "system",
                    "content": "Extract exact original excerpts. Suggest plausible alternate spellings only as unverified search terms. Mark floor details other; do not invent address text.",
                },
                {
                    "role": "user",
                    "content": json.dumps({"address": address}, ensure_ascii=False),
                },
            ]
            ctx.start_model()
            raw = await extract.complete(msgs, ctx)
            print("CASE", case, "ADDRESS", address, flush=True)
            try:
                prepared = validate_prepared(address, raw)
            except (ValidationError, ValueError):
                print("INVALID PREPARATION", raw[:1500], flush=True)
                continue
            options, total = shortlist(candidates(prepared, records))
            print("PREPARED", prepared.model_dump_json(), flush=True)
            print("AREA MATCHES", total, "SHOWN", len(options), flush=True)
            print("OPTIONS", json.dumps(options, ensure_ascii=False), flush=True)
            if not options:
                print("NO CANDIDATES", flush=True)
                continue
            ctx.start_model()
            messages = [
                {
                    "role": "system",
                    "content": (
                        "Compare the original delivery address with the provided company area candidates. "
                        "A suggestion or fuzzy match is only a search hypothesis, not independent confirmation. "
                        "Compare area, old city, route names and all address clues together. A broad city alone "
                        "does not account for an unexplained specific clue. A conflicting or ambiguous candidate "
                        "requires more_evidence; do not invent geographical facts or company boundaries. "
                        "A landmark need not appear in a company area record: its absence alone is not a conflict. "
                        "Treat a landmark as a reason for more evidence if it contradicts other evidence or is "
                        "necessary to distinguish plausible areas. "
                        "If supported choose exactly one supplied reference; otherwise use more_evidence and null. "
                        "Explain supporting and conflicting clues, and do not count duplicate variants as independent evidence."
                    ),
                },
                {
                    "role": "user",
                    "content": json.dumps(
                        {
                            "address": address,
                            "prepared": prepared.model_dump(mode="json"),
                            "candidates": options,
                            "area_matches_total": total,
                        },
                        ensure_ascii=False,
                    ),
                },
            ]
            raw = await assess.complete(messages, ctx)
            try:
                decision = check_decision(raw, options)
                print("DECISION", decision.model_dump_json(), flush=True)
                if decision.candidate_reference:
                    selected = next(
                        x
                        for x in options
                        if x["reference"] == decision.candidate_reference
                    )
                    print(
                        "SELECTED",
                        selected["area"],
                        "CITY",
                        selected["old_city"],
                        flush=True,
                    )
            except (ValidationError, ValueError):
                print("INVALID DECISION", raw[:1500], flush=True)
        print("SEPARATE MODEL RESERVED", allowance.reserved_usd, flush=True)


if __name__ == "__main__":
    asyncio.run(run())

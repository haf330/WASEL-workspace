"""Synthetic model-clue probe, using separate in-memory accounting only."""

import asyncio
import json
from pathlib import Path

import httpx
from cross_field import compare
from prototype import Clue, CompanyArea, evaluate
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

ROOT = Path(__file__).resolve().parents[2]
ADDRESSES = [
    "Riyaq, El Marf المرع, البقاع, المرج, طريق الكاسكادا مول",
    "Tripoli, Unknown Quarter, near the school",
    "Riyaq, El Marf",
]
RECORDS = [
    CompanyArea("El Marj - المرج", "Riyaq", "Route A", "Branch A"),
    CompanyArea("Another area", "Riyaq", "Route B", "Branch A"),
    CompanyArea("Tripoli - طرابلس", "Tripoli", "Route C", "Branch B"),
]


async def run():
    load_credentials_file(ROOT / "WASEL/.env")
    key, _ = credentials()
    settings = load_geo_settings(ROOT / "WASEL/examples/geography-luna.toml")
    allowance = UsageAllowance()
    async with httpx.AsyncClient(trust_env=False, follow_redirects=False) as client:
        model = OpenRouterModel(JsonHTTP(client), key, settings.candidates[0])
        for address in ADDRESSES:
            context = EvaluationContext(settings.limits, allowance)
            messages = [
                {
                    "role": "system",
                    "content": (
                        'Return exactly one JSON object with action="clues" and clues as exact excerpts '
                        "from original_address. Classify each excerpt as broad_area, specific_area, street, "
                        "landmark, or other. Use other for floor, apartment and delivery instructions. "
                        "Set unrelated fields to null. Do not invent or rewrite clues."
                    ),
                },
                {
                    "role": "user",
                    "content": json.dumps(
                        {"original_address": address}, ensure_ascii=False
                    ),
                },
            ]
            context.start_model()
            raw = await model.complete(messages, context)
            print("ADDRESS", address, flush=True)
            try:
                turn, _ = parse_reasoning_turn(raw)
                if turn.action != "clues" or any(
                    c.text not in address for c in turn.clues
                ):
                    raise ValueError("not exact source clues")
                print("CLUES", turn.model_dump_json(), flush=True)
                clues = [Clue(c.text, c.kind) for c in turn.clues]
                print("SKETCH", json.dumps(evaluate(clues, RECORDS)), flush=True)
                result = compare(clues, RECORDS)
                print("CROSS FIELD", result["action"], result.get("reason"), flush=True)
            except (ValueError, ValidationError):
                print("INVALID", raw[:3000], flush=True)
        print("SEPARATE MODEL RESERVATION", allowance.reserved_usd, flush=True)


if __name__ == "__main__":
    asyncio.run(run())

"""Tool-loop geographic resolver; experimental, not product behavior.

The model searches the company list and Google in a short loop, then finishes.
Code accepts only an area that a company search returned and takes its route from
the list. Model, search and Google are injected so the loop can be tested offline.
"""

import json
from collections.abc import Awaitable, Callable
from pathlib import Path
from typing import Literal

from company_search import CompanySearch
from pydantic import Field, ValidationError
from wasel_core.domain.records import Record

INSTRUCTIONS = (Path(__file__).parent / "instructions.md").read_text(encoding="utf-8")


class Action(Record):
    thought: str = Field(max_length=800)
    action: Literal["search_company", "google_place", "finish"]
    query: str | None = Field(default=None, max_length=200)
    status: Literal["resolved", "unresolved"] | None = None
    area: str | None = None
    partial_area: str | None = None
    reason: str | None = Field(default=None, max_length=500)


Complete = Callable[[list[dict]], Awaitable[str]]
Google = Callable[[str], Awaitable[list[dict]]]


async def resolve(
    address: str,
    complete: Complete,
    search: CompanySearch,
    google: Google,
    *,
    max_steps: int = 10,
    max_google: int = 3,
) -> dict:
    messages = [
        {"role": "system", "content": INSTRUCTIONS},
        {
            "role": "user",
            "content": json.dumps({"address": address}, ensure_ascii=False),
        },
    ]
    seen = {}
    steps = []
    google_calls = 0
    for _ in range(max_steps):
        raw = await complete(messages)
        try:
            action, extra = first_action(raw)
        except (ValueError, ValidationError):
            messages.append({"role": "assistant", "content": raw})
            steps.append({"invalid": raw[:300]})
            observation = {"error": "Return one JSON object matching the schema."}
            messages.append({"role": "user", "content": json.dumps(observation)})
            continue
        # Keep only the first action; later objects guess at results not yet seen.
        messages.append({"role": "assistant", "content": action.model_dump_json()})
        step = action.model_dump(exclude_none=True)
        if extra:
            step["discarded_extra_output"] = True
        steps.append(step)
        if action.action == "search_company":
            hits = search.search(action.query or "")
            for hit in hits:
                seen[hit.area.label] = hit.area
            observation = {
                "results": [
                    {
                        "area": hit.area.label,
                        "legacy_group": hit.area.group,
                        "route": f"{hit.area.route_id} ({hit.area.route_name})",
                        "match": hit.match,
                    }
                    for hit in hits
                ]
                or "no company area matched; try another spelling or name"
            }
        elif action.action == "google_place":
            if google_calls >= max_google:
                observation = {
                    "error": "Google limit reached; decide with what you have."
                }
            else:
                google_calls += 1
                observation = {"places": await google(action.query or "")}
        else:
            problem = finish_problem(action, seen)
            if problem is None:
                return outcome(action, seen, steps, google_calls)
            observation = {"error": problem}
        step["observation"] = observation
        messages.append(
            {"role": "user", "content": json.dumps(observation, ensure_ascii=False)}
        )
    return {"status": "failed", "steps": steps, "google_calls": google_calls}


def first_action(raw: str) -> tuple[Action, bool]:
    """Parse the first JSON object; report whether anything followed it."""
    text = raw.strip()
    value, end = json.JSONDecoder().raw_decode(text)
    return Action.model_validate(value), bool(text[end:].strip())


def finish_problem(action: Action, seen: dict) -> str | None:
    if action.status == "resolved" and action.area not in seen:
        return "area must be an exact label returned by search_company"
    if action.status == "unresolved" and action.area:
        return "use partial_area, not area, when unresolved"
    if action.partial_area and action.partial_area not in seen:
        return "partial_area must be an exact label returned by search_company"
    if action.status is None:
        return "finish needs status resolved or unresolved"
    return None


def outcome(action: Action, seen: dict, steps: list, google_calls: int) -> dict:
    result = {
        "status": action.status,
        "reason": action.reason,
        "steps": steps,
        "google_calls": google_calls,
    }
    if action.status == "resolved":
        result |= {"area": action.area, "route": seen[action.area].route_id}
    if action.partial_area:
        result["partial_area"] = action.partial_area
    return result

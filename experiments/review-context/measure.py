"""Offline size check of the semantic review request, old versus compact (2026-11-16).

Drives a scripted, invented multi-turn order through the application's real
SingleOrderConversation (scripted proposals and a scripted reviewer, no model calls) and,
at every review, measures the request body the playground would send: system prompt,
user content and response schema. "Old" rebuilds the earlier format from the same moment:
per-revision state copies, every past review and the intake instructions.

    cd WASEL && uv run python ../experiments/review-context/measure.py
"""

import asyncio
import copy
import json
import subprocess
import sys
from pathlib import Path

APP = Path.cwd()
sys.path.insert(0, str(APP / "tests/integration"))
sys.path.insert(0, str(APP.parent / "experiments/intake-playground"))

import test_single_order_intake as t  # noqa: E402
from server import shared_context  # noqa: E402
from test_semantic_intake import report  # noqa: E402
from wasel_core.intake.semantic import AUDIT_FIELDS, audit_schema  # noqa: E402

OLD_REVIEW_PROMPT = subprocess.run(
    ["git", "show", "afca764:src/wasel_core/intake/semantic_instructions.md"],
    capture_output=True,
    text=True,
    check=True,
).stdout
NEW_REVIEW_PROMPT = (APP / "src/wasel_core/intake/semantic_instructions.md").read_text()
INTAKE_PROMPT = (APP / "src/wasel_core/intake/instructions.md").read_text()
SCHEMA = audit_schema(strict_objects=True)


def body_bytes(system, content):
    body = {
        "messages": [
            {"role": "system", "content": system},
            {
                "role": "user",
                "content": json.dumps(content, ensure_ascii=False, separators=(",", ":")),
            },
        ],
        "response_format": {"type": "json_schema", "json_schema": {"schema": SCHEMA}},
    }
    return len(json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode())


def old_payload(request, trace, history):
    """The pre-2026-11-16 audit_request shape, rebuilt from the same moment."""
    keep = (
        "details",
        "evidence",
        "issues",
        "missing",
        "complete",
        "cancelled",
        "address_quality",
        "address_review",
        "address_challenged",
    )
    payload = {
        k: request[k]
        for k in (
            "address_assessment",
            "conversation",
            "candidate",
            "trusted_account",
            "proposal",
            "prior_review",
        )
    }
    payload["tool_history"] = [
        {
            "revision": i["revision"],
            "proposal": i["proposal"],
            "result": {k: v for k, v in i["result"].items() if k != "state"},
            "state": {k: v for k, v in i["result"]["state"].items() if k in keep},
        }
        for i in trace
    ]
    payload["semantic_history"] = history
    payload["required_audit_fields"] = AUDIT_FIELDS
    return json.loads(json.dumps(payload, default=str)) | {"input_fingerprint": "x"}


def main():
    import os

    os.chdir(APP)
    flow = t.flow.__wrapped__() if hasattr(t.flow, "__wrapped__") else t.flow()
    rows = []

    async def reviewer(request):
        trace = copy.deepcopy(flow.intake.trace)
        history = copy.deepcopy(flow.semantic_audits)
        old = body_bytes(
            OLD_REVIEW_PROMPT,
            shared_context(old_payload(request, trace, history))
            | {"intake_instructions": INTAKE_PROMPT},
        )
        new = body_bytes(NEW_REVIEW_PROMPT, shared_context(request))
        rows.append(
            (len([m for m in request["conversation"] if m["role"] == "merchant"]), old, new)
        )
        return report(request)

    flow.semantic_reviewer = reviewer
    raw = flow.raw["order"]
    fields = [k for k in t.FIELDS if raw.get(k) is not None]
    # One field per message, then a correction, two extra notes and an acknowledgement.
    for n, name in enumerate(fields):
        text = f"{name}: {raw[name]}"
        turn = flow.begin_turn(f"m{n}", text)
        last = n == len(fields) - 1
        proposal = t.proposed(
            flow,
            changes=[(name, raw[name], "addition")],
            intent="finished" if last else "continue",
            quality="adequate" if name.startswith("address") or last else "unknown",
        )
        asyncio.run(flow.apply(proposal, turn=turn))
    for n, text in enumerate(
        [
            "Sorry, small correction, same details otherwise.",
            "Please call before arriving.",
            "Thanks",
            "ok",
        ]
    ):
        turn = flow.begin_turn(f"x{n}", text)
        asyncio.run(flow.apply(t.proposed(flow), turn=turn))
    print("merchant messages | old bytes | new bytes")
    for messages, old, new in rows:
        print(f"{messages:>17} | {old:>9,} | {new:>9,}")


if __name__ == "__main__":
    main()

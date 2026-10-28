"""Explicit paid wiring probes using owner wording and existing invented fixture.

No conversation dataset is authored. No transcripts are written. This does not
establish broad language accuracy or permission to use real merchant data.
"""

import argparse
import asyncio
import json
import os

from core import FIELDS, ROOT, Intake, Proposal
from server import PROMPT, App, Budget, Endpoint
from workflow import conversation


def seed_review(session):
    flow = conversation(session)
    raw = json.loads((ROOT / "WASEL/examples/order-checking/request.json").read_text())["order"]
    source = json.dumps(raw)
    turn = flow.begin_turn("fixture-record", source)
    evidence = [{"message_id": "fixture-record", "excerpt": source}]
    proposal = Proposal.model_validate(
        {
            "changes": [
                {"field": k, "value": v, "kind": "addition", "evidence": evidence}
                for k, v in raw.items()
                if k in FIELDS and v is not None
            ],
            "issues": [],
            "unresolved_fields": [],
            "resolutions": [],
            "intent": "finished",
            "intent_evidence": evidence,
            "address_quality": "adequate",
            "address_evidence": evidence,
        }
    )
    asyncio.run(flow.apply(proposal, turn=turn))
    review = flow.review()
    session.transcript.append(
        {
            "id": "summary-" + str(review.summary.message_reference),
            "role": "agent",
            "text": review.summary.text,
        }
    )
    return flow


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    if not args.live:
        raise SystemExit(
            "No calls made. Pass --live only under the existing separate intake budget."
        )
    key = os.environ.get("OPENROUTER_API_KEY", "")
    if not key:
        for line in (ROOT / "WASEL/.env").read_text().splitlines():
            name, sep, value = line.partition("=")
            if sep and name.strip() == "OPENROUTER_API_KEY":
                key = value.strip().strip("\"'")
    budget = Budget(ROOT / "scratch/intake-playground/usage.sqlite3")
    print(json.dumps({"before": budget.view()}), flush=True)
    endpoint = Endpoint(key, budget, True)
    endpoint.verify()
    app = App(endpoint)
    complete = Intake()
    flow = seed_review(complete)
    for label, text in [("approval", "proceed"), ("acknowledgement", "perfect")]:
        before = flow.snapshot()
        result = app.turn(complete, text)
        assert not result["last_error"], result["last_error"]
        assert result["review"]["status"] == "confirmed", label
        assert result["revision"] == before["revision"], label
        assert result["check_request"] == before["check_request"], label
        print(
            json.dumps(
                {
                    "probe": label,
                    "passed": True,
                    "decision": complete.trace[-1]["proposal"]["review_decision"],
                }
            ),
            flush=True,
        )
    partial = Intake()
    result = app.turn(partial, "Beirut")
    assert not result["last_error"], result["last_error"]
    assert partial.details["original_address"] == "Beirut"
    assert partial.address_quality == "needs_detail"
    assert not result["review"]["summary"] and not result["review"]["confirmation"]
    assert any(m["role"] == "agent" and m["text"].strip() for m in partial.transcript)
    print(json.dumps({"probe": "owner_city_only", "passed": True}), flush=True)
    print(
        json.dumps(
            {"after": budget.view(), "prompt_characters": len(PROMPT), "transcripts_saved": False}
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()

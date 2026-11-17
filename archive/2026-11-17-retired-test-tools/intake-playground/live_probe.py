"""Explicit paid wiring probes using owner wording and existing invented fixture.

No conversation dataset is authored. No transcripts are written. This does not
establish broad language accuracy or permission to use real merchant data.
"""

import argparse
import asyncio
import json
import os

from core import FIELDS, ROOT, Intake, Proposal

# isort: split

from server import PROMPT, App, Budget, Endpoint, TechnicalFailure
from wasel_core.intake.semantic import ReviewUnavailable
from workflow import conversation


def seed_review(session, *, order_overrides=None):
    flow = conversation(session)
    raw = json.loads((ROOT / "WASEL/examples/order-checking/request.json").read_text())["order"]
    raw["weight_kg"] = "1"
    raw.update(order_overrides or {})
    source = json.dumps(raw)
    session.transcript.append({"id": "fixture-record", "role": "merchant", "text": source})
    turn = flow.begin_turn("fixture-completion", "proceed")
    evidence = [{"message_id": "fixture-completion", "excerpt": "proceed"}]
    proposal = Proposal.model_validate(
        {
            "changes": [
                {
                    "field": k,
                    "value": v,
                    "kind": "addition",
                    # Cite the structured field attribution, not an anonymous scalar.
                    "evidence": [{"message_id": "fixture-record", "excerpt": source}],
                }
                for k, v in raw.items()
                if k in FIELDS and v is not None
            ],
            "issues": [],
            "unresolved_fields": [],
            "resolutions": [],
            "intent": "finished",
            "intent_evidence": evidence,
            "address_quality": "adequate",
            "address_evidence": [
                {"message_id": "fixture-record", "excerpt": json.dumps(raw["original_address"])}
            ],
        }
    )

    async def supplied_unavailable(request):
        # Existing structured seed only; no claim of semantic review during fixture setup.
        raise ReviewUnavailable()

    flow.semantic_reviewer = supplied_unavailable
    asyncio.run(flow.apply(proposal, turn=turn))
    flow.semantic_reviewer = None
    review = flow.review()
    if review and review.summary:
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
    parser.add_argument(
        "--backup-path",
        action="store_true",
        help="Script primary review outage; run one connected real backup approval probe",
    )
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

    class ForcedPrimaryReviewFailure(Endpoint):
        def generate(self, messages, **kwargs):
            if kwargs.get("audit") and not kwargs.get("backup"):
                raise TechnicalFailure("Scripted primary-review outage for wiring test")
            return super().generate(messages, **kwargs)

    endpoint = (ForcedPrimaryReviewFailure if args.backup_path else Endpoint)(key, budget, True)
    endpoint.verify()
    app = App(endpoint)
    complete = Intake()
    flow = seed_review(complete)
    probes = (
        [("approval", "proceed")]
        if args.backup_path
        else [("approval", "proceed"), ("acknowledgement", "perfect")]
    )
    for label, text in probes:
        before = flow.snapshot()
        result = app.turn(complete, text)
        if result["last_error"]:
            print(
                json.dumps(
                    {
                        "probe_error": result["last_error"],
                        "review_status": result["review"]["status"],
                        "semantic_status": result["semantic_review"]["status"],
                        "reply_usage": complete.trace[-1].get("reply_usage"),
                    }
                ),
                flush=True,
            )
        assert not result["last_error"], result["last_error"]
        assert result["review"]["status"] == "confirmed", label
        assert result["revision"] == before["revision"], label
        assert result["check_request"] == before["check_request"], label
        print(
            json.dumps(
                {
                    "probe": label,
                    "passed": True,
                    "scripted_primary_review_failure": args.backup_path,
                    "decision": complete.trace[-1]["proposal"]["review_decision"],
                }
            ),
            flush=True,
        )
    if args.backup_path:
        assert any(call.get("model") == endpoint.backup_model for call in complete.semantic_calls)
        print(json.dumps({"after": budget.view(), "transcripts_saved": False}), flush=True)
        return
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

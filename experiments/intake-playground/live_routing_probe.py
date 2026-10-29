"""Explicit paid wiring check; preserved development addresses and structured fixture.

No new merchant conversation dataset or transcript file. Uses original ledgers.
This is limited integration evidence, not the held-out geographic campaign.
"""

import argparse
import asyncio
import json
import os

from core import ROOT, Proposal

# isort: split

from live_probe import seed_review
from server import App, Budget, Endpoint
from wasel_core.intake.semantic import ReviewUnavailable
from wasel_runtime.geography.settings import load_credentials_file
from wasel_runtime.intake_geography import IntakeGeography, IntakeGeographySettings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument(
        "--weight-only",
        action="store_true",
        help="Only test missing-weight collection and automatic routing",
    )
    parser.add_argument(
        "--remaining-only", action="store_true", help="Skip already verified normal/heavy probes"
    )
    args = parser.parse_args()
    if not args.live:
        raise SystemExit("No calls made. --live uses the existing intake/geographic allowances.")
    load_credentials_file(ROOT / "WASEL/.env")
    runtime = IntakeGeography(
        IntakeGeographySettings.load(ROOT / "WASEL/examples/routing-intake.toml")
    )
    budget = Budget(ROOT / "scratch/intake-playground/usage.sqlite3")
    endpoint = Endpoint(os.environ["OPENROUTER_API_KEY"], budget, True)
    endpoint.verify()
    endpoint.verify(audit=True)
    app = App(endpoint, runtime)
    cases = {
        case["reference"]: case["request"]["order"]
        for case in json.loads((ROOT / "WASEL/examples/geography/development.json").read_text())[
            "cases"
        ]
    }
    print(json.dumps({"before": budget.view(), "geography": runtime.view()}), flush=True)

    def report(label, session, *, turn=False):
        state = app.turn(session, "perfect") if turn else app.view(session)
        assert not state["last_error"], state["last_error"]
        if turn:
            assert state["model_calls_this_turn"] <= 6
        if not state["review"]["checks"]:
            print(
                json.dumps(
                    {
                        "probe": label,
                        "status": state["status"],
                        "issues": state["issues"],
                        "semantic": state["semantic_review"],
                    },
                    ensure_ascii=False,
                ),
                flush=True,
            )
            raise AssertionError("Live review did not retain current checks")
        result = state["review"]["checks"]["geo_resolution"]
        print(
            json.dumps(
                {
                    "probe": label,
                    "status": result["status"],
                    "branch": result.get("branch_id"),
                    "route": result.get("route_id"),
                    "reasons": result["reasons"],
                    "semantic": state["semantic_review"]["status"],
                    "model_calls_this_turn": state["model_calls_this_turn"],
                    "geographic_diagnostics": state["geography"]["diagnostics"],
                    "source_count": len(state["geography"]["sources"]),
                }
            ),
            flush=True,
        )
        return state, result

    if not args.weight_only and not args.remaining_only:
        session = app.new_session()
        flow = seed_review(
            session,
            order_overrides={
                "original_address": cases["dev-01"]["original_address"],
                "weight_kg": "10",
            },
        )
        state, normal = report("dev01_normal_connected", session, turn=True)
        assert normal["status"] == "resolved" and normal["route_id"] == "BM12"
        assert state["semantic_review"]["status"] == "passed"
        before_fingerprint = session.check_request.fingerprint()
        before_summary = flow.review().summary.message_reference

        # Structured correction is not an invented free-text conversation case.
        turn = flow.begin_turn("fixture-weight-correction", json.dumps({"weight_kg": "11"}))
        proposal = Proposal.model_validate(
            {
                "changes": [
                    {
                        "field": "weight_kg",
                        "value": "11",
                        "kind": "correction",
                        "evidence": [
                            {"message_id": "fixture-weight-correction", "excerpt": '"11"'}
                        ],
                    }
                ],
                "issues": [],
                "unresolved_fields": [],
                "resolutions": [],
                "intent": "no_change",
                "intent_evidence": [],
                "address_quality": "unknown",
                "address_evidence": [],
            }
        )

        async def supplied_unavailable(request):
            raise ReviewUnavailable()

        flow.semantic_reviewer = supplied_unavailable
        asyncio.run(flow.apply(proposal, turn=turn))
        flow.semantic_reviewer = None
        assert session.check_request.fingerprint() != before_fingerprint
        assert flow.review().summary.message_reference != before_summary
        assert flow.review().confirmation is None
        state, heavy = report("dev01_heavy_correction_connected", session, turn=True)
        assert heavy["status"] == "resolved" and heavy["route_id"] == "BC13"

    if not args.weight_only:
        dual = app.new_session()
        seed_review(
            dual,
            order_overrides={
                "original_address": cases["dev-19"]["original_address"],
                "weight_kg": "11",
            },
        )
        _, result = report("dev19_dual_route_heavy", dual)
        assert result["status"] == "resolved" and result["route_id"] == "BC12"

    missing = app.new_session()
    seed_review(
        missing,
        order_overrides={
            "original_address": cases["dev-01"]["original_address"],
            "weight_kg": None,
        },
    )
    state = app.turn(missing, "proceed")
    assert not state["last_error"], state["last_error"]
    assert "weight_kg" in state["missing"] and state["check_request"] is None
    # The original shared ledger may change through another preview/probe.
    # Assert this session made no geographic evaluation instead.
    assert getattr(missing, "geographic_diagnostics", None) is None
    # Print only the returned question for human review; never save a transcript.
    print(
        json.dumps({"probe": "required_weight", "reply": missing.transcript[-1]["text"]}),
        flush=True,
    )
    # Supply the existing structured weight field after the returned question.
    # This exercises proposal -> review -> live geography in one merchant turn.
    state = app.turn(missing, json.dumps({"weight_kg": "1"}))
    assert not state["last_error"], state["last_error"]
    assert state["model_calls_this_turn"] <= 6
    result = state["review"]["checks"]["geo_resolution"]
    assert result["status"] == "resolved" and result["route_id"] == "BM12"
    print(
        json.dumps(
            {
                "probe": "weight_answer_full_live_turn",
                "passed": True,
                "model_calls_this_turn": state["model_calls_this_turn"],
            }
        ),
        flush=True,
    )
    print(
        json.dumps(
            {"after": budget.view(), "geography": runtime.view(), "transcripts_saved": False}
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()

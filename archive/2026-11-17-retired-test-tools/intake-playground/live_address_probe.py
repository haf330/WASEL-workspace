"""Explicit paid replay of an owner-supplied invented-data conversation export.

No replacement conversation set is authored and no transcript is saved.
"""

import argparse
import json
import os
from pathlib import Path

from core import ROOT

# isort: split

from server import App, Budget, Endpoint
from wasel_runtime.geography.settings import load_credentials_file
from wasel_runtime.intake_geography import IntakeGeography, IntakeGeographySettings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--export", type=Path, required=True)
    parser.add_argument("--expect-address-fragment")
    parser.add_argument("--expect-partial", action="store_true")
    args = parser.parse_args()
    if not args.live:
        raise SystemExit("No calls made. --live uses the original intake/geographic ledgers.")
    source = json.loads(args.export.read_text())
    if source.get("synthetic") is not True:
        raise ValueError("Replay requires the owner's declared invented-data export")
    messages = [m["text"] for m in source["snapshot"]["transcript"] if m["role"] == "merchant"]
    load_credentials_file(ROOT / "WASEL/.env")
    runtime = IntakeGeography(
        IntakeGeographySettings.load(ROOT / "WASEL/examples/routing-intake.toml")
    )
    endpoint = Endpoint(
        os.environ["OPENROUTER_API_KEY"],
        Budget(ROOT / "scratch/intake-playground/usage.sqlite3"),
        True,
    )
    endpoint.verify()
    app = App(endpoint, runtime)
    session = app.new_session()
    before_geo = runtime.view()["reserved_usd"]
    print(
        json.dumps(
            {"before_intake": endpoint.budget.view(), "before_geography_reserved": before_geo}
        ),
        flush=True,
    )
    observed_early = False
    observed_evidence = False
    for number, message in enumerate(messages, 1):
        state = app.turn(session, message)
        assessment = state.get("address_assessment")
        run = state["address_assessment_run"]["diagnostics"] or {}
        observed_evidence = observed_evidence or run.get("evidence_http_requests", 0) > 0
        print(
            json.dumps(
                {
                    "turn": number,
                    "error": state["last_error"],
                    "status": state["status"],
                    "clarified_address": state["details"].get("clarified_address"),
                    "observations": len(state.get("address_observations", [])),
                    "assessment": assessment,
                    "assessment_run": run,
                    "complete": state["complete"],
                    "summary": bool(state["review"]["summary"]),
                    "model_starts": state["model_calls_this_turn"],
                    "reply": session.transcript[-1]["text"],
                },
                ensure_ascii=False,
            ),
            flush=True,
        )
        assert not state["last_error"], state["last_error"]
        assert state["model_calls_this_turn"] <= 6
        if not state["complete"] and assessment:
            observed_early = True
            assert state["review"]["checks"] is None and state["review"]["summary"] is None
    assert observed_early, "Partial address assessment must run before completion"
    assert observed_evidence, "Real address evidence lookup must be exercised"
    assert len(state["address_observations"]) >= 1
    if args.expect_address_fragment:
        assert (
            args.expect_address_fragment.casefold()
            in state["details"].get("clarified_address", "").casefold()
        )
    if args.expect_partial:
        assert not state["complete"] and not state["review"]["summary"]
    print(
        json.dumps(
            {
                "after_intake": endpoint.budget.view(),
                "geography": runtime.view(),
                "transcripts_saved": False,
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()

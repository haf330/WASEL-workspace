"""Explicit bounded live replay of the address-only slice of an owner export.

The known original address is seeded from the captured case, isolating dialogue
from first-message extraction. Identity, phone, weight and price are excluded.
No transcript is saved.
"""

import argparse
import json
import os
import re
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
    args = parser.parse_args()
    if not args.live:
        raise SystemExit("No calls made. --live uses the existing ledgers.")
    source = json.loads(args.export.read_text(encoding="utf-8"))
    if source.get("synthetic") is not True:
        raise ValueError("Requires an owner-declared synthetic export")
    snapshot = source["snapshot"]
    # Extract the original address excerpt only, not the identity-bearing order message.
    original = next(
        c["evidence"][0]["excerpt"]
        for c in snapshot["trace"][0]["proposal"]["changes"]
        if c["field"] == "original_address"
    )
    merchants = [m["text"] for m in snapshot["transcript"] if m["role"] == "merchant"]
    messages = [original, *merchants[1:4]]
    if len(messages) != 4 or any(re.search(r"\d[\d +()-]{5,}|@", m) for m in messages):
        raise ValueError("Probe requires the four-turn address-only case without contact details")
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
    # Use the already captured address as a reference precondition. This is not
    # an initial-extraction accuracy test and does not invent a new destination.
    session.details["original_address"] = original
    session.evidence["original_address"] = [{"message_id": "m1", "excerpt": original}]
    for number, message in enumerate(messages, 1):
        before = dict(session.details)
        state = app.turn(session, message)
        assessment = state.get("address_assessment") or {}
        reply = session.transcript[-1]["text"]
        print(
            json.dumps(
                {
                    "turn": number,
                    "error": state["last_error"],
                    "dialogue": state.get("address_dialogue_kind"),
                    "assessment": assessment.get("status"),
                    "place_information_count": len(assessment.get("place_information", [])),
                    "model_starts": state["model_calls_this_turn"],
                    "changed_fields": sorted(
                        k
                        for k in set(before) | set(state["details"])
                        if before.get(k) != state["details"].get(k)
                    ),
                    "reply": reply,
                },
                ensure_ascii=False,
            ),
            flush=True,
        )
        assert not state["last_error"], state["last_error"]
        assert state["model_calls_this_turn"] <= 6
        assert not state["complete"] and state["review"]["summary"] is None
        assert state["review"]["checks"] is None
        if number == 2:
            assert state["address_dialogue_kind"] == "cannot_identify"
            assert "بتقصد" not in reply and "Do you mean" not in reply
        if number >= 3:
            assert state["address_dialogue_kind"] == "place_question"
            assert state["details"] == before, "A place question must not edit delivery facts"
            assert message not in state["details"].get("clarified_address", "")
            assert "بتقصد" not in reply and "Do you mean" not in reply
            assert assessment.get("place_information"), "Actual grounded place information required"
            assert "Google Maps" in reply
    print(
        json.dumps(
            {
                "intake_budget": endpoint.budget.view(),
                "geography": runtime.view(),
                "transcripts_saved": False,
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()

"""Bounded synthetic contextual replay; optional existing non-address order fixture."""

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
    parser.add_argument("--with-order-fixture", action="store_true")
    args = parser.parse_args()
    if not args.live:
        raise SystemExit("No calls made; --live uses the original ledgers")
    source = json.loads(args.export.read_text(encoding="utf-8"))
    if source.get("synthetic") is not True:
        raise ValueError("Requires the owner's declared synthetic export")
    snapshot = source["snapshot"]
    # The first two identity-bearing messages are reduced to their actual address excerpts.
    first = snapshot["trace"][0]["proposal"]["address_statements"][0]["excerpt"]
    second = snapshot["trace"][1]["proposal"]["address_statements"][0]["excerpt"]
    merchants = [m["text"] for m in snapshot["transcript"] if m["role"] == "merchant"]
    prefix = snapshot["trace"][0]["proposal"]["intent_evidence"][0]["excerpt"]
    messages = [prefix + ", " + first, second, *merchants[2:5]]
    if len(messages) != 5 or any(re.search(r"\d[\d +()-]{5,}|@", m) for m in messages):
        raise ValueError("Requires the five-turn address discussion without contact details")
    if args.with_order_fixture:
        # Reuse the existing synthetic structured fixture, not the owner identity/contact fields.
        fixture = json.loads((ROOT / "WASEL/examples/order-checking/request.json").read_text())
        order = {
            k: v
            for k, v in fixture["order"].items()
            if k
            in (
                "customer_name",
                "customer_phone",
                "order_price",
                "currency",
                "parcel_count",
                "fragile",
            )
            and v is not None
        }
        order["weight_kg"] = next(
            c["value"]
            for c in snapshot["trace"][0]["proposal"]["changes"]
            if c["field"] == "weight_kg"
        )
        # These non-address facts are a validated fixture precondition, not an extraction claim.
        # Existing owner completion/approval wording, already used by the preserved live probes.
        messages += ["proceed", "perfect"]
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
    app, selected = App(endpoint, runtime), None
    session = app.new_session()  # Address and its interpretation are never pre-seeded.
    if args.with_order_fixture:
        from wasel_core.intake.state import Proposal

        fixture_text = json.dumps(order, ensure_ascii=False)
        from workflow import conversation

        session_flow = conversation(session)
        session_flow.begin_turn("fixture-context", fixture_text)
        evidence = [{"message_id": "fixture-context", "excerpt": fixture_text}]
        prepared = Proposal.model_validate(
            {
                "changes": [
                    {"field": k, "value": v, "kind": "addition", "evidence": evidence}
                    for k, v in order.items()
                ]
            }
        )
        # Only core local intake validation; no audit/checking/LLM/creation or complete flag.
        result = session.apply(prepared)
        if result["rejected"]:
            raise ValueError("Existing non-address fixture did not pass local validation")
        session.interpretation_pending = False
    failures = []
    for number, message in enumerate(messages, 1):
        before = dict(session.details)
        state = app.turn(session, message)
        reply = session.transcript[-1]["text"]
        print(
            json.dumps(
                {
                    "turn": number,
                    "error": state["last_error"],
                    "model_starts": state["model_calls_this_turn"],
                    "changed_fields": sorted(
                        k
                        for k in set(before) | set(state["details"])
                        if before.get(k) != state["details"].get(k)
                    ),
                    "lookup_count": len(state["address_lookups"]),
                    "selected_reference": (state.get("selected_place") or {}).get("reference"),
                    "address_quality": state["address_quality"],
                    "complete": state["complete"],
                    "semantic_status": state["semantic_review"]["status"],
                    "semantic_outstanding": state["semantic_review"]["outstanding_fields"],
                    "review_status": state["review"]["status"],
                    "normalizations": state["model_output_normalizations"],
                    "reply": reply,
                },
                ensure_ascii=False,
            ),
            flush=True,
        )
        try:
            assert not state["last_error"], state["last_error"]
            assert state["model_calls_this_turn"] <= 6
            if number <= 5:
                assert not state["complete"] and state["review"]["summary"] is None
            if number == 1:
                assert state["details"].get("original_address"), (
                    "Initial address must be saved without a seeded state"
                )
            if number == 3:
                assert state["details"] == before, "A place question must not mutate delivery facts"
                assert not state.get("selected_place"), "A question is not destination selection"
            if number == 4:
                selected = state.get("selected_place")
                assert selected, "Positive reference must identify the displayed candidate"
                assert state["address_quality"] == "adequate"
                assert state["details"].get("map_link") == selected["map_link"]
            if number == 5:
                assert state["details"] == before, (
                    "Repeated place identification should not create new facts"
                )
                assert (
                    selected
                    and (state.get("selected_place") or {}).get("reference")
                    == selected["reference"]
                )
            if number == 6:
                assert state["complete"] and state["review"]["summary"], (
                    "Completion did not produce a checked summary"
                )
                assert not state["review"]["confirmation"]
            if number == 7:
                assert state["review"]["confirmation"], (
                    "Approval must bind the actual prior full summary"
                )
                assert not state["review"]["company_creation_attempted"]
        except AssertionError as error:
            failures.append(
                {"turn": number, "reason": str(error) or "Premature completion/summary"}
            )
    print(
        json.dumps(
            {
                "intake_budget": endpoint.budget.view(),
                "geography": runtime.view(),
                "transcripts_saved": False,
                "failures": failures,
            }
        ),
        flush=True,
    )

    assert not failures, failures


if __name__ == "__main__":
    main()

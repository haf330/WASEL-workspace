"""Replay a missed-search turn with original address-only captured preconditions."""

import argparse
import json
import os
from pathlib import Path

from core import ROOT

# isort: split

from server import App, Budget, Endpoint
from wasel_core.intake.state import Proposal
from wasel_runtime.geography.settings import load_credentials_file
from wasel_runtime.intake_geography import IntakeGeography, IntakeGeographySettings
from workflow import conversation


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--export", type=Path, required=True)
    parser.add_argument(
        "--captured-decision",
        action="store_true",
        help="Replay the observed initial no-search decision; subsequent model calls are real.",
    )
    args = parser.parse_args()
    if not args.live:
        raise SystemExit("No calls made; --live uses existing ledgers")
    source = json.loads(args.export.read_text())
    if source.get("synthetic") is not True:
        raise ValueError("Requires the owner-declared synthetic export")
    trace = source["snapshot"]["trace"]
    first = next(
        c["evidence"][0]["excerpt"]
        for c in trace[0]["proposal"]["changes"]
        if c["field"] == "original_address"
    )
    second = trace[1]["proposal"]["address_evidence"][0]["excerpt"]
    third = trace[2]["proposal"]["address_evidence"][0]["excerpt"]
    excluded = [
        c["value"]
        for c in trace[0]["proposal"]["changes"]
        if c["field"] in ("customer_name", "customer_phone", "order_price", "weight_kg")
    ]
    if any(
        str(value).casefold() in snippet.casefold()
        for value in excluded
        for snippet in (first, second, third)
    ):
        raise ValueError("Address-only source reduction contains an excluded field")
    load_credentials_file(ROOT / "WASEL/.env")
    runtime = IntakeGeography(
        IntakeGeographySettings.load(ROOT / "WASEL/examples/routing-intake.toml")
    )

    class ReplayEndpoint(Endpoint):
        replayed = False

        def generate(self, messages, *, proposal, **kwargs):
            if args.captured_decision and proposal and not self.replayed:
                self.replayed = True
                # Reproduce the actual captured decision shape with its address-only evidence.
                return {
                    "tool_calls": [
                        {
                            "id": "captured-no-search",
                            "type": "function",
                            "function": {
                                "name": "propose_order_changes",
                                "arguments": json.dumps(
                                    {
                                        "changes": [],
                                        "address_quality": "needs_detail",
                                        "address_evidence": [
                                            {"message_id": "m3", "excerpt": third}
                                        ],
                                    }
                                ),
                            },
                        }
                    ]
                }, {"source": "captured_no_search_decision", "model_call": False}
            return super().generate(messages, proposal=proposal, **kwargs)

    endpoint = ReplayEndpoint(
        os.environ["OPENROUTER_API_KEY"],
        Budget(ROOT / "scratch/intake-playground/usage.sqlite3"),
        True,
    )
    endpoint.verify()
    app = App(endpoint, runtime)
    session = app.new_session()
    flow = conversation(session)
    for number, text in enumerate((first, second), 1):
        message_id = "m" + str(number)
        flow.begin_turn(message_id, text)
        refs = [{"message_id": message_id, "excerpt": text}]
        body = {"changes": [], "address_quality": "needs_detail", "address_evidence": refs}
        if number == 1:
            body["changes"] = [
                {"field": "original_address", "value": text, "kind": "addition", "evidence": refs}
            ]
        result = session.apply(Proposal.model_validate(body))
        assert not result["rejected"]
    # Accepted address + retained uncertain locality are captured test preconditions,
    # not a fresh extraction pass. No fabricated prior agent replies or other order data.
    session.address_challenged = True
    state = app.turn(session, third)
    lookups = state["address_lookups"]
    print(
        json.dumps(
            {
                "error": state["last_error"],
                "captured_initial_decision": args.captured_decision,
                "lookup_count": len(lookups),
                "lookup_statuses": [entry["result"]["status"] for entry in lookups],
                "finding_count": sum(len(entry["result"]["findings"]) for entry in lookups),
                "model_starts": state["model_calls_this_turn"],
                "handoffs": state["model_output_normalizations"],
                "selected": state["selected_place"] is not None,
                "complete": state["complete"],
                "summary": state["review"]["summary"] is not None,
                "saved_fields": list(session.trace[-1]["result"].get("saved_changes", {})),
                "reply": session.transcript[-1]["text"],
                "intake_budget": endpoint.budget.view(),
                "geography": runtime.view(),
            },
            ensure_ascii=False,
        ),
        flush=True,
    )
    assert not state["last_error"], state["last_error"]
    assert lookups, "The supplied place clues were not searched"
    assert state["model_calls_this_turn"] <= 6
    assert not state["selected_place"] and not state["complete"]
    assert state["review"]["summary"] is None
    assert any(entry["result"]["findings"] for entry in lookups), "No candidate evidence returned"


if __name__ == "__main__":
    main()

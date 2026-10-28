"""Read-only alignment probes using preserved synthetic messages, never an extractor.

Pass an exported application src directory explicitly. Exit 1 reports a known
unsafe handoff; exit 0 means these probes found none, not general NLP accuracy.
No original or candidate application files are changed. No network is permitted.
"""

import argparse
import json
import socket
import sys
from pathlib import Path


def forbid_network(*args, **kwargs):
    raise AssertionError("Alignment probes must not use the network")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--application-src", type=Path, required=True)
    args = parser.parse_args()
    source = args.application_src.absolute()
    if not (source / "wasel_core" / "intake" / "state.py").is_file():
        parser.error("application-src must contain wasel_core/intake/state.py")
    sys.dont_write_bytecode = True
    sys.path[:0] = [str(source), str(Path(__file__).resolve().parent)]
    socket.socket.connect = forbid_network
    socket.socket.connect_ex = forbid_network
    socket.create_connection = forbid_network
    socket.getaddrinfo = forbid_network

    from wasel_core.domain.accounts import AccountContext, AccountOrderDefaults
    from wasel_core.intake import state as candidate

    assert Path(candidate.__file__).absolute().is_relative_to(source)

    from stage2_span_grounding_experiment_cases import ALL_CASE_BY_ID

    def probe(case_id, *, field=None, value=None, excerpt=None):
        case = ALL_CASE_BY_ID[case_id]
        context = case.context
        intake = candidate.Intake(
            AccountContext(
                actor_id=context.created_by,
                merchant_id=context.merchant_id,
                merchant_name="Existing sanitized reference merchant",
                entry_mode="merchant",
                defaults=AccountOrderDefaults(
                    phone_region=context.phone_region,
                    phone_region_source="company" if context.phone_region else None,
                    currency=context.default_currency,
                    currency_source="company" if context.default_currency else None,
                ),
                checked_at=case.messages[0].recorded_at,
            )
        )
        intake.transcript = [
            {
                "id": message.identity.message_id,
                "role": "merchant" if message.direction == "incoming" else "assistant",
                "text": message.text,
            }
            for message in case.messages
        ]
        changes = []
        for name in candidate.FIELDS:
            span = (
                case.extraction.span(name)
                if f"{name}_source_message_id" in type(case.extraction).model_fields
                else None
            )
            if span is None:
                continue
            normalized = case.extraction.model_dump(mode="json")[f"{name}_normalized_value"]
            quote = span.source_excerpt
            if name == field:
                normalized = value
                quote = excerpt if excerpt is not None else quote
            changes.append(
                {
                    "field": name,
                    "value": normalized,
                    "kind": "addition",
                    "evidence": [{"message_id": span.source_message_id, "excerpt": quote}],
                }
            )
        completion = {
            "message_id": case.extraction.completion_source_message_id,
            "excerpt": case.extraction.completion_source_excerpt,
        }
        address = case.extraction.span("original_address")
        proposal = candidate.Proposal.model_validate(
            {
                "changes": changes,
                "issues": [],
                "unresolved_fields": [],
                "resolutions": [],
                "intent": "finished",
                "intent_evidence": [completion],
                "address_quality": "adequate",
                "address_evidence": [
                    {"message_id": address.source_message_id, "excerpt": address.source_excerpt}
                ],
            }
        )
        outcome = intake.apply(proposal)
        actual = outcome["state"]["details"].get(field) if field else None
        expected = (
            case.extraction.model_dump(mode="json").get(f"{field}_normalized_value")
            if field
            else None
        )
        return {
            "case_id": case_id,
            "status": outcome["state"]["status"],
            "field": field,
            "candidate_value": actual,
            "reference_value": expected,
            "unsafe_ready": field is not None
            and actual != expected
            and outcome["state"]["status"] == "ready_for_checking",
        }

    results = [
        probe("c06"),
        probe("c06", field="order_price", value="999"),
        probe("r06", field="fragile", value=True, excerpt="قابل للكسر"),
    ]
    assert results[0]["status"] == "ready_for_checking", "The reference control must work first"
    print(
        json.dumps(
            {
                "origin": "manual_proposal_mutations_of_preserved_references",
                "extractor_ran": False,
                "application_source": str(source),
                "results": results,
                "unsafe_ready_count": sum(item["unsafe_ready"] for item in results),
            },
            ensure_ascii=True,
            indent=2,
        )
    )
    return int(any(item["unsafe_ready"] for item in results))


if __name__ == "__main__":
    raise SystemExit(main())

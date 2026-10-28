"""Explicit paid semantic audits of preserved reference controls; never saves transcripts."""

import argparse
import json
import os
import sys

from core import FIELDS, ROOT, Intake, Proposal

# isort: split

from wasel_core.intake.semantic import AuditReport, audit_request

from server import PROMPT, REVIEW_PROMPT, Budget, Endpoint

sys.path.insert(0, str(ROOT / "experiments/stage2-span-grounding"))
from stage2_span_grounding_experiment_cases import ALL_CASE_BY_ID  # noqa: E402


def candidate(case_id, field=None, value=None, excerpt=None):
    case = ALL_CASE_BY_ID[case_id]
    intake = Intake()
    intake.transcript = [
        {
            "id": m.identity.message_id,
            "role": "merchant" if m.direction == "incoming" else "agent",
            "text": m.text,
        }
        for m in case.messages
    ]
    changes = []
    for name in FIELDS:
        if f"{name}_source_message_id" not in type(case.extraction).model_fields:
            continue
        span = case.extraction.span(name)
        if span is None:
            continue
        normalized = case.extraction.model_dump(mode="json")[f"{name}_normalized_value"]
        changes.append(
            {
                "field": name,
                "value": value if name == field else normalized,
                "kind": "addition",
                "evidence": [
                    {
                        "message_id": span.source_message_id,
                        "excerpt": excerpt if name == field and excerpt else span.source_excerpt,
                    }
                ],
            }
        )
    address = case.extraction.span("original_address")
    proposal = Proposal.model_validate(
        {
            "changes": changes,
            "issues": [],
            "resolutions": [],
            "unresolved_fields": [],
            "intent": "finished",
            "intent_evidence": [
                {
                    "message_id": case.extraction.completion_source_message_id,
                    "excerpt": case.extraction.completion_source_excerpt,
                }
            ],
            "address_quality": "adequate",
            "address_evidence": [
                {"message_id": address.source_message_id, "excerpt": address.source_excerpt}
            ],
        }
    )
    intake.apply(proposal)
    return audit_request(intake, proposal, None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--backup", action="store_true")
    args = parser.parse_args()
    if not args.live:
        raise SystemExit("No calls made; --live requires the existing intake authorization/budget.")
    key = os.environ.get("OPENROUTER_API_KEY", "")
    credentials = ROOT / "WASEL/.env"
    if not key and credentials.is_file():
        for line in credentials.read_text().splitlines():
            name, sep, value = line.partition("=")
            if sep and name.strip() == "OPENROUTER_API_KEY":
                key = value.strip().strip("\"'")
    budget = Budget(ROOT / "scratch/intake-playground/usage.sqlite3")
    print(json.dumps({"before": budget.view()}), flush=True)
    if float(budget.view()["remaining_reservation_usd"]) < 0.36:
        raise SystemExit("Insufficient reservation headroom; no inference.")
    endpoint = Endpoint(key, budget, True)
    cases = [
        ("c06", None, None, None),
        ("c06", "order_price", "999", None),
        ("r06", "fragile", True, "قابل للكسر"),
    ]
    for case_id, field, value, excerpt in cases:
        request = candidate(case_id, field, value, excerpt)
        message, usage = endpoint.generate(
            [
                {"role": "system", "content": REVIEW_PROMPT},
                {
                    "role": "user",
                    "content": json.dumps(
                        request | {"intake_instructions": PROMPT}, ensure_ascii=False
                    ),
                },
            ],
            proposal=False,
            audit=True,
            backup=args.backup,
            timeout=35,
        )
        report = AuditReport.model_validate_json(message.get("content", "")).check(request)
        findings = [f.field for f in report.findings]
        passed = field in findings if field else not findings
        print(
            json.dumps(
                {
                    "case": case_id,
                    "corrupted_field": field,
                    "passed": passed,
                    "finding_fields": findings,
                    "model": usage["model"],
                    "cost": usage["reported_cost_usd"],
                    "transcripts_saved": False,
                }
            ),
            flush=True,
        )
        if not passed:
            raise SystemExit(
                "Review acceptance control failed; inspect without claiming completion."
            )
    print(json.dumps({"after": budget.view()}), flush=True)


if __name__ == "__main__":
    main()

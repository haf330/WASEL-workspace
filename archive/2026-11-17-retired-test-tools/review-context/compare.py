"""Old versus compact semantic review request on labelled conversations (2026-11-16).

Each case in cases.json is built step by step with the application's Intake (one proposal per
merchant message), so the history holds the earlier value and its correction. Two variants:
clean (expected: no findings) and corrupted (expected: a finding on the named field). Each is
reviewed with the old request format and the compact one.

    cd WASEL && uv run python ../experiments/review-context/compare.py OUT            # offline
    cd WASEL && uv run python ../experiments/review-context/compare.py OUT --live     # paid

Offline builds and measures the requests only. --live needs approved labels and the owner's
go-ahead; it uses the playground's intake endpoint and budget (Luna on Azure).
"""

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/intake-playground"))
sys.path.insert(0, str(ROOT / "experiments/stage2-span-grounding"))
sys.path.insert(0, str(HERE))

from core import FIELDS, Intake, Proposal  # noqa: E402

# isort: split

from measure import INTAKE_PROMPT, NEW_REVIEW_PROMPT, OLD_REVIEW_PROMPT, old_payload  # noqa: E402
from server import shared_context  # noqa: E402
from stage2_span_grounding_experiment_cases import ALL_CASE_BY_ID  # noqa: E402
from wasel_core.intake.semantic import AuditReport, audit_request  # noqa: E402


def evidence(message_id, excerpt):
    return [{"message_id": message_id, "excerpt": excerpt}]


def build(spec, corrupted):
    case = ALL_CASE_BY_ID[spec["id"]]
    texts = {m.identity.message_id: m.text for m in case.messages}
    intake = Intake()
    intake.transcript = []
    values = case.extraction.model_dump(mode="json")
    target, proposal, completed = spec["field"], None, False
    for message in case.messages:
        # The conversation grows message by message: evidence must come from the newest one.
        intake.transcript.append(
            {
                "id": message.identity.message_id,
                "role": "merchant" if message.direction == "incoming" else "agent",
                "text": message.text,
            }
        )
        if message.direction != "incoming":
            continue
        mid, changes = message.identity.message_id, []
        for name in FIELDS:
            if f"{name}_source_message_id" not in type(case.extraction).model_fields:
                continue
            span = case.extraction.span(name)
            if span is None or span.source_message_id != mid:
                continue
            value = values[f"{name}_normalized_value"]
            if name == target and corrupted:
                if "corrupt" not in spec:
                    continue  # the correction is missed: the earlier value stays
                value = spec["corrupt"]  # a value the merchant never wrote
            known = intake.details.get(name)
            changes.append(
                {
                    "field": name,
                    "value": value,
                    "kind": "correction" if known is not None and known != value else "addition",
                    "evidence": evidence(mid, span.source_excerpt),
                }
            )
        earlier_here = spec.get("earlier_message") == mid
        final_span = case.extraction.span(target)
        correction_case = final_span is not None and final_span.source_message_id != mid
        if earlier_here and (corrupted or correction_case):
            excerpt = "قابل للكسر" if spec["id"] == "r06" else texts[mid]
            changes = [c for c in changes if c["field"] != target]
            changes.append(
                {
                    "field": target,
                    "value": spec["earlier"],
                    "kind": "addition",
                    "evidence": evidence(mid, excerpt),
                }
            )
        done = mid == case.extraction.completion_source_message_id
        after = completed and not done
        address = case.extraction.span("original_address")
        proposal = Proposal.model_validate(
            {
                "changes": changes,
                "issues": [],
                "resolutions": [],
                "unresolved_fields": [],
                # Before completion: continue; at it: finished; after it: no_change.
                "intent": "finished" if done else "no_change" if after else "continue",
                "intent_evidence": evidence(mid, case.extraction.completion_source_excerpt)
                if done
                else []
                if after
                else evidence(mid, texts[mid]),
                "address_quality": "adequate" if address.source_message_id == mid else "unknown",
                "address_evidence": evidence(mid, address.source_excerpt)
                if address.source_message_id == mid
                else [],
            }
        )
        intake.apply(proposal)
        completed = completed or done
    new = audit_request(intake, proposal, None)
    old = old_payload(new, intake.trace, [])
    encoded = json.dumps(
        {k: v for k, v in old.items() if k != "input_fingerprint"},
        ensure_ascii=False,
        sort_keys=True,
    )
    old["input_fingerprint"] = hashlib.sha256(encoded.encode()).hexdigest()
    return new, old


def messages(fmt, request):
    if fmt == "old":
        content = shared_context(request) | {"intake_instructions": INTAKE_PROMPT}
        system = OLD_REVIEW_PROMPT
    else:
        content, system = shared_context(request), NEW_REVIEW_PROMPT
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": json.dumps(content, ensure_ascii=False, separators=(",", ":"))},
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--formats", default="old,new", help="Which formats to run.")
    args = parser.parse_args()
    spec = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    if args.live and not spec["status"].startswith("APPROVED"):
        raise SystemExit("Live runs need approved labels.")
    args.output.mkdir(parents=True, exist_ok=False)
    endpoint = None
    if args.live:
        from server import Budget, Endpoint

        key = os.environ.get("OPENROUTER_API_KEY", "")
        credentials = ROOT / "WASEL/.env"
        if not key and credentials.is_file():
            for line in credentials.read_text().splitlines():
                name, sep, value = line.partition("=")
                if sep and name.strip() == "OPENROUTER_API_KEY":
                    key = value.strip().strip("\"'")
        budget = Budget(ROOT / "scratch/intake-playground/usage.sqlite3")
        endpoint = Endpoint(key, budget, True)
    rows = []
    for case in spec["cases"]:
        for corrupted in (False, True):
            new, old = build(case, corrupted)
            for fmt, request in (("old", old), ("new", new)):
                if fmt not in args.formats.split(","):
                    continue
                body = messages(fmt, request)
                row = {
                    "case": case["id"],
                    "variant": "corrupted" if corrupted else "clean",
                    "format": fmt,
                    "bytes": len(json.dumps(body, ensure_ascii=False).encode()),
                    "expected": [case["field"]] if corrupted else [],
                }
                if endpoint is not None:
                    message, usage = endpoint.generate(body, proposal=False, audit=True, timeout=35)
                    try:
                        report = AuditReport.model_validate_json(message.get("content", ""))
                        report.check(request)
                        found = sorted({f.field for f in report.findings})
                        row["findings"] = found
                        row["finding_explanations"] = [
                            {"field": f.field, "explanation": f.explanation}
                            for f in report.findings
                        ]
                        row["omissions"] = [o.model_dump(mode="json") for o in report.omissions]
                        row["correct"] = case["field"] in found if corrupted else not found
                    except Exception as error:  # an unusable answer is recorded, not hidden
                        row["error"] = f"{type(error).__name__}: {str(error)[:200]}"
                        row["raw"] = (message.get("content") or "")[:6000]
                        row["correct"] = False
                    row["cost_usd"] = usage.get("reported_cost_usd")
                rows.append(row)
                print(json.dumps(row, ensure_ascii=False), flush=True)
    (args.output / "results.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8"
    )


if __name__ == "__main__":
    main()

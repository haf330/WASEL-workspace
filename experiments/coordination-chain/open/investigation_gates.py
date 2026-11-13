"""Code checks for investigation order, sources and the existing narrow action authority.

The decider supplies interpretations. These checks establish provenance and sequence,
not the truth of an interpretation or the meaning of a free-text evidence question.
"""

from typing import Literal

from pydantic import Field
from wasel_core.coordination.compare import normalized_phone, phones_in
from wasel_core.domain.records import Record


class Quote(Record):
    # Source 0 is the actual opening merchant rejection, shown separately in gates.
    message: int = Field(ge=0)
    text: str = Field(min_length=1, max_length=1000)


class Evidence(Record):
    summary: str = Field(min_length=1, max_length=500)
    quotes: tuple[Quote, ...] = Field(min_length=1, max_length=8)


class Handling(Record):
    kind: Literal[
        "unchanged_delivery", "corrected_number_call", "needs_manager", "unknown"
    ]
    evidence: Evidence
    number: str | None = Field(default=None, max_length=80)
    previous_number: str | None = Field(default=None, max_length=80)


class Availability(Record):
    answer: Literal["yes", "no", "unknown"]
    evidence: Evidence


class Investigation(Record):
    driver_account: Evidence | None = None
    customer_account: Evidence | None = None
    obstacle: Evidence | None = None
    handling: Handling | None = None
    driver_trip: Availability | None = None
    customer_today: Availability | None = None


class GateRecord(Record):
    input_key: str
    evidence: Investigation


def validate_sources(evidence: Investigation, sources: dict[int, dict]) -> list[str]:
    points = [
        ("driver_account", evidence.driver_account, {"parcel_holder"}),
        ("customer_account", evidence.customer_account, {"merchant", "parcel_holder"}),
        ("obstacle", evidence.obstacle, {"merchant", "parcel_holder"}),
    ]
    if evidence.handling:
        points.append(
            ("handling", evidence.handling.evidence, {"merchant", "parcel_holder"})
        )
    if evidence.driver_trip:
        points.append(("driver_trip", evidence.driver_trip.evidence, {"parcel_holder"}))
    if evidence.customer_today:
        points.append(
            (
                "customer_today",
                evidence.customer_today.evidence,
                {"merchant", "parcel_holder"},
            )
        )
    problems = []
    for name, point, roles in points:
        if point is None:
            continue
        if not point.summary.strip():
            problems.append(f"{name} needs a nonblank summary.")
        for quote in point.quotes:
            source = sources.get(quote.message, {})
            if (
                source.get("from") not in roles
                or not quote.text.strip()
                or quote.text not in source.get("text", "")
            ):
                problems.append(
                    f"{name} must quote an incoming message from {', '.join(sorted(roles))}; "
                    f"message {quote.message} does not support that quote."
                )
            elif name == "driver_trip" and not source.get("current_holder", False):
                problems.append(
                    "driver_trip must quote the current driver's own incoming message."
                )
    return problems


def _numbers(text: str) -> set[str]:
    return phones_in(text)


def corrected_number_problem(
    evidence: Investigation, details: dict, sources: dict[int, dict]
) -> str | None:
    handling = evidence.handling
    if handling is None or handling.kind != "corrected_number_call":
        return None
    new = normalized_phone(handling.number or "", "LB")
    old = normalized_phone(handling.previous_number or "", "LB")
    if not new or not old or new == old:
        return "A corrected-number call needs two different phone numbers, before and after the correction."
    merchant_numbers = set()
    for quote in handling.evidence.quotes:
        if sources.get(quote.message, {}).get("from") == "merchant":
            merchant_numbers |= _numbers(quote.text)
    if new not in merchant_numbers:
        return "The corrected number must appear in a quoted merchant message."
    previous_numbers = set()
    for key in ("current", "originally_submitted"):
        previous_numbers |= _numbers(
            str((details.get(key) or {}).get("customer_phone", ""))
        )
    if evidence.driver_account:
        for quote in evidence.driver_account.quotes:
            previous_numbers |= _numbers(quote.text)
    if old not in previous_numbers:
        return "The previous number must come from the checked order details or the driver's quoted account."
    return None


def phase(evidence: Investigation, details_checked: bool) -> str:
    if not details_checked or not all(
        (evidence.driver_account, evidence.customer_account, evidence.obstacle)
    ):
        return "evidence"
    handling = evidence.handling
    if handling is None:
        return "handling"
    if handling.kind in ("needs_manager", "unknown"):
        return "manager"
    availability = (evidence.driver_trip, evidence.customer_today)
    if any(item and item.answer in ("no", "unknown") for item in availability):
        return "manager"
    if all(item and item.answer == "yes" for item in availability):
        return "ready"
    return "trip"


def questions(current_phase: str, evidence: Investigation) -> list[dict]:
    """Later capabilities have exact neutral wording, not a free negotiation field."""
    result = []
    if current_phase == "handling":
        result.append(
            {
                "purpose": "handling",
                "to": "merchant",
                "kind": "question",
                "question": "What can be done about this problem?",
            }
        )
    if current_phase == "trip":
        if evidence.driver_trip is None:
            result.append(
                {
                    "purpose": "driver_trip",
                    "to": "parcel_holder",
                    "kind": "question",
                    "question": "Can you still deliver this parcel on this trip?",
                }
            )
        if evidence.customer_today is None:
            result.append(
                {
                    "purpose": "customer_today",
                    "to": "merchant",
                    "kind": "question",
                    "question": "Has the customer said whether they can receive this parcel today?",
                }
            )
    if (
        current_phase == "ready"
        and evidence.handling
        and evidence.handling.kind == "corrected_number_call"
    ):
        result.append(
            {
                "purpose": "corrected_number_call",
                "to": "parcel_holder",
                "kind": "request",
                "question": f"Please call {normalized_phone(evidence.handling.number or '', 'LB')} "
                "and tell me what happens.",
            }
        )
    return result


def check_question(
    ask, current_phase: str, evidence: Investigation, call_already_sent: bool
) -> list[str]:
    if ask.purpose == "evidence":
        return (
            []
            if ask.kind == "question"
            else ["An evidence question cannot request an action."]
        )
    if ask.holder_step is not None:
        return [
            "Later capabilities address the current driver, not a previous holder step."
        ]
    if ask.purpose == "corrected_number_call" and call_already_sent:
        return [
            "The corrected-number call was already requested. Collect its result or report."
        ]
    expected = [
        item
        for item in questions(current_phase, evidence)
        if item["purpose"] == ask.purpose
    ]
    if not expected:
        return [
            f"{ask.purpose} is not available in phase {current_phase}. Collect evidence or report."
        ]
    item = expected[0]
    if (ask.to, ask.kind, ask.question.strip()) != (
        item["to"],
        item["kind"],
        item["question"],
    ):
        return [
            f"Use the available {ask.purpose} question exactly; do not propose an agreement or action."
        ]
    return []

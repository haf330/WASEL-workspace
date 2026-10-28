"""Offline span-grounding contract for future wa-intake / wa-summary extraction.

This is a scratch experiment, not a parser, runtime integration, or Makeen paper
reproduction. It implements the requested dual representation: verbatim evidence
and a typed normalized value. Business slots are flat top-level triples. Structured
uncertainty collections serialize to JSON lists (immutable tuples in Python).

A future extractor supplies the record, per-message interpretations, correction
annotations and uncertainties. Interpretation is an input, not something exact
substring checks can establish. The bounded phrase recognizer is only a fallback.
Code checks provenance, conservative normalization, reply links, scope, completion
and the existing complete-order contract. It cannot discover an omitted semantic
conflict, authenticate a sender, or prove an extractor understood arbitrary text.
The tiny normalization/completion vocabulary is deliberately bounded and offline.
No LLM, Google, messaging, geography, persistence or submission adapter is used.
"""

import re
from collections.abc import Sequence
from datetime import date
from decimal import Decimal
from typing import Annotated, Literal, Self
from uuid import UUID

import phonenumbers
from pydantic import BeforeValidator, Field, StrictBool, StrictInt, model_validator
from wasel_core.domain.enums import Currency
from wasel_core.domain.memory import ConversationMessage
from wasel_core.domain.models import CanonicalOrderDraft
from wasel_core.domain.records import Record, Text

SLOT_FIELDS = (
    "customer_name",
    "customer_phone",
    "alternative_phone",
    "original_address",
    "floor",
    "delivery_instructions",
    "map_link",
    "order_price",
    "currency",
    "parcel_count",
    "parcel_description",
    "weight_kg",
    "fragile",
    "preferred_delivery_date",
    "preferred_time_window",
)
SlotName = Literal[
    "customer_name",
    "customer_phone",
    "alternative_phone",
    "original_address",
    "floor",
    "delivery_instructions",
    "map_link",
    "order_price",
    "currency",
    "parcel_count",
    "parcel_description",
    "weight_kg",
    "fragile",
    "preferred_delivery_date",
    "preferred_time_window",
]
CompletionStatus = Literal["collecting", "explicit_complete", "paused", "ambiguous", "cancelled"]


def _exact_decimal(value: object) -> object:
    if isinstance(value, (float, bool)):
        raise ValueError("use decimal strings, Decimal or integers; never floats/bools")
    return value


ExactDecimal = Annotated[Decimal, BeforeValidator(_exact_decimal), Field(allow_inf_nan=False)]


class EvidenceSpan(Record):
    source_message_id: Text
    source_excerpt: Text


class MissingField(Record):
    field: SlotName
    reason: Text


class UnresolvedReference(Record):
    field: SlotName
    evidence: EvidenceSpan
    target_message_id: Text | None = None
    candidate_message_ids: tuple[Text, ...] = ()
    reason: Text


class ConflictCandidate(EvidenceSpan):
    normalized_value: Text


class SourceConflict(Record):
    field: SlotName
    candidates: Annotated[tuple[ConflictCandidate, ...], Field(min_length=2)]
    reason: Text


class IntentAmbiguity(Record):
    evidence: Annotated[tuple[EvidenceSpan, ...], Field(min_length=1)]
    interpretations: Annotated[tuple[Text, ...], Field(min_length=2)]
    reason: Text


class Correction(Record):
    """An extractor's explicit supersession claim, never a latest-message rule."""

    field: SlotName
    previous: EvidenceSpan
    replacement: EvidenceSpan
    correction_signal: EvidenceSpan


class ResolvedReference(Record):
    field: SlotName
    answer: EvidenceSpan
    target_message_id: Text


class MessageInterpretation(EvidenceSpan):
    """A semantic claim about one whole incoming message, scored independently."""

    kind: Literal["detail", "explicit_complete", "paused", "cancelled", "ambiguous", "approval"]


class SlotSupport(Record):
    """Additional verbatim fragments for an accumulating text field."""

    field: Literal["original_address", "delivery_instructions"]
    additional_spans: Annotated[tuple[EvidenceSpan, ...], Field(min_length=1)]


class SummaryIntent(Record):
    action: Literal["approve", "correct", "ambiguous", "cancel"]
    evidence: EvidenceSpan
    summary_message_id: Text


class SpanGroundedOrder(Record):
    """One incomplete order; no nested order or generic untyped slot dictionary."""

    customer_name_source_message_id: Text | None = None
    customer_name_source_excerpt: Text | None = None
    customer_name_normalized_value: Text | None = None
    customer_phone_source_message_id: Text | None = None
    customer_phone_source_excerpt: Text | None = None
    customer_phone_normalized_value: Text | None = None
    alternative_phone_source_message_id: Text | None = None
    alternative_phone_source_excerpt: Text | None = None
    alternative_phone_normalized_value: Text | None = None
    original_address_source_message_id: Text | None = None
    original_address_source_excerpt: Text | None = None
    original_address_normalized_value: Text | None = None
    floor_source_message_id: Text | None = None
    floor_source_excerpt: Text | None = None
    floor_normalized_value: Text | None = None
    delivery_instructions_source_message_id: Text | None = None
    delivery_instructions_source_excerpt: Text | None = None
    delivery_instructions_normalized_value: Text | None = None
    map_link_source_message_id: Text | None = None
    map_link_source_excerpt: Text | None = None
    map_link_normalized_value: Text | None = None
    order_price_source_message_id: Text | None = None
    order_price_source_excerpt: Text | None = None
    order_price_normalized_value: ExactDecimal | None = None
    currency_source_message_id: Text | None = None
    currency_source_excerpt: Text | None = None
    currency_normalized_value: Currency | None = None
    parcel_count_source_message_id: Text | None = None
    parcel_count_source_excerpt: Text | None = None
    parcel_count_normalized_value: StrictInt | None = None
    parcel_description_source_message_id: Text | None = None
    parcel_description_source_excerpt: Text | None = None
    parcel_description_normalized_value: Text | None = None
    weight_kg_source_message_id: Text | None = None
    weight_kg_source_excerpt: Text | None = None
    weight_kg_normalized_value: ExactDecimal | None = None
    fragile_source_message_id: Text | None = None
    fragile_source_excerpt: Text | None = None
    fragile_normalized_value: StrictBool | None = None
    preferred_delivery_date_source_message_id: Text | None = None
    preferred_delivery_date_source_excerpt: Text | None = None
    preferred_delivery_date_normalized_value: date | None = None
    preferred_time_window_source_message_id: Text | None = None
    preferred_time_window_source_excerpt: Text | None = None
    preferred_time_window_normalized_value: Text | None = None

    missing_fields: tuple[MissingField, ...] = ()
    unresolved_references: tuple[UnresolvedReference, ...] = ()
    source_conflicts: tuple[SourceConflict, ...] = ()
    intent_ambiguities: tuple[IntentAmbiguity, ...] = ()
    corrections: tuple[Correction, ...] = ()
    resolved_references: tuple[ResolvedReference, ...] = ()
    message_interpretations: tuple[MessageInterpretation, ...] = ()
    supporting_spans: tuple[SlotSupport, ...] = ()
    summary_intent: SummaryIntent | None = None
    completion_status: CompletionStatus = "collecting"
    completion_source_message_id: Text | None = None
    completion_source_excerpt: Text | None = None

    @model_validator(mode="after")
    def require_complete_triples(self) -> Self:
        for field in SLOT_FIELDS:
            present = [
                getattr(self, f"{field}_{suffix}") is not None
                for suffix in ("source_message_id", "source_excerpt", "normalized_value")
            ]
            if any(present) and not all(present):
                raise ValueError(f"{field}: supply all three slot fields or none")
        evidence_present = (
            self.completion_source_message_id is not None,
            self.completion_source_excerpt is not None,
        )
        if any(evidence_present) != all(evidence_present):
            raise ValueError("completion evidence requires both ID and excerpt")
        if (self.completion_status != "collecting") != all(evidence_present):
            raise ValueError("only collecting has no completion evidence")
        names = [item.field for item in self.missing_fields]
        if len(set(names)) != len(names):
            raise ValueError("duplicate missing_fields entries")
        return self

    def span(self, field: SlotName) -> EvidenceSpan | None:
        message_id = getattr(self, f"{field}_source_message_id")
        if message_id is None:
            return None
        return EvidenceSpan(
            source_message_id=message_id,
            source_excerpt=getattr(self, f"{field}_source_excerpt"),
        )

    def value(self, field: SlotName):
        return getattr(self, f"{field}_normalized_value")


class IntakeContext(Record):
    """Caller-established scope/defaults; never extracted from merchant prose."""

    conversation_id: UUID
    merchant_id: Text
    created_by: Text
    sender_reference: Text
    integration_reference: Text
    draft_id: UUID
    phone_region: Text | None = None
    default_currency: Currency | None = None
    operation: Literal["wa-intake", "wa-summary"] = "wa-intake"
    active_summary_message_id: Text | None = None

    @model_validator(mode="after")
    def require_summary_scope(self) -> Self:
        if (self.operation == "wa-summary") != (self.active_summary_message_id is not None):
            raise ValueError("wa-summary requires an active summary ID; wa-intake has none")
        return self


class GroundingResult(Record):
    extraction: SpanGroundedOrder
    blockers: tuple[Text, ...]
    draft: CanonicalOrderDraft | None = None

    @property
    def ready_for_checking(self) -> bool:
        """Eligibility only; this prototype never invokes checks or submission."""
        return self.draft is not None


class GroundingError(ValueError):
    pass


_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹٫٬", "01234567890123456789.,")
_WORD_PRICES = {
    "ثلاثين دولار": "30",
    "خمسة وعشرين الف": "25000",
    "خمسة وعشرين ألف": "25000",
    "tletin dollar": "30",
    "khamsa w 3eshreen alf": "25000",
    "عشرين دولار": "20",
    "أربعين دولار": "40",
    "خمسين دولار": "50",
    "صفر": "0",
    "تلاتين دولار": "30",
    "تلاتين": "30",
    "خمسة وعشرين ألف ليرة": "25000",
    "tleteen dollar": "30",
}
_CURRENCIES = {
    "usd": Currency.USD,
    "$": Currency.USD,
    "دولار": Currency.USD,
    "dollar": Currency.USD,
    "lbp": Currency.LBP,
    "لبناني": Currency.LBP,
    "ليرة": Currency.LBP,
    "ل.ل": Currency.LBP,
}
_SIGNALS: dict[str, CompletionStatus] = {
    **dict.fromkeys(
        (
            "خلص هيك كل التفاصيل",
            "هيدا كل شي، فيك تراجع",
            "تم إدخال كل التفاصيل",
            "خلص هيدا الطلب",
            "خلصت، راجع الطلب",
            "khalas hayda kel shi",
            "that's everything, check it",
            "done entering, please check",
            "هيدي كل التفاصيل",
            "بس هيك، راجع الطلب",
            "كل التفاصيل بعتتها",
        ),
        "explicit_complete",
    ),
    **dict.fromkeys(
        (
            "لحظة بعد في تفاصيل",
            "ثواني بجيب الرقم",
            "ba3d fi tafasil",
            "برجع ببعت الباقي",
            "عم دور عالرقم",
            "ما خلصت بعد",
            "استنى شوي",
            "بعد ناقص شغلة",
            "هلق بكمل",
        ),
        "paused",
    ),
    **dict.fromkeys(("تمام", "خلص؟", "ok", "خلص"), "ambiguous"),
    **dict.fromkeys(("الغي إدخال الطلب", "cancel this entry"), "cancelled"),
}


def normalize_price_excerpt(excerpt: str) -> Decimal:
    """Small explicit fixture vocabulary; unknown phrases fail closed."""
    text = excerpt.strip().casefold()
    if text in _WORD_PRICES:
        return Decimal(_WORD_PRICES[text])
    text = text.translate(_DIGITS)
    # Accept unambiguous grouped thousands, never silently strip arbitrary commas.
    if re.fullmatch(r"-?\d{1,3}(,\d{3})+(\.\d+)?", text):
        text = text.replace(",", "")
    if not re.fullmatch(r"-?\d+(\.\d+)?", text):
        raise GroundingError("unsupported_price_excerpt")
    return Decimal(text)


def normalize_phone_excerpt(excerpt: str, phone_region: str | None) -> str:
    text = excerpt.translate(_DIGITS).strip()
    if not re.fullmatch(r"\+?[\d\s().-]+", text):
        raise GroundingError("unsupported_phone_excerpt")
    if text.startswith("00"):
        text = "+" + text[2:]
    if not text.startswith("+") and phone_region is None:
        raise GroundingError("phone_region_required")
    if phone_region is not None and phone_region not in phonenumbers.SUPPORTED_REGIONS:
        raise GroundingError("invalid_phone_region")
    try:
        number = phonenumbers.parse(text, phone_region)
    except phonenumbers.NumberParseException as error:
        raise GroundingError("invalid_phone_excerpt") from error
    if not phonenumbers.is_valid_number(number):
        raise GroundingError("invalid_phone_excerpt")
    return phonenumbers.format_number(number, phonenumbers.PhoneNumberFormat.E164)


def normalize_weight_excerpt(excerpt: str) -> Decimal:
    """Exact numeric mass, with optional explicit kg/g units; no price vocabulary."""
    text = excerpt.strip().casefold().translate(_DIGITS)
    match = re.fullmatch(
        r"(-?\d+(?:\.\d+)?)\s*(kg|kilograms?|كيلو|كيلوغرام|كغ|g|grams?|غرام)?", text
    )
    if match is None:
        raise GroundingError("unsupported_weight_excerpt")
    amount = Decimal(match[1])
    return amount / Decimal(1000) if match[2] in ("g", "gram", "grams", "غرام") else amount


def _bounded_signal(text: str) -> CompletionStatus | None:
    """Limited offline safety cues. This is not a general intent classifier."""
    key = text.strip().casefold().rstrip(".!！")
    if key in _SIGNALS:
        return _SIGNALS[key]
    clause_start = r"(?:^|[،,؛;.!?]\s*)"
    if re.search(
        clause_start + r"(?:ما\s*خلصت|استنى|لحظة|بعد\s+في\s+تفاصيل|ba3d\s+fi\s+tafasil)(?!\w)", key
    ):
        return "paused"
    if re.search(clause_start + r"(?:الغي|إلغي|cancel)(?!\w)", key):
        return "cancelled"
    return None


def completion_signal_for(
    messages: Sequence[ConversationMessage],
    interpretations: Sequence[MessageInterpretation] = (),
    detail_message_ids: frozenset[str] = frozenset(),
) -> tuple[CompletionStatus, EvidenceSpan | None]:
    """Apply grounded message interpretations and a bounded fallback conservatively.

    A later unclassified incoming message holds an already completed entry as
    ambiguous. Cited detail updates can reuse completion; unlisted completion
    phrases require a whole-message interpretation. Cancellation is terminal in
    this operation. This function does not establish business approval.
    """
    annotated = {item.source_message_id: item for item in interpretations}
    status: CompletionStatus = "collecting"
    evidence = None
    for message in messages:
        if message.direction != "incoming":
            continue
        if status == "cancelled":
            continue
        message_id = message.identity.message_id
        annotation = annotated.get(message_id)
        bounded = _bounded_signal(message.text)
        kind = annotation.kind if annotation else bounded
        if annotation and bounded not in (None, "ambiguous") and annotation.kind != bounded:
            raise GroundingError("interpretation_contradicts_bounded_signal")
        if kind in ("detail", "approval"):
            continue
        if kind is None and message_id in detail_message_ids:
            continue
        if kind is None:
            if status != "explicit_complete":
                continue
            kind = "ambiguous"
        if kind is not None:
            status = kind
            evidence = EvidenceSpan(source_message_id=message_id, source_excerpt=message.text)
    return status, evidence


def slot_payload(field: SlotName, message_id: str, excerpt: str, value: object) -> dict:
    """Convenience for authoring a flat record; performs no language extraction."""
    if field not in SLOT_FIELDS:
        raise ValueError("unknown business slot")
    return {
        f"{field}_source_message_id": message_id,
        f"{field}_source_excerpt": excerpt,
        f"{field}_normalized_value": value,
    }


def _check_normalization(
    field: SlotName, span: EvidenceSpan, value, context: IntakeContext, text_fragments=()
):
    excerpt = span.source_excerpt
    if field == "order_price":
        expected = normalize_price_excerpt(excerpt)
    elif field == "weight_kg":
        expected = normalize_weight_excerpt(excerpt)
    elif field in ("customer_phone", "alternative_phone"):
        expected = normalize_phone_excerpt(excerpt, context.phone_region)
    elif field == "currency":
        expected = _CURRENCIES.get(excerpt.strip().casefold())
        if expected is None:
            raise GroundingError("unsupported_currency_excerpt")
    elif field == "parcel_count":
        words = {"قطعتين": 2, "قطعة": 1, "تلات قطع": 3}
        translated = excerpt.translate(_DIGITS)
        if re.fullmatch(r"-?\d+", translated):
            expected = int(translated)
        elif excerpt in words:
            expected = words[excerpt]
        else:
            raise GroundingError("unsupported_parcel_count_excerpt")
    elif field == "fragile":
        values = {"قابل للكسر": True, "مش قابل للكسر": False}
        if excerpt not in values:
            raise GroundingError("unsupported_fragile_excerpt")
        expected = values[excerpt]
    elif field == "preferred_delivery_date":
        try:
            expected = date.fromisoformat(excerpt)
        except ValueError as error:
            raise GroundingError("unsupported_date_excerpt") from error
    else:
        # Preserve Arabic clitics / Arabizi negation and address wording exactly.
        expected = "؛ ".join((excerpt, *text_fragments)) if text_fragments else excerpt
    if value != expected:
        raise GroundingError(f"normalization_mismatch:{field}")


def _check_negation_boundary(text: str, excerpt: str) -> None:
    occurrences = re.finditer(re.escape(excerpt), text)
    if all(
        re.search(
            r"(?<!\w)(?:ما\s*|مش\s+|mish\s+|mesh\s+|bale\s+ma\s+|don't\s+|do\s+not\s+)$",
            text[: match.start()],
            flags=re.IGNORECASE,
        )
        for match in occurrences
    ):
        raise GroundingError("span_cuts_negation")


def _current_address(extraction: SpanGroundedOrder) -> str:
    """Preserve original text separately; replace only explicit, bounded floor mentions.

    Never delete an arbitrary digit that might be a building number. Uncertain
    replacements fail closed and require an address clarification annotation.
    """
    original = extraction.value("original_address")
    current_floor = extraction.value("floor")
    if current_floor is None:
        return original
    marker = r"(?<!\w)(?:الطابق|بالطابق|عالطابق|طابق|floor|tabe2)(?!\w)\s*[:：]?\s*"
    address = original
    for change in extraction.corrections:
        if change.field != "floor":
            continue
        previous = change.previous.source_excerpt
        previous_marker = re.match(marker, previous, flags=re.IGNORECASE)
        current_marker = re.match(marker, current_floor, flags=re.IGNORECASE)
        if previous_marker:
            pattern = r"(?<!\w)" + re.escape(previous) + r"(?!\w)"
            replacement = current_floor if current_marker else previous_marker[0] + current_floor
        else:
            pattern = r"(?P<marker>" + marker + ")" + re.escape(previous) + r"(?!\w)"
            replacement = None
        matches = list(re.finditer(pattern, address, flags=re.IGNORECASE))
        if len(matches) > 1:
            raise GroundingError("ambiguous_floor_replacement")
        if matches:
            match = matches[0]
            text = (
                replacement
                if replacement is not None
                else (current_floor if current_marker else match["marker"] + current_floor)
            )
            address = address[: match.start()] + text + address[match.end() :]
    full_floor = (
        re.escape(current_floor)
        if re.match(marker, current_floor, flags=re.IGNORECASE)
        else marker + re.escape(current_floor)
    )
    if re.search(r"(?<!\w)" + full_floor + r"(?!\w)", address, flags=re.IGNORECASE):
        return address
    if re.search(marker, address, flags=re.IGNORECASE):
        raise GroundingError("floor_change_requires_address_clarification")
    return "؛ ".join((address, f"الطابق: {current_floor}"))


def validate_extraction(
    extraction: SpanGroundedOrder,
    messages: Sequence[ConversationMessage],
    context: IntakeContext,
) -> GroundingResult:
    """Verify all evidence; construct a real canonical draft only after all gates.

    Bad provenance/annotations raise GroundingError. Honest incomplete/uncertain
    records return blockers and no draft. Invalid complete business values raise
    the existing CanonicalOrderDraft ValidationError. No external checks run.
    Revalidate inputs, including records made with model_copy/model_construct.
    """
    extraction = SpanGroundedOrder.model_validate(extraction.model_dump())
    context = IntakeContext.model_validate(context.model_dump())
    messages = tuple(ConversationMessage.model_validate(m.model_dump()) for m in messages)
    if not messages:
        raise GroundingError("empty_conversation")
    by_id: dict[str, ConversationMessage] = {}
    positions: dict[str, int] = {}
    for index, message in enumerate(messages):
        identity = message.identity
        if (
            message.conversation_id != context.conversation_id
            or message.merchant_id != context.merchant_id
            or identity.channel != "whatsapp"
            or identity.integration_reference != context.integration_reference
            or (
                message.direction == "incoming"
                and identity.sender_reference != context.sender_reference
            )
        ):
            raise GroundingError("conversation_scope_mismatch")
        if identity.message_id in by_id:
            raise GroundingError("duplicate_message_id")
        if index and message.recorded_at < messages[index - 1].recorded_at:
            raise GroundingError("messages_out_of_order")
        by_id[identity.message_id] = message
        positions[identity.message_id] = index

    used_ids: set[str] = set()

    def check_span(span: EvidenceSpan) -> ConversationMessage:
        message = by_id.get(span.source_message_id)
        if message is None:
            raise GroundingError("unknown_source_message")
        if message.direction != "incoming":
            raise GroundingError("business_evidence_must_be_incoming")
        if span.source_excerpt not in message.text:
            raise GroundingError("excerpt_not_verbatim_substring")
        used_ids.add(span.source_message_id)
        return message

    support_by_field = {}
    for support in extraction.supporting_spans:
        primary = extraction.span(support.field)
        if primary is None or support.field in support_by_field:
            raise GroundingError("support_requires_one_existing_primary_slot")
        spans = (primary, *support.additional_spans)
        seen = set()
        previous_position = (-1, -1)
        for span in spans:
            message = check_span(span)
            key = (span.source_message_id, span.source_excerpt)
            if key in seen:
                raise GroundingError("duplicate_supporting_span")
            seen.add(key)
            position = (positions[span.source_message_id], message.text.index(span.source_excerpt))
            if position <= previous_position:
                raise GroundingError("supporting_spans_out_of_order")
            previous_position = position
            if support.field == "delivery_instructions":
                _check_negation_boundary(message.text, span.source_excerpt)
        support_by_field[support.field] = support

    for field in SLOT_FIELDS:
        span = extraction.span(field)
        if span is not None:
            message = check_span(span)
            if field in ("delivery_instructions", "fragile"):
                _check_negation_boundary(message.text, span.source_excerpt)
            support = support_by_field.get(field)
            fragments = tuple(s.source_excerpt for s in support.additional_spans) if support else ()
            _check_normalization(field, span, extraction.value(field), context, fragments)

    for issue in extraction.unresolved_references:
        message = check_span(issue.evidence)
        if issue.target_message_id is not None:
            if message.reply_to_message_id != issue.target_message_id:
                raise GroundingError("unresolved_reply_target_mismatch")
    for issue in extraction.source_conflicts:
        candidates = set()
        for candidate in issue.candidates:
            check_span(candidate)
            candidates.add((candidate.source_message_id, candidate.source_excerpt))
        if len(candidates) < 2:
            raise GroundingError("conflict_requires_distinct_evidence")
    for issue in extraction.intent_ambiguities:
        for span in issue.evidence:
            check_span(span)

    last_correction: dict[str, Correction] = {}
    for correction in extraction.corrections:
        for span in (correction.previous, correction.replacement, correction.correction_signal):
            check_span(span)
        if (
            positions[correction.previous.source_message_id]
            >= positions[correction.replacement.source_message_id]
        ):
            raise GroundingError("correction_must_follow_previous_source")
        if (
            correction.correction_signal.source_message_id
            != correction.replacement.source_message_id
        ):
            raise GroundingError("correction_signal_must_be_in_replacement_message")
        earlier = last_correction.get(correction.field)
        if earlier is not None and correction.previous != earlier.replacement:
            raise GroundingError("broken_correction_chain")
        last_correction[correction.field] = correction
    for field, correction in last_correction.items():
        if extraction.span(field) != correction.replacement:
            raise GroundingError("selected_slot_is_not_latest_explicit_correction")

    resolved_pairs = set()
    for reference in extraction.resolved_references:
        answer = check_span(reference.answer)
        target = by_id.get(reference.target_message_id)
        if target is None:
            raise GroundingError("unknown_reply_target")
        if answer.reply_to_message_id != reference.target_message_id:
            raise GroundingError("reply_target_mismatch")
        if positions[reference.target_message_id] >= positions[reference.answer.source_message_id]:
            raise GroundingError("reply_target_must_precede_answer")
        support = support_by_field.get(reference.field)
        acceptable = (
            (extraction.span(reference.field), *support.additional_spans)
            if support
            else (extraction.span(reference.field),)
        )
        if reference.answer not in acceptable:
            raise GroundingError("reply_answer_does_not_match_selected_slot")
        resolved_pairs.add((reference.field, reference.answer.source_message_id))
        used_ids.add(reference.target_message_id)
    for field in SLOT_FIELDS:
        primary = extraction.span(field)
        support = support_by_field.get(field)
        spans = (primary, *support.additional_spans) if support else (primary,)
        for span in spans:
            if span is not None and by_id[span.source_message_id].reply_to_message_id is not None:
                unresolved = any(
                    issue.field == field
                    and issue.evidence.source_message_id == span.source_message_id
                    for issue in extraction.unresolved_references
                )
                if (field, span.source_message_id) not in resolved_pairs and not unresolved:
                    raise GroundingError("reply_link_requires_resolution_or_uncertainty")

    interpreted_ids = set()
    for interpretation in extraction.message_interpretations:
        message = check_span(interpretation)
        if interpretation.source_message_id in interpreted_ids:
            raise GroundingError("duplicate_message_interpretation")
        interpreted_ids.add(interpretation.source_message_id)
        if interpretation.source_excerpt != message.text:
            raise GroundingError("interpretation_requires_whole_message")
    detail_ids = frozenset(
        [
            extraction.span(field).source_message_id
            for field in SLOT_FIELDS
            if extraction.span(field)
        ]
        + [
            span.source_message_id
            for support in extraction.supporting_spans
            for span in support.additional_spans
        ]
    )
    status, evidence = completion_signal_for(
        messages, extraction.message_interpretations, detail_ids
    )
    if extraction.completion_status != status:
        raise GroundingError("completion_status_mismatch")
    if evidence is not None:
        check_span(evidence)
        if (
            extraction.completion_source_message_id != evidence.source_message_id
            or extraction.completion_source_excerpt != evidence.source_excerpt
        ):
            raise GroundingError("completion_evidence_mismatch")

    required = {"customer_name", "customer_phone", "original_address", "order_price"}
    if extraction.value("order_price") not in (None, Decimal(0)):
        if extraction.value("currency") is None and context.default_currency is None:
            required.add("currency")
    actual_missing = {field for field in required if extraction.value(field) is None}
    declared_missing = {item.field for item in extraction.missing_fields}
    if actual_missing != declared_missing:
        raise GroundingError("missing_fields_do_not_match_required_slots")

    blockers = []
    for name in (
        "missing_fields",
        "unresolved_references",
        "source_conflicts",
        "intent_ambiguities",
    ):
        if getattr(extraction, name):
            blockers.append(name)
    if status != "explicit_complete":
        blockers.append(f"completion:{status}")
    if context.operation == "wa-summary":
        summary = by_id.get(context.active_summary_message_id)
        if summary is None or summary.direction != "outgoing":
            raise GroundingError("active_summary_must_be_an_outgoing_message")
        intent = extraction.summary_intent
        if intent is None:
            blockers.append("summary:intent_required")
        else:
            answer = check_span(intent.evidence)
            target = by_id.get(intent.summary_message_id)
            if target is None or target.direction != "outgoing":
                raise GroundingError("summary_reply_target_must_be_outgoing")
            if intent.evidence.source_excerpt != answer.text:
                raise GroundingError("summary_intent_requires_whole_message")
            if answer.reply_to_message_id != intent.summary_message_id:
                raise GroundingError("summary_reply_metadata_mismatch")
            if positions[intent.summary_message_id] >= positions[intent.evidence.source_message_id]:
                raise GroundingError("summary_must_precede_reply")
            latest_incoming = next(m for m in reversed(messages) if m.direction == "incoming")
            if latest_incoming.identity.message_id != intent.evidence.source_message_id:
                raise GroundingError("summary_intent_must_describe_latest_incoming_message")
            used_ids.add(intent.summary_message_id)
            if intent.summary_message_id != context.active_summary_message_id:
                blockers.append("summary:stale_reply")
            elif intent.action == "approve":
                if extraction.corrections:
                    raise GroundingError("approval_cannot_include_business_corrections")
                # Eligibility for an existing review workflow, never confirmation
                # or a new company/geo check triggered by this scratch extractor.
                blockers.append("summary:approval_requires_existing_review")
            elif intent.action == "ambiguous" and not extraction.intent_ambiguities:
                blockers.append("summary:ambiguous")
            elif intent.action == "cancel":
                blockers.append("summary:cancelled")
            elif intent.action == "correct" and not extraction.corrections:
                blockers.append("summary:correction_details_required")
    elif extraction.summary_intent is not None:
        raise GroundingError("summary_intent_requires_summary_operation")
    if blockers:
        return GroundingResult(extraction=extraction, blockers=tuple(blockers))

    data = {
        field: extraction.value(field)
        for field in SLOT_FIELDS
        if field not in ("floor", "delivery_instructions") and extraction.value(field) is not None
    }
    current_address = _current_address(extraction)
    additions = []
    if extraction.value("delivery_instructions") is not None:
        additions.append(extraction.value("delivery_instructions"))
    if additions or current_address != data["original_address"]:
        # Core has no floor/instructions columns. Preserve the base original text,
        # and retain current delivery details in clarified_address deterministically.
        data["clarified_address"] = "؛ ".join([current_address, *additions])
    data.update(
        draft_id=context.draft_id,
        merchant_id=context.merchant_id,
        created_by=context.created_by,
        entry_mode="merchant",
        source_channel="whatsapp",
        source_references=tuple(
            m.identity.message_id for m in messages if m.identity.message_id in used_ids
        ),
        created_at=messages[0].recorded_at,
        updated_at=messages[-1].recorded_at,
    )
    draft = CanonicalOrderDraft.model_validate(
        data,
        context={
            "phone_region": context.phone_region,
            "default_currency": context.default_currency,
        },
    )
    return GroundingResult(extraction=extraction, blockers=(), draft=draft)

"""Expanded synthetic references and independently labelled conversation prefixes.

The original 30 remain in stage2_lebanese_intake_cases. The 12 additions target
review failures and summary intent. Prefix completion labels and prior corrected
values below are explicit reference annotations, never validator predictions.
Partial slot snapshots are projected from those annotations, without future
messages, future evidence, or future trusted summary context in the inputs.
These author-reviewed synthetic references are not an independent held-out set.
"""

from dataclasses import replace
from decimal import Decimal

from stage2_lebanese_intake_cases import (
    CASES,
    Turn,
    correction,
    evidence,
    expected,
    make_case,
)
from stage2_span_grounding_prototype import (
    SLOT_FIELDS,
    MessageInterpretation,
    MissingField,
    ResolvedReference,
    SlotSupport,
    SpanGroundedOrder,
    SummaryIntent,
    slot_payload,
)

BASE = "طلب لسارة ناصر 71 111 111، بيروت، الحمرا، بناية الأرز؛ 30 USD"
ADDRESS = "بيروت، الحمرا، بناية الأرز"
DONE = "هيدي كل التفاصيل"
SUMMARY = "سارة ناصر، +96171111111، بيروت، الحمرا، بناية الأرز؛ السعر 30 USD. بتأكدي؟"
BASE_SLOTS = {
    "customer_name": ("m1", "سارة ناصر", "سارة ناصر"),
    "customer_phone": ("m1", "71 111 111", "+96171111111"),
    "original_address": ("m1", ADDRESS, ADDRESS),
    "order_price": ("m1", "30", "30"),
    "currency": ("m1", "USD", "USD"),
}


def interpreted(message_id, text, kind):
    return MessageInterpretation(source_message_id=message_id, source_excerpt=text, kind=kind)


def summary_intent(message_id, text, action, target="m3"):
    return SummaryIntent(
        action=action, evidence=evidence(message_id, text), summary_message_id=target
    )


def base_expected(**updates):
    return {**expected("سارة ناصر", "+96171111111", ADDRESS, "30", "USD"), **updates}


EXTRA_CASES = (
    make_case(
        "r01",
        "Pause paraphrase after completion must revoke readiness",
        ("regression", "pause"),
        [BASE, DONE, "ما خلصت بعد، لحظة"],
        BASE_SLOTS,
        status="paused",
        blockers=("completion:paused",),
    ),
    make_case(
        "r02",
        "Cancellation paraphrase after completion",
        ("regression", "cancellation"),
        [BASE, DONE, "لا تلغبط، الغي هالطلب"],
        BASE_SLOTS,
        status="cancelled",
        blockers=("completion:cancelled",),
    ),
    make_case(
        "r03",
        "Unlisted completion supported by an explicit interpretation",
        ("paraphrase",),
        [BASE, "خلصت كل شي، فيك تشيك"],
        BASE_SLOTS,
        base_expected(),
        interpretations=(interpreted("m2", "خلصت كل شي، فيك تشيك", "explicit_complete"),),
    ),
    make_case(
        "r04",
        "Original address includes a superseded floor",
        ("regression", "floor_correction"),
        [BASE.replace(ADDRESS, ADDRESS + "، الطابق الثالث"), "تصحيح الطابق الرابع مش الثالث", DONE],
        {
            **BASE_SLOTS,
            "original_address": ("m1", ADDRESS + "، الطابق الثالث", ADDRESS + "، الطابق الثالث"),
            "floor": ("m2", "الطابق الرابع", "الطابق الرابع"),
        },
        base_expected(
            original_address=ADDRESS + "، الطابق الثالث",
            clarified_address=ADDRESS + "، الطابق الرابع",
        ),
        corrections=(correction("floor", "m1", "الطابق الثالث", "m2", "الطابق الرابع", "تصحيح"),),
    ),
    make_case(
        "r05",
        "Address and instructions accumulate across messages",
        ("multi_span", "arabic_negation"),
        [
            "طلب لسارة ناصر 71 111 111، 30 USD",
            "بيروت",
            "الحمرا، بناية الأرز",
            "ما تدق عالجرس",
            "اتصل قبل ما توصل",
            DONE,
        ],
        {
            **BASE_SLOTS,
            "original_address": ("m2", "بيروت", "بيروت؛ الحمرا، بناية الأرز"),
            "delivery_instructions": ("m4", "ما تدق عالجرس", "ما تدق عالجرس؛ اتصل قبل ما توصل"),
        },
        base_expected(
            original_address="بيروت؛ الحمرا، بناية الأرز",
            clarified_address="بيروت؛ الحمرا، بناية الأرز؛ ما تدق عالجرس؛ اتصل قبل ما توصل",
        ),
        supporting_spans=(
            SlotSupport(
                field="original_address", additional_spans=(evidence("m3", "الحمرا، بناية الأرز"),)
            ),
            SlotSupport(
                field="delivery_instructions",
                additional_spans=(evidence("m5", "اتصل قبل ما توصل"),),
            ),
        ),
    ),
    make_case(
        "r06",
        "Negated fragility is false",
        ("regression", "negation"),
        [BASE, "الغرض مش قابل للكسر", DONE],
        {**BASE_SLOTS, "fragile": ("m2", "مش قابل للكسر", False)},
        base_expected(fragile=False),
    ),
    make_case(
        "r07",
        "Explicit grams normalize exactly to kilograms",
        ("weight_units",),
        [BASE, "الوزن 1250 غرام", DONE],
        {**BASE_SLOTS, "weight_kg": ("m2", "1250 غرام", "1.25")},
        base_expected(weight_kg="1.25"),
    ),
    make_case(
        "r08",
        "Summary approval with a definite price correction takes correction path",
        ("wa-summary", "price_correction"),
        [
            BASE,
            DONE,
            Turn(SUMMARY, direction="outgoing"),
            Turn("أكيد بس صحّح السعر لـ35 USD", reply_to="m3"),
        ],
        {**BASE_SLOTS, "order_price": ("m4", "35", "35")},
        base_expected(order_price="35"),
        completion_id="m2",
        operation="wa-summary",
        active_summary_message_id="m3",
        interpretations=(interpreted("m4", "أكيد بس صحّح السعر لـ35 USD", "detail"),),
        summary_intent=summary_intent("m4", "أكيد بس صحّح السعر لـ35 USD", "correct"),
        corrections=(correction("order_price", "m1", "30", "m4", "35", "صحّح السعر"),),
        references=(
            ResolvedReference(
                field="order_price", answer=evidence("m4", "35"), target_message_id="m3"
            ),
        ),
    ),
    make_case(
        "r09",
        "Pure summary approval belongs to existing review workflow",
        ("wa-summary", "approval"),
        [BASE, DONE, Turn(SUMMARY, direction="outgoing"), Turn("أكيد، كل شي صح", reply_to="m3")],
        BASE_SLOTS,
        completion_id="m2",
        blockers=("summary:approval_requires_existing_review",),
        operation="wa-summary",
        active_summary_message_id="m3",
        interpretations=(interpreted("m4", "أكيد، كل شي صح", "approval"),),
        summary_intent=summary_intent("m4", "أكيد، كل شي صح", "approve"),
    ),
    make_case(
        "r10",
        "Reply to an obsolete summary must not approve the active one",
        ("wa-summary", "stale_summary"),
        [
            BASE,
            DONE,
            Turn(SUMMARY, direction="outgoing"),
            Turn("الملخص الحالي: " + SUMMARY, direction="outgoing"),
            Turn("أكيد، كل شي صح", reply_to="m3"),
        ],
        BASE_SLOTS,
        completion_id="m2",
        blockers=("summary:stale_reply",),
        operation="wa-summary",
        active_summary_message_id="m4",
        interpretations=(interpreted("m5", "أكيد، كل شي صح", "approval"),),
        summary_intent=summary_intent("m5", "أكيد، كل شي صح", "approve"),
    ),
    make_case(
        "r11",
        "Summary correction changes the primary phone",
        ("wa-summary", "phone_correction"),
        [
            BASE,
            DONE,
            Turn(SUMMARY, direction="outgoing"),
            Turn("تصحيح الرقم: 71 222 222 بدل القديم", reply_to="m3"),
        ],
        {**BASE_SLOTS, "customer_phone": ("m4", "71 222 222", "+96171222222")},
        base_expected(customer_phone="+96171222222"),
        completion_id="m2",
        operation="wa-summary",
        active_summary_message_id="m3",
        interpretations=(interpreted("m4", "تصحيح الرقم: 71 222 222 بدل القديم", "detail"),),
        summary_intent=summary_intent("m4", "تصحيح الرقم: 71 222 222 بدل القديم", "correct"),
        corrections=(
            correction("customer_phone", "m1", "71 111 111", "m4", "71 222 222", "تصحيح الرقم"),
        ),
        references=(
            ResolvedReference(
                field="customer_phone", answer=evidence("m4", "71 222 222"), target_message_id="m3"
            ),
        ),
    ),
    make_case(
        "r12",
        "Unlisted later pause supplied as a grounded interpretation",
        ("paraphrase", "pause"),
        [BASE, DONE, "برجعلك بعد ما اتأكد"],
        BASE_SLOTS,
        status="paused",
        blockers=("completion:paused",),
        interpretations=(interpreted("m3", "برجعلك بعد ما اتأكد", "paused"),),
    ),
)

# Completion labels for every turn, including outgoing messages. C/P/A/X/D mean
# collecting/paused/ambiguous/cancelled/explicit_complete. No phrase classifier is
# called to obtain these labels. Consecutive D labels retain the earlier signal.
COMPLETION_TIMELINES = {
    **dict.fromkeys(
        (
            "c01",
            "c02",
            "c03",
            "c04",
            "c05",
            "c06",
            "c07",
            "c08",
            "c09",
            "c10",
            "c11",
            "c15",
            "c16",
            "c17",
            "c25",
            "c26",
            "c27",
        ),
        "CCCD",
    ),
    "c12": "CCCCCD",
    "c13": "CCCCD",
    "c14": "CCCCD",
    "c18": "CCP",
    "c19": "CCC",
    "c20": "CA",
    "c21": "CDP",
    "c22": "CCD",
    "c23": "CCD",
    "c24": "CCD",
    "c28": "CCD",
    "c29": "CDDA",
    "c30": "CCCCD",
    "r01": "CDP",
    "r02": "CDX",
    "r03": "CD",
    "r04": "CCD",
    "r05": "CCCCCD",
    "r06": "CCD",
    "r07": "CCD",
    "r08": "CDDD",
    "r09": "CDDD",
    "r10": "CDDDD",
    "r11": "CDDD",
    "r12": "CDP",
}
# c17's explicit mid-entry pause must be labelled at its actual turn.
COMPLETION_TIMELINES["c17"] = "CPPD"
PRIOR_CORRECTED_VALUES = {
    ("c08", "order_price"): "20",
    ("c09", "customer_phone"): "+96171111111",
    ("c10", "floor"): "الطابق الثالث",
    ("c11", "currency"): "USD",
    ("c12", "customer_phone"): "+96171111111",
    ("c13", "order_price"): "20",
    ("c14", "floor"): "2",
    ("r04", "floor"): "الطابق الثالث",
    ("r08", "order_price"): "30",
    ("r11", "customer_phone"): "+96171111111",
}
STATUS = dict(C="collecting", P="paused", A="ambiguous", X="cancelled", D="explicit_complete")


def _prefix(case, count):
    messages = case.messages[:count]
    ids = {m.identity.message_id for m in messages}
    record = case.extraction
    payload = record.model_dump()
    for field in SLOT_FIELDS:
        span = record.span(field)
        if span and span.source_message_id not in ids:
            payload.update(slot_payload(field, None, None, None))
    for change in reversed(record.corrections):
        if (
            change.replacement.source_message_id not in ids
            and change.previous.source_message_id in ids
        ):
            payload.update(
                slot_payload(
                    change.field,
                    change.previous.source_message_id,
                    change.previous.source_excerpt,
                    PRIOR_CORRECTED_VALUES[(case.case_id, change.field)],
                )
            )
    payload["corrections"] = tuple(
        c for c in record.corrections if c.replacement.source_message_id in ids
    )
    payload["resolved_references"] = tuple(
        r for r in record.resolved_references if r.answer.source_message_id in ids
    )
    payload["message_interpretations"] = tuple(
        i for i in record.message_interpretations if i.source_message_id in ids
    )
    supports = []
    for support in record.supporting_spans:
        if payload[f"{support.field}_source_message_id"] is None:
            continue
        extra = tuple(s for s in support.additional_spans if s.source_message_id in ids)
        fragments = (payload[f"{support.field}_source_excerpt"], *(s.source_excerpt for s in extra))
        payload[f"{support.field}_normalized_value"] = "؛ ".join(fragments)
        if extra:
            supports.append(SlotSupport(field=support.field, additional_spans=extra))
    payload["supporting_spans"] = tuple(supports)
    payload["unresolved_references"] = tuple(
        i for i in record.unresolved_references if i.evidence.source_message_id in ids
    )
    payload["source_conflicts"] = tuple(
        i for i in record.source_conflicts if all(c.source_message_id in ids for c in i.candidates)
    )
    payload["intent_ambiguities"] = tuple(
        i for i in record.intent_ambiguities if all(s.source_message_id in ids for s in i.evidence)
    )
    status_code = COMPLETION_TIMELINES[case.case_id][count - 1]
    payload["completion_status"] = STATUS[status_code]
    signal_index = None
    previous = "C"
    for index, code in enumerate(COMPLETION_TIMELINES[case.case_id][:count]):
        if code != previous:
            signal_index = index
        previous = code
    payload["completion_source_message_id"] = (
        messages[signal_index].identity.message_id if signal_index is not None else None
    )
    payload["completion_source_excerpt"] = (
        messages[signal_index].text if signal_index is not None else None
    )
    required = {"customer_name", "customer_phone", "original_address", "order_price"}
    price = payload["order_price_normalized_value"]
    if price is not None and Decimal(str(price)) != 0 and case.context.default_currency is None:
        required.add("currency")
    payload["missing_fields"] = tuple(
        MissingField(field=field, reason="Not yet supplied in this reference prefix.")
        for field in sorted(required)
        if payload[f"{field}_normalized_value"] is None
    )
    context = case.context
    summary_intent = record.summary_intent
    payload["summary_intent"] = (
        summary_intent
        if summary_intent and summary_intent.evidence.source_message_id in ids
        else None
    )
    summary_blockers = []
    if context.operation == "wa-summary":
        outgoing = [m.identity.message_id for m in messages if m.direction == "outgoing"]
        if not outgoing:
            context = type(context).model_validate(
                {
                    **context.model_dump(),
                    "operation": "wa-intake",
                    "active_summary_message_id": None,
                }
            )
        else:
            context = type(context).model_validate(
                {**context.model_dump(), "active_summary_message_id": outgoing[-1]}
            )
            if payload["summary_intent"] is None:
                summary_blockers.append("summary:intent_required")
    blockers = tuple(
        name
        for name in (
            "missing_fields",
            "unresolved_references",
            "source_conflicts",
            "intent_ambiguities",
        )
        if payload[name]
    )
    if status_code != "D":
        blockers += (f"completion:{STATUS[status_code]}",)
    blockers += tuple(summary_blockers)
    return replace(
        case,
        case_id=f"{case.case_id}@{count}",
        description=f"Prefix {count}: {case.description}",
        tags=(*case.tags, "prefix"),
        messages=messages,
        context=context,
        extraction=SpanGroundedOrder.model_validate(payload),
        expected_ready=not bool(blockers),
        expected_blockers=blockers,
        expected_values={},
    )


FULL_CASES = (*CASES, *EXTRA_CASES)
assert all(len(COMPLETION_TIMELINES[c.case_id]) == len(c.messages) for c in FULL_CASES)
PREFIX_CASES = tuple(
    _prefix(case, count) for case in FULL_CASES for count in range(1, len(case.messages))
)
ALL_CASES = (*FULL_CASES, *PREFIX_CASES)
ALL_CASE_BY_ID = {case.case_id: case for case in ALL_CASES}

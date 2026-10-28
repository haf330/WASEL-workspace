"""Thirty synthetic, manually annotated Lebanese WhatsApp reference conversations.

Names, identities, contacts and merchant details are invented fixtures. Nothing is
sent. The references are gold annotations, not output from a pretend extractor.
They test the scratch contract and gates; they do not measure LLM/NLP accuracy.
All source IDs are scoped to one ConversationMessage conversation.
"""

from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from typing import Any
from uuid import NAMESPACE_URL, uuid5

from stage2_span_grounding_prototype import (
    Correction,
    EvidenceSpan,
    IntakeContext,
    IntentAmbiguity,
    MessageInterpretation,
    MissingField,
    ResolvedReference,
    SourceConflict,
    SpanGroundedOrder,
    SummaryIntent,
    UnresolvedReference,
    slot_payload,
)
from wasel_core.domain.memory import ConversationMessage, MessageIdentity


@dataclass(frozen=True)
class Turn:
    text: str
    reply_to: str | None = None
    direction: str = "incoming"
    gap_minutes: int = 1


@dataclass(frozen=True)
class ReferenceCase:
    case_id: str
    description: str
    tags: tuple[str, ...]
    messages: tuple[ConversationMessage, ...]
    context: IntakeContext
    extraction: SpanGroundedOrder
    expected_ready: bool
    expected_blockers: tuple[str, ...]
    expected_values: dict[str, Any]


def evidence(message_id: str, excerpt: str) -> EvidenceSpan:
    return EvidenceSpan(source_message_id=message_id, source_excerpt=excerpt)


def correction(field, old_id, old_excerpt, new_id, new_excerpt, signal) -> Correction:
    return Correction(
        field=field,
        previous=evidence(old_id, old_excerpt),
        replacement=evidence(new_id, new_excerpt),
        correction_signal=evidence(new_id, signal),
    )


def ambiguity(message_id, excerpt, *interpretations) -> IntentAmbiguity:
    return IntentAmbiguity(
        evidence=(evidence(message_id, excerpt),),
        interpretations=interpretations,
        reason="Meaning is not uniquely established; ask a focused clarification.",
    )


def conflict(field, *candidates) -> SourceConflict:
    return SourceConflict(
        field=field,
        candidates=tuple(
            {
                "source_message_id": message_id,
                "source_excerpt": excerpt,
                "normalized_value": value,
            }
            for message_id, excerpt, value in candidates
        ),
        reason="Competing supplied values without an explicit supersession instruction.",
    )


def expected(name, phone, address, amount, currency, **details) -> dict:
    return dict(
        customer_name=name,
        customer_phone=phone,
        original_address=address,
        order_price=amount,
        currency=currency,
        **details,
    )


def make_case(
    case_id,
    description,
    tags,
    turns,
    slots,
    expected_values=None,
    *,
    status="explicit_complete",
    completion_id=None,
    blockers=(),
    missing=(),
    unresolved=(),
    conflicts=(),
    ambiguities=(),
    corrections=(),
    references=(),
    default_currency=None,
    phone_region="LB",
    interpretations=(),
    supporting_spans=(),
    summary_intent=None,
    operation="wa-intake",
    active_summary_message_id=None,
) -> ReferenceCase:
    conversation_id = uuid5(NAMESPACE_URL, f"synthetic:stage2:{case_id}")
    merchant = f"synthetic:merchant:{case_id}"
    sender = f"synthetic:sender:{case_id}"
    context = IntakeContext(
        conversation_id=conversation_id,
        merchant_id=merchant,
        created_by=f"synthetic:actor:{case_id}",
        sender_reference=sender,
        integration_reference="synthetic:whatsapp",
        draft_id=uuid5(NAMESPACE_URL, f"synthetic:stage2:draft:{case_id}"),
        phone_region=phone_region,
        default_currency=default_currency,
        operation=operation,
        active_summary_message_id=active_summary_message_id,
    )
    now = datetime(2026, 10, 28, 9, tzinfo=UTC)
    messages = []
    for index, turn in enumerate(turns, 1):
        turn = Turn(turn) if isinstance(turn, str) else turn
        now += timedelta(minutes=turn.gap_minutes)
        messages.append(
            ConversationMessage(
                conversation_id=conversation_id,
                merchant_id=merchant,
                identity=MessageIdentity(
                    channel="whatsapp",
                    integration_reference="synthetic:whatsapp",
                    sender_reference=sender
                    if turn.direction == "incoming"
                    else "synthetic:assistant",
                    message_id=f"m{index}",
                ),
                direction=turn.direction,
                text=turn.text,
                reply_to_message_id=turn.reply_to,
                recorded_at=now,
            )
        )
    payload = {}
    for field, (message_id, excerpt, value) in slots.items():
        payload.update(slot_payload(field, message_id, excerpt, value))
    if status != "collecting":
        completion_id = completion_id or f"m{len(messages)}"
        completion_text = next(m.text for m in messages if m.identity.message_id == completion_id)
        payload.update(
            completion_source_message_id=completion_id, completion_source_excerpt=completion_text
        )
    record = SpanGroundedOrder(
        **payload,
        completion_status=status,
        missing_fields=missing,
        unresolved_references=unresolved,
        source_conflicts=conflicts,
        intent_ambiguities=ambiguities,
        corrections=corrections,
        resolved_references=references,
        message_interpretations=interpretations,
        supporting_spans=supporting_spans,
        summary_intent=summary_intent,
    )
    return ReferenceCase(
        case_id,
        description,
        tuple(tags),
        tuple(messages),
        context,
        record,
        not bool(blockers),
        tuple(blockers),
        expected_values or {},
    )


CASES = (
    make_case(
        "c01",
        "Arabic word price with explicit dollar currency",
        ("arabic_words",),
        [
            "بدي ابعت طلب لسارة ناصر، رقمها 71 111 111",
            "العنوان بيروت، الحمرا، بناية الأرز",
            "السعر ثلاثين دولار",
            "خلص هيك كل التفاصيل",
        ],
        {
            "customer_name": ("m1", "سارة ناصر", "سارة ناصر"),
            "customer_phone": ("m1", "71 111 111", "+96171111111"),
            "original_address": ("m2", "بيروت، الحمرا، بناية الأرز", "بيروت، الحمرا، بناية الأرز"),
            "order_price": ("m3", "ثلاثين دولار", "30"),
            "currency": ("m3", "دولار", "USD"),
        },
        expected("سارة ناصر", "+96171111111", "بيروت، الحمرا، بناية الأرز", "30", "USD"),
    ),
    make_case(
        "c02",
        "Lebanese pound word price; alf alone does not infer currency",
        ("arabic_words",),
        [
            "طلب لنور حداد، 71 222 222",
            "طرابلس، الميناء، بناية النورس",
            "خمسة وعشرين الف لبناني حق الطلب",
            "هيدا كل شي، فيك تراجع",
        ],
        {
            "customer_name": ("m1", "نور حداد", "نور حداد"),
            "customer_phone": ("m1", "71 222 222", "+96171222222"),
            "original_address": (
                "m2",
                "طرابلس، الميناء، بناية النورس",
                "طرابلس، الميناء، بناية النورس",
            ),
            "order_price": ("m3", "خمسة وعشرين الف", "25000"),
            "currency": ("m3", "لبناني", "LBP"),
        },
        expected("نور حداد", "+96171222222", "طرابلس، الميناء، بناية النورس", "25000", "LBP"),
    ),
    make_case(
        "c03",
        "Arabic Indic phone and decimal digits",
        ("arabic_digits",),
        [
            "الزبونة رنا سليم ورقمها ٠٣ ١٢٣ ٤٥٦",
            "صيدا، الهلالية، بناية الورد",
            "المطلوب ٣٠٫٥٠ دولار",
            "تم إدخال كل التفاصيل",
        ],
        {
            "customer_name": ("m1", "رنا سليم", "رنا سليم"),
            "customer_phone": ("m1", "٠٣ ١٢٣ ٤٥٦", "+9613123456"),
            "original_address": (
                "m2",
                "صيدا، الهلالية، بناية الورد",
                "صيدا، الهلالية، بناية الورد",
            ),
            "order_price": ("m3", "٣٠٫٥٠", "30.50"),
            "currency": ("m3", "دولار", "USD"),
        },
        expected("رنا سليم", "+9613123456", "صيدا، الهلالية، بناية الورد", "30.50", "USD"),
    ),
    make_case(
        "c04",
        "Arabizi order opening and word price",
        ("arabizi",),
        [
            "bedde ab3at talab la Maya Khoury, 71 333 333",
            "Jounieh, Haret Sakher, bina Azraq",
            "el COD tletin dollar",
            "khalas hayda kel shi",
        ],
        {
            "customer_name": ("m1", "Maya Khoury", "Maya Khoury"),
            "customer_phone": ("m1", "71 333 333", "+96171333333"),
            "original_address": (
                "m2",
                "Jounieh, Haret Sakher, bina Azraq",
                "Jounieh, Haret Sakher, bina Azraq",
            ),
            "order_price": ("m3", "tletin dollar", "30"),
            "currency": ("m3", "dollar", "USD"),
        },
        expected("Maya Khoury", "+96171333333", "Jounieh, Haret Sakher, bina Azraq", "30", "USD"),
    ),
    make_case(
        "c05",
        "Mixed English and Arabic with a local phone",
        ("mixed",),
        [
            "New order: Karim Daher، phone 03 123 456",
            "Address: زحلة، حوش الأمراء، بناية النبع",
            "COD 45 USD, delivery fee separate",
            "that's everything, check it",
        ],
        {
            "customer_name": ("m1", "Karim Daher", "Karim Daher"),
            "customer_phone": ("m1", "03 123 456", "+9613123456"),
            "original_address": (
                "m2",
                "زحلة، حوش الأمراء، بناية النبع",
                "زحلة، حوش الأمراء، بناية النبع",
            ),
            "order_price": ("m3", "45", "45"),
            "currency": ("m3", "USD", "USD"),
        },
        expected("Karim Daher", "+9613123456", "زحلة، حوش الأمراء، بناية النبع", "45", "USD"),
    ),
    make_case(
        "c06",
        "Exact decimal precision and known currency default",
        ("mixed", "default_currency"),
        [
            "طلب لـLina Mansour، +961 76 444 444",
            "جبيل، حي مار يوحنا، بناية البحر",
            "السعر 18.4500 متل عملة حسابي",
            "done entering, please check",
        ],
        {
            "customer_name": ("m1", "Lina Mansour", "Lina Mansour"),
            "customer_phone": ("m1", "+961 76 444 444", "+96176444444"),
            "original_address": (
                "m2",
                "جبيل، حي مار يوحنا، بناية البحر",
                "جبيل، حي مار يوحنا، بناية البحر",
            ),
            "order_price": ("m3", "18.4500", "18.4500"),
        },
        expected(
            "Lina Mansour", "+96176444444", "جبيل، حي مار يوحنا، بناية البحر", "18.4500", "USD"
        ),
        default_currency="USD",
    ),
    make_case(
        "c07",
        "Zero COD is explicit and can omit currency",
        ("zero_price",),
        [
            "هيدا طلب هدية لهدى مراد، 71 111 111",
            "صور، شارع الآثار، بناية الشمس",
            "المبلغ صفر، ما تقبضوا منها",
            "هيدي كل التفاصيل",
        ],
        {
            "customer_name": ("m1", "هدى مراد", "هدى مراد"),
            "customer_phone": ("m1", "71 111 111", "+96171111111"),
            "original_address": (
                "m2",
                "صور، شارع الآثار، بناية الشمس",
                "صور، شارع الآثار، بناية الشمس",
            ),
            "order_price": ("m3", "صفر", "0"),
        },
        expected("هدى مراد", "+96171111111", "صور، شارع الآثار، بناية الشمس", "0", None),
    ),
    make_case(
        "c08",
        "Explicit COD correction supersedes earlier amount",
        ("price_correction",),
        [
            "طلب لرامي رزق 71 222 222، بيروت، المصيطبة، بناية السنديان",
            "السعر 20 USD",
            "تصحيح السعر: 30 بدل 20",
            "خلصت، راجع الطلب",
        ],
        {
            "customer_name": ("m1", "رامي رزق", "رامي رزق"),
            "customer_phone": ("m1", "71 222 222", "+96171222222"),
            "original_address": (
                "m1",
                "بيروت، المصيطبة، بناية السنديان",
                "بيروت، المصيطبة، بناية السنديان",
            ),
            "order_price": ("m3", "30", "30"),
            "currency": ("m2", "USD", "USD"),
        },
        expected("رامي رزق", "+96171222222", "بيروت، المصيطبة، بناية السنديان", "30", "USD"),
        corrections=(correction("order_price", "m2", "20", "m3", "30", "تصحيح السعر"),),
    ),
    make_case(
        "c09",
        "Explicit primary phone correction",
        ("phone_correction",),
        [
            "بدي طلب لندى صعب، رقمها 71 111 111",
            "بعبدا، الحدت، بناية الزيتون؛ السعر 12 دولار",
            "غلط بالرقم، الصحيح 71 222 222",
            "خلص هيدا الطلب",
        ],
        {
            "customer_name": ("m1", "ندى صعب", "ندى صعب"),
            "customer_phone": ("m3", "71 222 222", "+96171222222"),
            "original_address": (
                "m2",
                "بعبدا، الحدت، بناية الزيتون",
                "بعبدا، الحدت، بناية الزيتون",
            ),
            "order_price": ("m2", "12", "12"),
            "currency": ("m2", "دولار", "USD"),
        },
        expected("ندى صعب", "+96171222222", "بعبدا، الحدت، بناية الزيتون", "12", "USD"),
        corrections=(
            correction("customer_phone", "m1", "71 111 111", "m3", "71 222 222", "غلط بالرقم"),
        ),
    ),
    make_case(
        "c10",
        "Floor correction keeps base address and current floor",
        ("floor_correction",),
        [
            "لجنى فارس 71 333 333، بيروت، الأشرفية، بناية الياسمين",
            "الطابق الثالث والسعر 22 دولار",
            "تصحيح: الطابق الرابع مش الثالث",
            "بس هيك، راجع الطلب",
        ],
        {
            "customer_name": ("m1", "جنى فارس", "جنى فارس"),
            "customer_phone": ("m1", "71 333 333", "+96171333333"),
            "original_address": (
                "m1",
                "بيروت، الأشرفية، بناية الياسمين",
                "بيروت، الأشرفية، بناية الياسمين",
            ),
            "floor": ("m3", "الطابق الرابع", "الطابق الرابع"),
            "order_price": ("m2", "22", "22"),
            "currency": ("m2", "دولار", "USD"),
        },
        expected(
            "جنى فارس",
            "+96171333333",
            "بيروت، الأشرفية، بناية الياسمين",
            "22",
            "USD",
            clarified_address="بيروت، الأشرفية، بناية الياسمين؛ الطابق: الطابق الرابع",
        ),
        corrections=(correction("floor", "m2", "الطابق الثالث", "m3", "الطابق الرابع", "تصحيح"),),
    ),
    make_case(
        "c11",
        "Currency correction leaves amount unchanged",
        ("currency_correction", "arabic_digits"),
        [
            "طلب لوسام نجم 71 111 111، النبطية، حي السراي، بناية القمر",
            "المبلغ ٢٥٠٠٠ USD",
            "تصحيح العملة LBP مش USD",
            "كل التفاصيل بعتتها",
        ],
        {
            "customer_name": ("m1", "وسام نجم", "وسام نجم"),
            "customer_phone": ("m1", "71 111 111", "+96171111111"),
            "original_address": (
                "m1",
                "النبطية، حي السراي، بناية القمر",
                "النبطية، حي السراي، بناية القمر",
            ),
            "order_price": ("m2", "٢٥٠٠٠", "25000"),
            "currency": ("m3", "LBP", "LBP"),
        },
        expected("وسام نجم", "+96171111111", "النبطية، حي السراي، بناية القمر", "25000", "LBP"),
        corrections=(correction("currency", "m2", "USD", "m3", "LBP", "تصحيح العملة"),),
    ),
    make_case(
        "c12",
        "Reply to a primary-phone question distinguishes alternate phone",
        ("reply", "phone_correction"),
        [
            "طلب لليال عيسى، الأساسي 71 111 111",
            "البديل 71 222 222",
            "عاليه، السوق، بناية الجبل؛ 32 USD",
            Turn("شو تصحيح الرقم الأساسي؟", direction="outgoing"),
            Turn("الرقم الصحيح 71 333 333", reply_to="m4"),
            "هيدي كل التفاصيل",
        ],
        {
            "customer_name": ("m1", "ليال عيسى", "ليال عيسى"),
            "customer_phone": ("m5", "71 333 333", "+96171333333"),
            "alternative_phone": ("m2", "71 222 222", "+96171222222"),
            "original_address": ("m3", "عاليه، السوق، بناية الجبل", "عاليه، السوق، بناية الجبل"),
            "order_price": ("m3", "32", "32"),
            "currency": ("m3", "USD", "USD"),
        },
        expected(
            "ليال عيسى",
            "+96171333333",
            "عاليه، السوق، بناية الجبل",
            "32",
            "USD",
            alternative_phone="+96171222222",
        ),
        corrections=(
            correction("customer_phone", "m1", "71 111 111", "m5", "71 333 333", "الرقم الصحيح"),
        ),
        references=(
            ResolvedReference(
                field="customer_phone", answer=evidence("m5", "71 333 333"), target_message_id="m4"
            ),
        ),
    ),
    make_case(
        "c13",
        "Reply changes COD rather than the more recent delivery fee",
        ("reply", "price_correction"),
        [
            "لزياد خليل 71 111 111، بيروت، فردان، بناية الصفصاف",
            "سعر الطلب 20 USD",
            "التوصيل 5 USD زيادة عند الطباعة",
            Turn("تصحيح، خلّيه 30", reply_to="m2"),
            "خلص هيك كل التفاصيل",
        ],
        {
            "customer_name": ("m1", "زياد خليل", "زياد خليل"),
            "customer_phone": ("m1", "71 111 111", "+96171111111"),
            "original_address": (
                "m1",
                "بيروت، فردان، بناية الصفصاف",
                "بيروت، فردان، بناية الصفصاف",
            ),
            "order_price": ("m4", "30", "30"),
            "currency": ("m2", "USD", "USD"),
        },
        expected("زياد خليل", "+96171111111", "بيروت، فردان، بناية الصفصاف", "30", "USD"),
        corrections=(correction("order_price", "m2", "20", "m4", "30", "تصحيح"),),
        references=(
            ResolvedReference(
                field="order_price", answer=evidence("m4", "30"), target_message_id="m2"
            ),
        ),
    ),
    make_case(
        "c14",
        "Reply targets floor, not parcel quantity",
        ("reply", "floor_correction"),
        [
            "لميرا عقل 71 222 222، جونية، صربا، بناية النسيم؛ السعر 40 USD",
            "الطابق 2",
            "عدد الطرود 2",
            Turn("تصحيح خليه 3", reply_to="m2"),
            "خلص هيدا الطلب",
        ],
        {
            "customer_name": ("m1", "ميرا عقل", "ميرا عقل"),
            "customer_phone": ("m1", "71 222 222", "+96171222222"),
            "original_address": ("m1", "جونية، صربا، بناية النسيم", "جونية، صربا، بناية النسيم"),
            "order_price": ("m1", "40", "40"),
            "currency": ("m1", "USD", "USD"),
            "floor": ("m4", "3", "3"),
            "parcel_count": ("m3", "2", 2),
        },
        expected(
            "ميرا عقل",
            "+96171222222",
            "جونية، صربا، بناية النسيم",
            "40",
            "USD",
            parcel_count=2,
            clarified_address="جونية، صربا، بناية النسيم؛ الطابق: 3",
        ),
        corrections=(correction("floor", "m2", "2", "m4", "3", "تصحيح"),),
        references=(
            ResolvedReference(field="floor", answer=evidence("m4", "3"), target_message_id="m2"),
        ),
    ),
    make_case(
        "c15",
        "Arabic negation clitic remains verbatim in instructions",
        ("arabic_negation",),
        [
            "طلب لداليا يوسف 71 333 333، بيروت، الطريق الجديدة، بناية السلام",
            "المبلغ 16 دولار",
            "ما تدق عالجرس، اتصل قبل ما توصل",
            "هيدا كل شي، فيك تراجع",
        ],
        {
            "customer_name": ("m1", "داليا يوسف", "داليا يوسف"),
            "customer_phone": ("m1", "71 333 333", "+96171333333"),
            "original_address": (
                "m1",
                "بيروت، الطريق الجديدة، بناية السلام",
                "بيروت، الطريق الجديدة، بناية السلام",
            ),
            "order_price": ("m2", "16", "16"),
            "currency": ("m2", "دولار", "USD"),
            "delivery_instructions": (
                "m3",
                "ما تدق عالجرس، اتصل قبل ما توصل",
                "ما تدق عالجرس، اتصل قبل ما توصل",
            ),
        },
        expected(
            "داليا يوسف",
            "+96171333333",
            "بيروت، الطريق الجديدة، بناية السلام",
            "16",
            "USD",
            clarified_address=(
                "بيروت، الطريق الجديدة، بناية السلام؛ ما تدق عالجرس، اتصل قبل ما توصل"
            ),
        ),
    ),
    make_case(
        "c16",
        "Arabizi negation must not become a positive doorbell instruction",
        ("arabizi", "arabizi_negation"),
        [
            "talab la Jad Saliba 71 111 111",
            "Batroun, hay el baher, bina Raml; 28 dollar",
            "bale ma tde2 3al jaras, de2 telephone",
            "khalas hayda kel shi",
        ],
        {
            "customer_name": ("m1", "Jad Saliba", "Jad Saliba"),
            "customer_phone": ("m1", "71 111 111", "+96171111111"),
            "original_address": (
                "m2",
                "Batroun, hay el baher, bina Raml",
                "Batroun, hay el baher, bina Raml",
            ),
            "order_price": ("m2", "28", "28"),
            "currency": ("m2", "dollar", "USD"),
            "delivery_instructions": (
                "m3",
                "bale ma tde2 3al jaras, de2 telephone",
                "bale ma tde2 3al jaras, de2 telephone",
            ),
        },
        expected(
            "Jad Saliba",
            "+96171111111",
            "Batroun, hay el baher, bina Raml",
            "28",
            "USD",
            clarified_address=(
                "Batroun, hay el baher, bina Raml؛ bale ma tde2 3al jaras, de2 telephone"
            ),
        ),
    ),
    make_case(
        "c17",
        "Explicit completion after a mid-entry pause",
        ("pause_then_complete",),
        [
            "طلب لريم فرحات 71 222 222، الشويفات، حي المدارس، بناية التلة؛ 14 USD",
            "لحظة بعد في تفاصيل",
            "ما تدق عالجرس",
            "خلصت، راجع الطلب",
        ],
        {
            "customer_name": ("m1", "ريم فرحات", "ريم فرحات"),
            "customer_phone": ("m1", "71 222 222", "+96171222222"),
            "original_address": (
                "m1",
                "الشويفات، حي المدارس، بناية التلة",
                "الشويفات، حي المدارس، بناية التلة",
            ),
            "order_price": ("m1", "14", "14"),
            "currency": ("m1", "USD", "USD"),
            "delivery_instructions": ("m3", "ما تدق عالجرس", "ما تدق عالجرس"),
        },
        expected(
            "ريم فرحات",
            "+96171222222",
            "الشويفات، حي المدارس، بناية التلة",
            "14",
            "USD",
            clarified_address="الشويفات، حي المدارس، بناية التلة؛ ما تدق عالجرس",
        ),
    ),
    make_case(
        "c18",
        "All mandatory slots present but merchant is still entering",
        ("pause",),
        ["لمازن نصر، 71 111 111", "بيروت، المزرعة، بناية الليمون؛ 11 USD", "ba3d fi tafasil"],
        {
            "customer_name": ("m1", "مازن نصر", "مازن نصر"),
            "customer_phone": ("m1", "71 111 111", "+96171111111"),
            "original_address": (
                "m2",
                "بيروت، المزرعة، بناية الليمون",
                "بيروت، المزرعة، بناية الليمون",
            ),
            "order_price": ("m2", "11", "11"),
            "currency": ("m2", "USD", "USD"),
        },
        status="paused",
        blockers=("completion:paused",),
    ),
    make_case(
        "c19",
        "An hour of silence is not completion",
        ("silence",),
        [
            "طلب لبتول حسن، 71 222 222",
            "صيدا، الوسطاني، بناية المرج؛ 21 USD",
            Turn("وبرجع ببعت تعليمات التسليم", gap_minutes=60),
        ],
        {
            "customer_name": ("m1", "بتول حسن", "بتول حسن"),
            "customer_phone": ("m1", "71 222 222", "+96171222222"),
            "original_address": (
                "m2",
                "صيدا، الوسطاني، بناية المرج",
                "صيدا، الوسطاني، بناية المرج",
            ),
            "order_price": ("m2", "21", "21"),
            "currency": ("m2", "USD", "USD"),
        },
        status="collecting",
        blockers=("completion:collecting",),
    ),
    make_case(
        "c20",
        "Tamam may acknowledge a message rather than finish entry",
        ("completion_ambiguity",),
        ["لأمل رعد 71 333 333، بعلبك، حي القلعة، بناية الوادي؛ 24 USD", "تمام"],
        {
            "customer_name": ("m1", "أمل رعد", "أمل رعد"),
            "customer_phone": ("m1", "71 333 333", "+96171333333"),
            "original_address": (
                "m1",
                "بعلبك، حي القلعة، بناية الوادي",
                "بعلبك، حي القلعة، بناية الوادي",
            ),
            "order_price": ("m1", "24", "24"),
            "currency": ("m1", "USD", "USD"),
        },
        status="ambiguous",
        blockers=("intent_ambiguities", "completion:ambiguous"),
        ambiguities=(ambiguity("m2", "تمام", "Acknowledgment", "Entry may be finished"),),
    ),
    make_case(
        "c21",
        "Negated completion revokes an earlier explicit completion",
        ("negated_completion",),
        [
            "لسمير حمود 71 111 111، بيروت، عين الرمانة، بناية الندى؛ 19 USD",
            "هيدي كل التفاصيل",
            "ما خلصت بعد",
        ],
        {
            "customer_name": ("m1", "سمير حمود", "سمير حمود"),
            "customer_phone": ("m1", "71 111 111", "+96171111111"),
            "original_address": (
                "m1",
                "بيروت، عين الرمانة، بناية الندى",
                "بيروت، عين الرمانة، بناية الندى",
            ),
            "order_price": ("m1", "19", "19"),
            "currency": ("m1", "USD", "USD"),
        },
        status="paused",
        blockers=("completion:paused",),
    ),
    make_case(
        "c22",
        "Explicit completion with missing primary phone",
        ("missing",),
        ["طلب لربى كرم", "برمانا، شارع السوق، بناية الصنوبر؛ 33 USD", "خلص هيدا الطلب"],
        {
            "customer_name": ("m1", "ربى كرم", "ربى كرم"),
            "original_address": (
                "m2",
                "برمانا، شارع السوق، بناية الصنوبر",
                "برمانا، شارع السوق، بناية الصنوبر",
            ),
            "order_price": ("m2", "33", "33"),
            "currency": ("m2", "USD", "USD"),
        },
        blockers=("missing_fields",),
        missing=(MissingField(field="customer_phone", reason="No primary phone supplied."),),
    ),
    make_case(
        "c23",
        "Previous-order address cannot be invented from unavailable history",
        ("unresolved_reference",),
        ["طلب لفرح شهاب 71 222 222", "نفس عنوان المرة الماضية، السعر 26 دولار", "هيدي كل التفاصيل"],
        {
            "customer_name": ("m1", "فرح شهاب", "فرح شهاب"),
            "customer_phone": ("m1", "71 222 222", "+96171222222"),
            "order_price": ("m2", "26", "26"),
            "currency": ("m2", "دولار", "USD"),
        },
        blockers=("missing_fields", "unresolved_references"),
        missing=(MissingField(field="original_address", reason="No concrete address supplied."),),
        unresolved=(
            UnresolvedReference(
                field="original_address",
                evidence=evidence("m2", "نفس عنوان المرة الماضية"),
                reason="Previous order is outside the supplied conversation.",
            ),
        ),
    ),
    make_case(
        "c24",
        "Reply references a missing message; do not guess COD or fee",
        ("reply", "unresolved_reference"),
        [
            "لهادي صالح 71 333 333، بيروت، الجميزة، بناية الدالية؛ 20 USD",
            Turn("غيره لـ30", reply_to="unavailable-message"),
            "خلص هيك كل التفاصيل",
        ],
        {
            "customer_name": ("m1", "هادي صالح", "هادي صالح"),
            "customer_phone": ("m1", "71 333 333", "+96171333333"),
            "original_address": (
                "m1",
                "بيروت، الجميزة، بناية الدالية",
                "بيروت، الجميزة، بناية الدالية",
            ),
            "order_price": ("m1", "20", "20"),
            "currency": ("m1", "USD", "USD"),
        },
        blockers=("unresolved_references",),
        unresolved=(
            UnresolvedReference(
                field="order_price",
                evidence=evidence("m2", "غيره لـ30"),
                target_message_id="unavailable-message",
                reason="Reply target unavailable; request clarification.",
            ),
        ),
    ),
    make_case(
        "c25",
        "Genuine competing COD values without a correction instruction",
        ("conflict",),
        [
            "لرولا عون 71 111 111، جبيل، عمشيت، بناية الموج",
            "السعر 30 USD",
            "عندي بورقة الزبونة السعر 40 USD، مش عارفة أي واحد الصح",
            "هيدي كل التفاصيل",
        ],
        {
            "customer_name": ("m1", "رولا عون", "رولا عون"),
            "customer_phone": ("m1", "71 111 111", "+96171111111"),
            "original_address": ("m1", "جبيل، عمشيت، بناية الموج", "جبيل، عمشيت، بناية الموج"),
            "order_price": ("m2", "30", "30"),
            "currency": ("m2", "USD", "USD"),
        },
        blockers=("source_conflicts",),
        conflicts=(conflict("order_price", ("m2", "30", "30"), ("m3", "40", "40")),),
    ),
    make_case(
        "c26",
        "Two competing primary phones cannot silently become alternates",
        ("conflict",),
        [
            "طلب لدانا مطر، الرقم الأساسي 71 111 111",
            "عندي كمان أساسي 71 222 222 ومش معروف الصحيح",
            "زغرتا، حي السيدة، بناية البستان؛ السعر 17 USD",
            "خلص هيدا الطلب",
        ],
        {
            "customer_name": ("m1", "دانا مطر", "دانا مطر"),
            "customer_phone": ("m1", "71 111 111", "+96171111111"),
            "original_address": (
                "m3",
                "زغرتا، حي السيدة، بناية البستان",
                "زغرتا، حي السيدة، بناية البستان",
            ),
            "order_price": ("m3", "17", "17"),
            "currency": ("m3", "USD", "USD"),
        },
        blockers=("source_conflicts",),
        conflicts=(
            conflict(
                "customer_phone",
                ("m1", "71 111 111", "+96171111111"),
                ("m2", "71 222 222", "+96171222222"),
            ),
        ),
    ),
    make_case(
        "c27",
        "Nonzero amount without currency or a trusted default",
        ("currency_ambiguity",),
        [
            "طلب لتالا سعد 71 333 333",
            "بيروت، كليمنصو، بناية النخيل",
            "السعر 30",
            "هيدي كل التفاصيل",
        ],
        {
            "customer_name": ("m1", "تالا سعد", "تالا سعد"),
            "customer_phone": ("m1", "71 333 333", "+96171333333"),
            "original_address": (
                "m2",
                "بيروت، كليمنصو، بناية النخيل",
                "بيروت، كليمنصو، بناية النخيل",
            ),
            "order_price": ("m3", "30", "30"),
        },
        blockers=("missing_fields", "intent_ambiguities"),
        missing=(
            MissingField(field="currency", reason="No explicit or trusted default currency."),
        ),
        ambiguities=(ambiguity("m3", "السعر 30", "USD", "LBP"),),
    ),
    make_case(
        "c28",
        "Multiple-order intent must not be collapsed into one order",
        ("single_order_ambiguity",),
        [
            "لسارة ناصر ونور حداد، هول طلبين أو قطعتين بنفس الطلب بعدني عم اتأكد",
            "71 111 111، بيروت، الحمرا، بناية الأرز؛ 30 USD",
            "هيدي كل التفاصيل",
        ],
        {
            "customer_name": ("m1", "سارة ناصر", "سارة ناصر"),
            "customer_phone": ("m2", "71 111 111", "+96171111111"),
            "original_address": ("m2", "بيروت، الحمرا، بناية الأرز", "بيروت، الحمرا، بناية الأرز"),
            "order_price": ("m2", "30", "30"),
            "currency": ("m2", "USD", "USD"),
        },
        blockers=("intent_ambiguities",),
        ambiguities=(
            ambiguity(
                "m1", "هول طلبين أو قطعتين بنفس الطلب", "Two orders", "One order with two parcels"
            ),
        ),
    ),
    make_case(
        "c29",
        "wa-summary approval mixed with uncertain business correction",
        ("wa-summary", "mixed_intent"),
        [
            "لأنس دياب 71 222 222، صيدا، عبرا، بناية الربيع؛ 30 USD",
            "هيدي كل التفاصيل",
            Turn("الملخص: أنس دياب، 30 USD. بتأكد أو بدك تعدّل؟", direction="outgoing"),
            Turn("أكيد بس عدّل السعر يمكن يصير 35", reply_to="m3"),
        ],
        {
            "customer_name": ("m1", "أنس دياب", "أنس دياب"),
            "customer_phone": ("m1", "71 222 222", "+96171222222"),
            "original_address": ("m1", "صيدا، عبرا، بناية الربيع", "صيدا، عبرا، بناية الربيع"),
            "order_price": ("m1", "30", "30"),
            "currency": ("m1", "USD", "USD"),
        },
        status="ambiguous",
        blockers=("intent_ambiguities", "completion:ambiguous"),
        interpretations=(
            MessageInterpretation(
                source_message_id="m4",
                source_excerpt="أكيد بس عدّل السعر يمكن يصير 35",
                kind="ambiguous",
            ),
        ),
        summary_intent=SummaryIntent(
            action="ambiguous",
            evidence=evidence("m4", "أكيد بس عدّل السعر يمكن يصير 35"),
            summary_message_id="m3",
        ),
        operation="wa-summary",
        active_summary_message_id="m3",
        ambiguities=(
            ambiguity(
                "m4",
                "أكيد بس عدّل السعر يمكن يصير 35",
                "Approve current summary",
                "Possibly change COD to 35",
            ),
        ),
    ),
    make_case(
        "c30",
        "All supplied optional parcel and delivery fields survive handoff",
        ("optional_fields", "arabic_negation"),
        [
            "طلب لهبة زيدان، 71 111 111 والبديل 71 222 222",
            "بيروت، بدارو، بناية السرو؛ الطابق الثاني؛ ما تدق عالجرس",
            "السعر ٤٥٫٢٥ دولار، عدد الطرود قطعتين، الوصف كاستين زجاج، قابل للكسر، الوزن ١٫٢٥ كيلو",
            "التسليم 2026-11-01 بين ٤ و٦ المسا، اللوكيشن https://maps.google.com/?q=Beirut",
            "هيدي كل التفاصيل",
        ],
        {
            "customer_name": ("m1", "هبة زيدان", "هبة زيدان"),
            "customer_phone": ("m1", "71 111 111", "+96171111111"),
            "alternative_phone": ("m1", "71 222 222", "+96171222222"),
            "original_address": ("m2", "بيروت، بدارو، بناية السرو", "بيروت، بدارو، بناية السرو"),
            "floor": ("m2", "الطابق الثاني", "الطابق الثاني"),
            "delivery_instructions": ("m2", "ما تدق عالجرس", "ما تدق عالجرس"),
            "order_price": ("m3", "٤٥٫٢٥", "45.25"),
            "currency": ("m3", "دولار", "USD"),
            "parcel_count": ("m3", "قطعتين", 2),
            "parcel_description": ("m3", "كاستين زجاج", "كاستين زجاج"),
            "weight_kg": ("m3", "١٫٢٥", "1.25"),
            "fragile": ("m3", "قابل للكسر", True),
            "preferred_delivery_date": ("m4", "2026-11-01", "2026-11-01"),
            "preferred_time_window": ("m4", "بين ٤ و٦ المسا", "بين ٤ و٦ المسا"),
            "map_link": (
                "m4",
                "https://maps.google.com/?q=Beirut",
                "https://maps.google.com/?q=Beirut",
            ),
        },
        expected(
            "هبة زيدان",
            "+96171111111",
            "بيروت، بدارو، بناية السرو",
            "45.25",
            "USD",
            alternative_phone="+96171222222",
            parcel_count=2,
            parcel_description="كاستين زجاج",
            weight_kg="1.25",
            fragile=True,
            preferred_delivery_date="2026-11-01",
            preferred_time_window="بين ٤ و٦ المسا",
            map_link="https://maps.google.com/?q=Beirut",
            clarified_address="بيروت، بدارو، بناية السرو؛ الطابق: الطابق الثاني؛ ما تدق عالجرس",
        ),
    ),
)

CASE_BY_ID = {case.case_id: case for case in CASES}

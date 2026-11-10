"""Fixed invented W1–W5 inputs, transcribed from the paper contract, never model output."""

from facts import Assertion, Binding, Fact, QuestionEvent, Scope, Source, replay, report


class Sheet:
    """Small authoring helper; it performs no extraction, inference or question selection."""

    def __init__(self, name):
        self.scope = Scope("INVENTED-M", "INVENTED-ORDER-" + name, name)
        self.inputs = []

    def message(self, id, actor, text, hour=0, kind="message"):
        self.inputs.append(
            Source(
                id,
                self.scope,
                kind,
                actor,
                f"2026-11-{10 + hour // 24:02d}T{hour % 24:02d}:00:00+00:00",
                text,
            )
        )
        return id

    def record(self, id, predicate, value, subject="order", step=None):
        source = Source(
            id + ":snapshot",
            self.scope,
            "tool",
            "company-record",
            "2026-11-10T00:00:00+00:00",
            snapshot=((predicate, value),),
        )
        self.inputs.append(source)
        self.inputs.append(
            Assertion(
                id,
                self.scope,
                Fact(predicate, subject, "record-read", holder_step=step),
                value,
                source.actor,
                Binding(source.id, field=predicate),
            )
        )

    def bind(self, source, excerpt=None):
        item = next(x for x in self.inputs if isinstance(x, Source) and x.id == source)
        excerpt = item.text if excerpt is None else excerpt
        start = item.text.index(excerpt)
        return Binding(source, excerpt, start, start + len(excerpt))

    def claim(
        self,
        id,
        source,
        predicate,
        value,
        *,
        subject="D",
        event="attempt-1",
        time=None,
        step=None,
        excerpt=None,
        reported_speaker=None,
        corrects=(),
        ambiguous=False,
    ):
        actor = next(
            x.actor for x in self.inputs if isinstance(x, Source) and x.id == source
        )
        self.inputs.append(
            Assertion(
                id,
                self.scope,
                Fact(predicate, subject, event, time, step),
                value,
                actor,
                self.bind(source, excerpt),
                reported_speaker,
                corrects,
                ambiguous,
            )
        )

    def question(
        self,
        id,
        qid,
        fact,
        status,
        source,
        recipient="D",
        answers=(),
        reason="Identify the attempt's called number",
        dependencies=(),
    ):
        self.inputs.append(
            QuestionEvent(
                id,
                self.scope,
                qid,
                fact,
                recipient,
                status,
                reason,
                self.bind(source),
                answers,
                dependencies,
                "external-wait-1",
            )
        )


def w1():
    s = Sheet("W1")
    s.record("reason", "record.reason", "Wrong Number")
    s.record("stored", "record.phone.current", "PHONE-A")
    s.record("original", "record.phone.original", "PHONE-A")
    s.message("S1", "D", "I called twice and nobody answered.")
    s.claim("count", "S1", "attempt.count", 2)
    s.claim("result", "S1", "attempt.result", "nobody answered")
    s.message("S2", "D", "I called PHONE-B from an old saved contact.", 1)
    s.claim("called", "S2", "attempt.phone.called", "PHONE-B")
    s.claim("origin", "S2", "attempt.phone.origin", "old saved contact")
    s.message("M1", "merchant", "PHONE-A is the customer's number.", 2)
    s.claim(
        "merchant-number",
        "M1",
        "account.phone.merchant",
        "PHONE-A",
        subject="customer",
        event=None,
    )
    s.message("R1", "coordinator", "Please try PHONE-A.", 3)
    # A request/acceptance/result are different predicates; no implied result.
    s.claim(
        "request",
        "R1",
        "account.want",
        "try PHONE-A",
        subject="coordinator",
        event="attempt-2",
    )
    s.message(
        "S3",
        "D",
        "On the new call to PHONE-A the customer answered and said they still want it.",
        4,
    )
    s.claim("called-new", "S3", "attempt.phone.called", "PHONE-A", event="attempt-2")
    s.claim(
        "result-new",
        "S3",
        "attempt.new_result",
        "customer answered",
        event="attempt-2",
    )
    s.claim(
        "customer-wants",
        "S3",
        "account.want",
        "still wants it",
        subject="customer",
        event="attempt-2",
        reported_speaker="customer",
    )
    missing(
        s,
        "custody",
        Fact("account.possession", "D", "outing-O"),
        "possession not supplied",
    )
    missing(
        s,
        "feasibility",
        Fact("account.limit", "D", "outing-O"),
        "delivery feasibility not supplied",
    )
    return s


def w2():
    s = Sheet("W2")
    s.record("stored", "record.phone.current", "PHONE-A")
    s.record("original", "record.phone.original", "PHONE-A")
    s.message(
        "S1",
        "D",
        "I called PHONE-B twice before lunch from my saved contacts; nobody answered.",
    )
    for id, predicate, value in (
        ("called", "attempt.phone.called", "PHONE-B"),
        ("count", "attempt.count", 2),
        ("origin", "attempt.phone.origin", "saved contacts"),
        ("result", "attempt.result", "nobody answered"),
    ):
        s.claim(id, "S1", predicate, value, time="before lunch")
    s.message("S2", "D", "Correction: it was PHONE-A I called, not PHONE-B.", 1)
    s.claim(
        "called-corrected",
        "S2",
        "attempt.phone.called",
        "PHONE-A",
        time="before lunch",
        corrects=("called",),
    )
    s.message(
        "M1", "merchant", "The customer says they were at work and could not answer.", 2
    )
    s.claim(
        "customer-account",
        "M1",
        "account.limit",
        "at work and could not answer",
        subject="customer",
        time="before lunch",
        reported_speaker="customer",
    )
    missing(
        s,
        "availability",
        Fact("account.limit", "customer", "now"),
        "current availability not supplied",
        recipient="merchant",
    )
    return s


def w3():
    s = Sheet("W3")
    s.record("holder", "record.holder_at_step", "D", step="step-7")
    s.record("reason", "record.reason", "No Answer")
    location = Fact("account.location", "D", "outing-O")
    s.message(
        "Q0", "coordinator", "Location information is relevant.", kind="question_event"
    )
    s.question("q0", "location-question", location, "eligible", "Q0")
    s.message(
        "Q1",
        "coordinator",
        "Please confirm the order details and tell me where the parcel is as far as you know.",
    )
    s.question("q1", "location-question", location, "pending", "Q1")
    s.message(
        "S1",
        "D",
        "The order is on my list, but it was never loaded onto my van. "
        "I did not call the customer. I don't know where the parcel is.",
    )
    s.claim("loaded", "S1", "account.loaded", False, event="outing-O", step="step-7")
    s.claim("no-call", "S1", "attempt.kind", "no call", event="outing-O")
    s.claim(
        "location",
        "S1",
        "account.location",
        None,
        event="outing-O",
        excerpt="I don't know where the parcel is.",
    )
    s.question(
        "q2", "location-question", location, "answered", "S1", answers=("location",)
    )
    s.message("M1", "merchant", "I still want it sent.", 1)
    s.claim(
        "merchant-want",
        "M1",
        "account.want",
        "still wants it sent",
        subject="merchant",
        event=None,
    )
    missing(
        s,
        "contact",
        Fact("account.location", "parcel", "outing-O"),
        "no other permitted knowledgeable contact in the sheet",
    )
    return s


def w4():
    s = Sheet("W4")
    s.record("holder", "record.holder_at_step", "D", step="step-7")
    s.message("D1", "D", "I never received this parcel for outing O.")
    s.claim(
        "denial",
        "D1",
        "account.possession",
        False,
        event="handover-O",
        time="before outing O",
    )
    s.message("E1", "E", "I handed this parcel directly to D before outing O.", 1)
    # Literal fixture interpretation: same receipt event and D as subject, not E's possession.
    s.claim(
        "handover",
        "E1",
        "account.possession",
        True,
        event="handover-O",
        time="before outing O",
    )
    s.message("M1", "merchant", "I don't know any custody facts.", 2)
    s.claim(
        "merchant-unknown",
        "M1",
        "account.possession",
        None,
        event="handover-O",
        time="before outing O",
    )
    missing(
        s,
        "current-custody",
        Fact("account.location", "parcel", "now"),
        "current custody unresolved",
    )
    return s


def missing(s, qid, fact, reason, recipient="D"):
    s.message(qid + ":source", "coordinator", reason, kind="question_event")
    s.question(
        qid + ":blocked",
        qid,
        fact,
        "blocked",
        qid + ":source",
        reason=reason,
        recipient=recipient,
    )


def w5(late=False):
    s = Sheet("W5")
    s.record("stored", "record.phone.current", "PHONE-A")
    s.record("holder", "record.holder_at_step", "D", step="step-7")
    s.message("M1", "merchant", "Details confirmed. I have no call or custody facts.")
    questions = (
        (
            "confirmation",
            Fact("account.details_confirmed", "D", "confirmation"),
            "Confirm the order details",
        ),
        (
            "called",
            Fact("attempt.phone.called", "D", "attempt-1"),
            "Which number was called?",
        ),
    )
    for qid, fact, reason in questions:
        s.message(qid + ":eligible", "coordinator", reason, kind="question_event")
        s.question(qid + ":q0", qid, fact, "eligible", qid + ":eligible", reason=reason)
    s.message(
        "sent",
        "coordinator",
        "Please confirm the order details and say which number was called.",
    )
    for qid, fact, reason in questions:
        s.question(qid + ":q1", qid, fact, "pending", "sent", reason=reason)
    s.message(
        "reminder", "external-clock", "Configured reminder fired.", 2, "question_event"
    )
    for qid, fact, reason in questions:
        s.question(qid + ":q2", qid, fact, "reminder", "reminder", reason=reason)
    s.message(
        "timeout",
        "external-clock",
        "Configured no-answer wake fired.",
        24,
        "question_event",
    )
    for qid, fact, reason in questions:
        s.question(qid + ":q3", qid, fact, "timed_out", "timeout", reason=reason)
    missing(
        s,
        "custody",
        Fact("account.possession", "D", "outing-O"),
        "no custody account or other contact",
    )
    missing(
        s,
        "call-result",
        Fact("attempt.result", "D", "attempt-1"),
        "no call result supplied or other knowledgeable contact",
    )
    if late:
        s.message("late", "D", "I called PHONE-B from my saved contacts.", 25)
        s.claim("called-late", "late", "attempt.phone.called", "PHONE-B")
        s.claim("origin-late", "late", "attempt.phone.origin", "saved contacts")
        s.question(
            "called:q4",
            "called",
            Fact("attempt.phone.called", "D", "attempt-1"),
            "answered",
            "late",
            answers=("called-late",),
        )
    return s


FIXTURES = {
    "W1": w1,
    "W2": w2,
    "W3": w3,
    "W4": w4,
    "W5": w5,
    "W5-late": lambda: w5(late=True),
}


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Print invented experimental report evidence; no calls or writes"
    )
    parser.add_argument("fixture", choices=FIXTURES, default="W2", nargs="?")
    sheet = FIXTURES[parser.parse_args().fixture]()
    print(report(replay(sheet.scope, sheet.inputs)))

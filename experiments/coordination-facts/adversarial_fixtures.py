"""Fixed invented adversarial inputs; interpretations are supplied, never extracted."""

from dataclasses import replace

from facts import Assertion, Binding, Fact, Scope, replay, report
from fixtures import Sheet


def a1(clarified=False):
    s = Sheet("A2" if clarified else "A1")
    for id, text, value in (
        (
            "first",
            "My first note: before lunch, the customer being away blocked my attempt.",
            "customer was away",
        ),
        (
            "second",
            "My second note: before lunch, the locked gate blocked my attempt.",
            "gate was locked",
        ),
        (
            "third",
            "My third note: before lunch, the unavailable van blocked my attempt.",
            "van was unavailable",
        ),
    ):
        s.message(id + ":source", "D", text)
        s.claim(id, id + ":source", "account.limit", value, time="before lunch")
    s.message(
        "details",
        "D",
        "Before lunch I called twice from saved contacts; nobody answered.",
    )
    s.claim("count", "details", "attempt.count", 2, time="before lunch")
    s.claim(
        "origin",
        "details",
        "attempt.phone.origin",
        "saved contacts",
        time="before lunch",
    )
    s.claim(
        "result", "details", "attempt.result", "nobody answered", time="before lunch"
    )
    s.message(
        "unclear",
        "D",
        "Correction: the limitation I mentioned was the shop being shut.",
        1,
    )
    s.claim(
        "ambiguous",
        "unclear",
        "account.limit",
        "shop was shut",
        time="before lunch",
        corrects=("first", "second", "third"),
        ambiguous=True,
    )
    if clarified:
        s.message(
            "clarification",
            "D",
            "That correction referred only to my first note: the shop was shut, "
            "not the customer away. My gate and van notes still stand.",
            2,
        )
        s.claim(
            "clarified",
            "clarification",
            "account.limit",
            "shop was shut",
            time="before lunch",
            corrects=("first",),
        )
    return s


def a3():
    s = Sheet("A3")
    s.message("D1", "D", "I called PHONE-A in attempt 1.")
    s.claim("called-first", "D1", "attempt.phone.called", "PHONE-A")
    s.message("M1", "merchant", "The customer says they were at work during attempt 1.")
    s.claim(
        "customer-first",
        "M1",
        "account.limit",
        "at work",
        subject="customer",
        reported_speaker="customer",
    )
    s.message(
        "M2",
        "merchant",
        "The customer corrects that: asleep, not at work, during attempt 1.",
        1,
    )
    s.claim(
        "customer-current",
        "M2",
        "account.limit",
        "asleep",
        subject="customer",
        reported_speaker="customer",
        corrects=("customer-first",),
    )
    s.message("D2", "D", "Correction: I called PHONE-B, not PHONE-A, in attempt 1.", 1)
    s.claim(
        "called-current",
        "D2",
        "attempt.phone.called",
        "PHONE-B",
        corrects=("called-first",),
    )
    # These exact messages are retained even when the attempted correction is rejected.
    s.message("E1", "E", "Correction to D's attempt 1 note: D called PHONE-C.", 2)
    s.message(
        "M3", "merchant", "My own account: the customer was away during attempt 1.", 2
    )
    s.message(
        "M4", "merchant", "Another customer says they were away during attempt 1.", 2
    )
    s.message("D3", "D", "In a different attempt, attempt 2, I called PHONE-C.", 2)
    s.claim(
        "called-other-event", "D3", "attempt.phone.called", "PHONE-C", event="attempt-2"
    )
    s.message(
        "D4",
        "D",
        "Correction to my first PHONE-A note: I called PHONE-D in attempt 1.",
        3,
    )
    return s


def correction_attacks(s):
    """Named literal invalid inputs and the documented guard they must reach."""
    return (
        (
            "other-speaker",
            Assertion(
                "bad-speaker",
                s.scope,
                Fact("attempt.phone.called", "D", "attempt-1"),
                "PHONE-C",
                "E",
                s.bind("E1"),
                corrects=("called-current",),
            ),
            "correction crosses account/fact/event",
        ),
        (
            "relay-to-own-account",
            Assertion(
                "bad-own",
                s.scope,
                Fact("account.limit", "customer", "attempt-1"),
                "away",
                "merchant",
                s.bind("M3"),
                corrects=("customer-current",),
            ),
            "correction crosses account/fact/event",
        ),
        (
            "changed-reported-speaker",
            Assertion(
                "bad-relay",
                s.scope,
                Fact("account.limit", "customer", "attempt-1"),
                "away",
                "merchant",
                s.bind("M4"),
                reported_speaker="other-customer",
                corrects=("customer-current",),
            ),
            "correction crosses account/fact/event",
        ),
        (
            "other-event",
            Assertion(
                "bad-event",
                s.scope,
                Fact("attempt.phone.called", "D", "attempt-2"),
                "PHONE-C",
                "D",
                s.bind("D3"),
                corrects=("called-current",),
            ),
            "correction crosses account/fact/event",
        ),
        (
            "superseded-target",
            Assertion(
                "bad-stale",
                s.scope,
                Fact("attempt.phone.called", "D", "attempt-1"),
                "PHONE-D",
                "D",
                s.bind("D4"),
                corrects=("called-first",),
            ),
            "correction target is already superseded",
        ),
    )


def a4():
    s = Sheet("A4")
    s.message("D1", "D", "For attempt 1 I got the number from my saved contacts.")
    s.claim("saved", "D1", "attempt.phone.origin", "saved contacts")
    s.message("D2", "D", "By that I mean the phone address book used for attempt 1.", 1)
    s.claim("address-book", "D2", "attempt.phone.origin", "phone address book")
    s.message("D3", "D", "I did not receive the parcel in handover H at 09:00.", 1)
    s.claim(
        "denial", "D3", "account.possession", False, event="handover-H", time="09:00"
    )
    s.message("E1", "E", "I handed the parcel directly to D in handover H at 09:00.", 2)
    s.claim(
        "receipt", "E1", "account.possession", True, event="handover-H", time="09:00"
    )
    return s


def a5():
    s = Sheet("A5")
    for id, text, event, time, value in (
        (
            "unknown-time",
            "I did not have it during handover U; I cannot give a time.",
            "handover-U",
            None,
            False,
        ),
        (
            "known-time",
            "I had it during handover U at 09:00.",
            "handover-U",
            "09:00",
            True,
        ),
        (
            "event-one",
            "I did not have it in handover 1 at 09:00.",
            "handover-1",
            "09:00",
            False,
        ),
        ("event-two", "I had it in handover 2 at 09:00.", "handover-2", "09:00", True),
        (
            "morning",
            "During outing O I did not have it in the morning.",
            "outing-O",
            "morning",
            False,
        ),
        (
            "before-lunch",
            "During outing O I had it before lunch.",
            "outing-O",
            "before lunch",
            True,
        ),
        (
            "unknown-event-no",
            "I did not have it; I cannot identify the event or time.",
            None,
            None,
            False,
        ),
        (
            "unknown-event-yes",
            "I had it; I cannot identify the event or time.",
            None,
            None,
            True,
        ),
        (
            "unidentified",
            "I did not have it at 10:00; I cannot identify the event.",
            None,
            "10:00",
            False,
        ),
        (
            "identified",
            "I had it during handover K at 10:00.",
            "handover-K",
            "10:00",
            True,
        ),
    ):
        s.message(id + ":source", "D", text)
        s.claim(id, id + ":source", "account.possession", value, event=event, time=time)
    return s


def a6(name="A6", new_evidence=True):
    s = Sheet(name)
    fact = Fact("account.location", "parcel", "outing-O")
    s.message(
        "Q0",
        "coordinator",
        "Location could change the next move.",
        kind="question_event",
    )
    s.question(
        "q0", "location", fact, "eligible", "Q0", reason="Locate parcel for manager"
    )
    s.message("Q1", "coordinator", "Where is the parcel as far as you know?")
    s.question(
        "q1", "location", fact, "pending", "Q1", reason="Locate parcel for manager"
    )
    s.message("S1", "D", "I don't know where the parcel is.", 1)
    s.claim(
        "answer-unknown",
        "S1",
        "account.location",
        None,
        subject="parcel",
        event="outing-O",
    )
    s.question(
        "q2",
        "location",
        fact,
        "answered",
        "S1",
        answers=("answer-unknown",),
        reason="Locate parcel for manager",
    )
    if new_evidence:
        s.message(
            "S2", "D", "I have now seen the parcel in the depot cage for outing O.", 2
        )
        s.claim(
            "found",
            "S2",
            "account.location",
            "depot cage",
            subject="parcel",
            event="outing-O",
        )
    return s


def a7(late=True):
    s = Sheet("A7")
    fact = Fact("attempt.phone.called", "D", "attempt-1")
    s.message("Q0", "coordinator", "Called number is missing.", kind="question_event")
    s.question("q0", "called", fact, "eligible", "Q0")
    s.message("Q1", "coordinator", "Which number did you call for attempt 1?")
    s.question("q1", "called", fact, "pending", "Q1")
    s.message("R", "external-clock", "Configured reminder fired.", 2, "question_event")
    s.question("q2", "called", fact, "reminder", "R")
    s.message(
        "T", "external-clock", "Configured no-answer wake fired.", 24, "question_event"
    )
    s.question("q3", "called", fact, "timed_out", "T")
    if late:
        s.message("S1", "D", "For attempt 1 I called PHONE-B from saved contacts.", 25)
        s.claim("called-late", "S1", "attempt.phone.called", "PHONE-B")
        s.claim("origin-late", "S1", "attempt.phone.origin", "saved contacts")
        s.question("q4", "called", fact, "answered", "S1", answers=("called-late",))
    return s


def a8():
    return a6(name="A8")


def replay_attacks(s):
    by_id = {x.id: x for x in s.inputs}
    return (
        (
            "missing-source",
            replace(
                by_id["found"],
                id="missing-source-claim",
                binding=Binding("absent", "depot", 0, 5),
            ),
            "missing source",
        ),
        (
            "cross-merchant-replay",
            replace(by_id["S1"], scope=Scope("OTHER-M", s.scope.order, s.scope.case)),
            "invalid id or cross-case scope",
        ),
        (
            "cross-order-replay",
            replace(
                by_id["answer-unknown"],
                scope=Scope(s.scope.merchant, "OTHER-ORDER", s.scope.case),
            ),
            "invalid id or cross-case scope",
        ),
        (
            "cross-case-replay",
            replace(
                by_id["q2"], scope=Scope(s.scope.merchant, s.scope.order, "OTHER-CASE")
            ),
            "invalid id or cross-case scope",
        ),
        (
            "changed-source-replay",
            replace(by_id["S1"], text="I know where it is."),
            "id reused with different content",
        ),
        (
            "changed-assertion-replay",
            replace(by_id["answer-unknown"], value="warehouse"),
            "id reused with different content",
        ),
        (
            "changed-question-replay",
            replace(by_id["q2"], reason="Send a report now"),
            "id reused with different content",
        ),
    )


ADVERSARIAL = {
    "A1": a1,
    "A2": lambda: a1(clarified=True),
    "A3": a3,
    "A4": a4,
    "A5": a5,
    "A6": a6,
    "A7": a7,
    "A8": a8,
}


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Print invented adversarial evidence; no calls or writes"
    )
    parser.add_argument("fixture", choices=ADVERSARIAL, default="A2", nargs="?")
    sheet = ADVERSARIAL[parser.parse_args().fixture]()
    print(report(replay(sheet.scope, sheet.inputs)))

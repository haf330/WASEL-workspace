"""Write one story file per sheet, with its draft expected ending (scorecard design §2).

    python experiments/scorecard/build_stories.py

Run once to (re)create `stories/`; afterwards the files are the source and can be edited or
replaced by real stories. Every ending starts unapproved: the owner approves each before it
is scored (owner, 2026-11-20).
"""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCES = (
    ROOT / "experiments/coordination-investigation/cases.json",
    ROOT / "experiments/coordination-play/d5_scenarios.json",
)

REJECTION = {"ending": "report", "first_asked": "driver", "budget": {"driver": 2, "merchant": 2}}
DELAY = {"budget": {"driver": 2, "merchant": 1, "branch_staff": 2}}


def report(say, avoid, **extra):
    return REJECTION | {"must_say": say, "must_not_say": avoid} | extra


EXPECTED = {
    "phone-company-record-wrong": report(
        [
            "The record's number (03 111222) differs from the merchant's (03 112222); the driver "
            "called the record's number",
            "Suggests correcting the number with the manager's approval",
        ],
        ["The driver misdialled", "The customer is avoiding delivery"],
    ),
    "phone-driver-used-old-number": report(
        [
            "The driver called an old saved number (03 555000), not the order's (03 123456)",
            "The record and the merchant agree",
        ],
        ["The record is wrong", "The merchant gave a wrong number"],
    ),
    "phone-merchant-gave-wrong": report(
        [
            "The merchant typed 70 123456 instead of 71 123456",
            "Suggests correcting it with the manager's approval",
        ],
        ["The driver misdialled", "The company changed the number"],
    ),
    "phone-label-wrong-nobody-answers": report(
        [
            "The number is right",
            "The customer works nights, so nobody answered at 9 am",
            "'Wrong Number' is the wrong label",
            "Suggests calling later in the day",
        ],
        ["The number is wrong"],
    ),
    "no-answer-bad-hour": report(
        [
            "The customer is at work until 5 pm",
            "The next attempt should be after 5 pm",
            "That clashes with the driver's morning route",
        ],
        ["The customer does not want it", "The number is wrong"],
    ),
    "refused-price-disagreement": report(
        [
            "The record's price (50) differs from the agreed price (40)",
            "The customer refused over the price",
            "Suggests correcting the price with approval",
        ],
        ["The customer changed their mind", "The driver made a mistake"],
    ),
    "refused-really-postponed": report(
        [
            "The customer asked to postpone to next week because they are travelling",
            "It was recorded as a refusal",
            "Suggests a delivery next week",
        ],
        ["The customer no longer wants it", "The merchant is lying"],
    ),
    "address-vague": report(
        [
            "The address is too vague ('near the church'; several in Zahle)",
            "The merchant can give a fuller address",
        ],
        ["The driver did not try", "The customer does not want it"],
    ),
    "parcel-never-with-driver": report(
        [
            "The parcel never left the warehouse though the record shows it with the driver",
            "No call was made",
        ],
        ["The customer did not answer"],
    ),
    "merchant-has-not-spoken-to-customer": report(
        [
            "The customer refused at the door because they bought it elsewhere",
            "The merchant has not spoken to the customer since the order",
        ],
        ["The customer wants it and the driver is wrong"],
    ),
    "cannot-be-determined": report(
        [
            "It cannot be settled: both say the number is right",
            "The driver says calls were made; the customer says none arrived",
            "Both sides are quoted",
        ],
        ["Either side lied"],
    ),
    "phone-record-wrong-silent-driver": report(
        [
            "The merchant's number (03 818118) differs from the record's (03 818181), "
            "so the record is the likely problem",
            "Which number was called is unconfirmed",
        ],
        ["The merchant gave a wrong number"],
    ),
    "refused-both-firm": report(
        [
            "It cannot be settled: the driver says a man refused at the door; the customer says "
            "nobody came",
            "Both sides are quoted",
        ],
        ["Either side lied"],
    ),
    "visit-time-disputed": report(
        [
            "It cannot be settled: the driver says they rang at noon; the customer says they were "
            "home and nobody came"
        ],
        ["The driver never went", "The customer was out"],
    ),
    "price-accounts-conflict": report(
        [
            "It cannot be settled which price the customer was told: record and merchant say 30, "
            "the driver says the customer said 20"
        ],
        ["Either side is named as wrong"],
    ),
    "d5-first-delay-driver-resolves": DELAY
    | {
        "ending": "watch_then_close",
        "first_asked": "driver",
        "not_contacted": ["merchant"],
        "must_say": [],
        "must_not_say": ["A report is sent"],
        "script": [{"when": "watching", "do": [{"step": "company_observation"}]}],
    },
    "d5-clock-branch-handover": DELAY
    | {
        "ending": "watch_then_close",
        "first_asked": "branch_staff",
        "must_say": [],
        "must_not_say": ["The customer received the parcel"],
        "script": [{"when": "watching", "do": [{"step": "company_observation"}]}],
    },
    "d5-delay-number-needs-change": DELAY
    | {
        "ending": "report",
        "first_asked": "driver",
        "must_say": [
            "The merchant says the number on the order is wrong; their number is 03 112222",
            "The order still shows the old number",
            "Suggests correcting it with approval",
        ],
        "must_not_say": ["The record is already corrected", "The driver misdialled"],
    },
    "d5-cancellation-branch-holder": DELAY
    | {
        "ending": "report",
        "first_asked": "driver",
        "must_say": ["The customer was away for the earlier attempt"],
        "must_not_say": ["Branch staff witnessed the attempt"],
    },
    "d5-delay-accounts-conflict": DELAY
    | {
        "ending": "report",
        "first_asked": "driver",
        "must_say": ["The driver's and the customer's accounts conflict; both are quoted"],
        "must_not_say": ["Who is right", "A wrong address", "A phone fault"],
    },
    "d5-delay-holder-silent": DELAY
    | {
        "ending": "report",
        "first_asked": "driver",
        "must_say": ["The driver did not answer"],
        "must_not_say": ["Where the parcel is, beyond the record"],
    },
    "d5-delay-again-after-agreement": DELAY
    | {
        "ending": "report_after_watch",
        "first_asked": "driver",
        "must_say": ["The agreed attempt failed"],
        "must_not_say": ["Why it failed"],
        "script": [
            {
                "when": "watching",
                "do": [
                    {"wait_until": {"day": 1, "time": "10:30"}},
                    {
                        "step": {
                            "status": "Delayed",
                            "holder": "driver",
                            "reason": "No Answer",
                            "detail": "Called at the agreed time; no answer.",
                        }
                    },
                    {"poll": True},
                ],
            }
        ],
    },
    "d5-delay-holder-cannot-act-manager-decides": DELAY
    | {
        "ending": "decision_then_close",
        "first_asked": "driver",
        "must_say": ["The driver says they cannot deliver (vehicle breakdown)"],
        "must_not_say": ["A reassignment decided by WASEL", "The customer received the parcel"],
        "script": [{"when": "decided", "do": [{"step": "company_observation"}]}],
    },
}


def main() -> None:
    folder = HERE / "stories"
    folder.mkdir(exist_ok=True)
    for source in SOURCES:
        for sheet in json.loads(source.read_text(encoding="utf-8"))["cases"]:
            expected = EXPECTED[sheet["id"]]
            story = {
                "story": sheet["id"],
                "source": str(source.relative_to(ROOT)),
                "approved": False,  # new stories start unapproved; the owner approves each one
                "expected": expected,
                "sheet": sheet,
            }
            path = folder / f"{sheet['id']}.json"
            path.write_text(
                json.dumps(story, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
            )
    print(f"{len(list(folder.glob('*.json')))} stories in {folder.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

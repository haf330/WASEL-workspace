"""The invented messages of the P9 scenarios, shared by the runner and the offline service.

`FIELDS` tells the offline scripted model what each message says; the paid run ignores it
and the real model reads the same texts. All names, numbers and places are invented.
"""

MERCHANT = "fixture-merchant-sender"
DRIVER = "synthetic:driver-7"
BRANCH_MANAGER = "synthetic:fixture-branch-manager"
BRANCH_STAFF = "synthetic:branch-staff"

# S1 English order.
S1_START = ("New order for Rana Khoury", "price 20 USD", "it is a normal parcel")
S1_FIRST = "her number is +12025550123"
S1_DURING = "Synthetic Area Alpha, building A"  # sent while the turn for S1_FIRST runs
S1_CORRECTION = "wait, make the price 25 USD"
S1_DONE = "That is all."
S1_APPROVAL = ("ok", "send it")  # one approval written as two messages

# S2 Arabic order.
S2_DETAILS = (
    "طلب جديد باسم ريم حداد",
    "رقمها +12025550188",
    "العنوان: المنطقة التجريبية ألفا، مبنى ب",
    "السعر 15 دولار",
    "الطرد عادي",
)
S2_DONE = "هذا كل شيء"
S2_APPROVAL = "نعم أرسله"

# S3 pickup.
# TM4: a pickup needs the ready time and the vehicle before it is sent (SV62 runner fix).
S3_YES = "ready at 3 pm, send a car. yes, please send it"

# S4 coordination while the merchant is busy.
S4_ORDER = "New order for Karim Saad"
# SV48: each person knows a few facts and answers what a message actually asks. A fact is
# given when any of its words appear in the message (lower case); several facts combine.
# Words are chosen so the message heading ("delivery delay") never matches by itself.
# Nothing matching gets an honest "I don't know." The manager answers any message.
S4_FACTS = {
    MERCHANT: (
        (
            (
                "customer told",
                "customer tell",
                "customer say",
                "customer said",
                "what has the customer",
            ),
            "The customer told me she will be home after 5 pm today.",
        ),
        (("details", "correct", "wrong"), "The details you sent are correct."),
        (
            ("fine with", "ok with", "limit", "when can", "receive", "available"),
            "Delivering after 5 pm today is fine with her; she gave no other limits.",
        ),
    ),
    DRIVER: (
        (
            ("what happened", "describe", "tell me what", "delivery attempt"),
            "I called the customer twice and nobody answered, so I kept the parcel.",
        ),
        (("what time", "when did", "time did"), "I called at about 9 am and again at 9:30 am this morning."),
        (("ring", "busy", "switched off", "out of service"), "It rang with no answer both times."),
        (("details", "correct", "wrong"), "The details you sent are correct."),
        (
            ("reach", "try again", "another attempt", "after 5", "go back", "still go"),
            "I can try again after 5 pm today.",
        ),
    ),
    BRANCH_STAFF: (
        (
            ("shelf", "branch", "parcel", "where"),
            "The parcel is still with the driver, not on our shelf.",
        ),
    ),
    BRANCH_MANAGER: (((), "OK, have the driver try again after 5 pm today."),),
}
S4_UNKNOWN = "I don't know."
# M145: in the paid run a model plays each person from these sheets (same facts as above);
# the offline run keeps the keyword answers so it stays free and repeatable.
S4_ROLES = {
    MERCHANT: "the merchant who sent the order",
    DRIVER: "the delivery driver who holds the parcel",
    BRANCH_STAFF: "branch staff",
    BRANCH_MANAGER: "the Branch Manager",
}
S4_SHEETS = {
    MERCHANT: {
        "language": "English",
        "facts": "The customer told you she will be home after 5 pm today; delivering after "
        "5 pm today is fine with her and she gave no other limits. The order details WASEL "
        "sent are correct.",
        "behaviour": "Busy entering another order; answers briefly.",
    },
    DRIVER: {
        "language": "English",
        "facts": "You called the customer twice, at about 9 am and 9:30 am this morning; it "
        "rang with no answer both times, so you kept the parcel. The order details are "
        "correct. You can try again after 5 pm today.",
        "behaviour": "Friendly and practical; answers what is asked.",
    },
    BRANCH_STAFF: {
        "language": "English",
        "facts": "The parcel is still with the driver, not on the branch shelf.",
        "behaviour": "Answers briefly.",
    },
    BRANCH_MANAGER: {
        "language": "English",
        "facts": "You decide after reading WASEL's report. Your decision: have the driver try "
        "again after 5 pm today.",
        "behaviour": "Busy; replies once with the decision in your own words.",
    },
}
S4_MAX_REPLIES = 6  # per person, so a run always ends
DAYTIME_HOUR = 10  # The call times fit the 10:00 test clock (SV48), so they never sound like the future.
# S4 and S7 start at 10:00 Beirut time on the simulator's clock


def s4_reply(who, message):
    """What this person says to `message`, from their facts only."""
    text = message.lower()
    found = [
        answer for words, answer in S4_FACTS[who] if not words or any(w in text for w in words)
    ]
    return " ".join(dict.fromkeys(found)) or S4_UNKNOWN


# S5 English order with real geography (paid run only).
S5_DETAILS = (
    "New order for Lina Aoun",
    "her number is +12025550177",
    "Hamra Street, Bliss building, 3rd floor, Beirut",
    "price 30 USD",
    "it is a normal parcel",
)

# S6 English order that leaves the parcel type out (live only): does the agent ask?
S6_DETAILS = (
    "New order for Omar Haddad",
    "his number is +12025550166",
    "Hamra Street, Bliss building, 2nd floor, Beirut",
    "price 40 USD",
)
S6_ANSWER = "No, it is not bulky or heavy."

FINISHED = {S1_DONE, S2_DONE}
APPROVALS = {"send it", S2_APPROVAL}

FIELDS = {
    "New order for Rana Khoury": (("customer_name", "Rana Khoury", "Rana Khoury", "addition"),),
    "price 20 USD": (("order_price", "20", "price 20 USD", "addition"),),
    S1_FIRST: (("customer_phone", "+12025550123", "+12025550123", "addition"),),
    S1_DURING: (("original_address", S1_DURING, S1_DURING, "addition"),),
    S1_CORRECTION: (("order_price", "25", "price 25 USD", "correction"),),
    "it is a normal parcel": (("parcel_service", "normal", "normal parcel", "addition"),),
    "الطرد عادي": (("parcel_service", "normal", "عادي", "addition"),),
    S2_DETAILS[0]: (("customer_name", "ريم حداد", "ريم حداد", "addition"),),
    S2_DETAILS[1]: (("customer_phone", "+12025550188", "+12025550188", "addition"),),
    S2_DETAILS[2]: (
        (
            "original_address",
            "المنطقة التجريبية ألفا، مبنى ب",
            "المنطقة التجريبية ألفا، مبنى ب",
            "addition",
        ),
    ),
    S2_DETAILS[3]: (("order_price", "15", "السعر 15 دولار", "addition"),),
    S4_ORDER: (("customer_name", "Karim Saad", "Karim Saad", "addition"),),
}

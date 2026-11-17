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
S3_YES = "yes, please send it"

# S4 coordination while the merchant is busy.
S4_ORDER = "New order for Karim Saad"
S4_ANSWERS = {  # each person answers only messages about the case, in order
    MERCHANT: (
        "The customer told me she will be home after 5 pm today. The details you sent are correct.",
        "Yes, delivering after 5 pm today is fine with her.",
    ),
    DRIVER: (
        "I called the customer twice and nobody answered, so I kept the parcel.",
        "I called at about 2 pm and again at 2:30 pm. The details you sent are correct.",
        "I can try again after 5 pm today.",
    ),
    BRANCH_STAFF: ("The parcel is still with the driver, not on our shelf.",),
    BRANCH_MANAGER: ("OK, have the driver try again after 5 pm today.",),
}
S4_NOTHING_MORE = "I have nothing more to add."  # once each list is used up, at most twice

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

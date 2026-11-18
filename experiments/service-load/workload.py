"""Fixed synthetic inputs shared by the runner and the scripted model."""

from dataclasses import dataclass

CASE_MERCHANT = "fixture-merchant"
CASE_SENDER = "fixture-merchant-sender"
DRIVER = "synthetic:driver-7"
SEED_QUESTION = "What did the customer tell you?"
WAKE_QUESTION = "What happened on the delivery attempt?"
WAKE_NOTE = "service_load_fixture"
APPROVAL = "Yes, send this order."
FINISHED = "That is all."
GREETING = "Please send the order details: customer, phone, address and price."
SUMMARY = "Full order summary"
ACKNOWLEDGMENT = "Your order is saved."
RECEIPT = "Official order number: "
BURST_WAIT = 0.5
WORKER_INTERVAL = 0.2


def driver_reference(index):
    return f"load-driver-{index:03}"


@dataclass(frozen=True)
class Merchant:
    index: int

    @property
    def merchant_id(self):
        return f"load-shop-{self.index:03}"

    @property
    def sender(self):
        return f"{self.merchant_id}-sender"

    @property
    def name(self):
        return f"Load Fixture {self.index:03}"

    @property
    def fields(self):
        return (
            ("customer_name", self.name, f"Customer {self.name}", self.name),
            (
                "customer_phone",
                f"+1202555{100 + self.index:04}",
                f"Phone +1202555{100 + self.index:04}",
                f"+1202555{100 + self.index:04}",
            ),
            (
                "original_address",
                f"Synthetic Area Alpha, building {self.index:03}",
                f"Synthetic Area Alpha, building {self.index:03}",
                f"Synthetic Area Alpha, building {self.index:03}",
            ),
            (
                "order_price",
                str(20 + self.index),
                f"Price {20 + self.index} USD",
                f"{20 + self.index} USD",
            ),
        )

    def details(self):
        lines = [item[2] for item in self.fields] + [FINISHED]
        if self.index == 1:
            return ("\n".join(lines[:2]), "\n".join(lines[2:]))
        return ("\n".join(lines),)

    def event(self, stage, **payload):
        return {"sender": self.sender, "message_id": f"{self.sender}-{stage}", **payload}

    def expected_order(self):
        return {
            "merchant": self.merchant_id,
            "recipient": f"whatsapp:{self.sender}",
            "summary_excerpts": [excerpt for _, _, _, excerpt in self.fields],
            "shipment_fields": {field: value for field, value, _, _ in self.fields},
            "events": [
                self.event("menu", kind="menu", menu="order"),
                *(
                    self.event(f"details-{index}", kind="text", text=details)
                    for index, details in enumerate(self.details())
                ),
                self.event("approve", kind="text", text=APPROVAL),
            ],
        }

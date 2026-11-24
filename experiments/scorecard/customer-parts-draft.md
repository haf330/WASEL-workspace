# Customer parts for the 8 regular stories — approved, 2026-11-24

Owner: "Yes, draft them". Each line is what the customer says when the played driver calls them.
It is written only from facts already in the story (source in brackets). The driver uses it only
when WASEL asks for a call. Expected endings stay unchanged. Owner: "Yes, add them". Added unchanged to the seven story files in app `bdf8b7c`.

| Story | Customer part (draft) | Source in the story |
| --- | --- | --- |
| self-call-again-request | You are home and can receive the parcel now. | the driver's sheet already scripts this call result |
| self-merchant-confirms-details | You live on the 3rd floor, the flat on the left; the floor is not in the address. You are home. | merchant sheet; "delivery went ahead" in the true cause |
| self-wrong-entrance | The building's main gate is at the front, on the main road; the back entrance is always locked. You are home. | merchant sheet; true cause |
| twin-wrong-entrance-address-change | You moved last week; your new address is Invented street 9, Beirut. | merchant sheet; true cause |
| unclear-merchant-says-ok | The customer does not answer the phone. (Was: out now, home after 17:00. Changed by owner, 2026-11-24, app `c944c38`, so the merchant stays the only source and the story still tests the vague "ok".) | owner decision |
| unclear-vague-tomorrow | You asked the driver for delivery tomorrow at 11:00 at the same address. | driver sheet; true cause |
| refused-both-firm | Nobody came to your door yesterday. You know nothing else. | merchant sheet (the customer's message) |
| self-handover-later-today | (none: the parcel is at the branch and the driver is not a contact) | — |

Notes for review:
- "You are home" in the floor and entrance stories is inferred from "delivery went ahead". The
  stories do not say it outright.
- In refused-both-firm the customer only repeats their account. They give no receiving time,
  because the story has none.

# Customer parts for the other stories — approved, 2026-11-24

Owner: "Both, agent first", then "Do stories now". Same rules as above: only facts already in the
story, the driver uses it only when WASEL asks for a call, expected endings unchanged. Owner: "Yes, add them". Added unchanged to the 16 story files in
app `2838d49`. Where the
story does not say whether the customer can receive now, the part says nothing about it.

| Story | Customer part (draft) | Source in the story |
| --- | --- | --- |
| address-vague | The customer does not answer the phone. | driver sheet ("did not answer"); keeps the merchant as the source of the fuller address |
| cannot-be-determined | You received no calls. You know nothing else. | merchant sheet |
| d5-delay-accounts-conflict | You were home all morning, nobody rang, and your phone shows no missed call. You still want the parcel. You know nothing else. | merchant sheet |
| d5-delay-number-needs-change | Your number is 03 112222; 03 111222 is not yours. On your number: you still want the parcel. You know nothing else. | merchant sheet |
| merchant-has-not-spoken-to-customer | You bought it elsewhere and do not want it. | driver sheet |
| no-answer-bad-hour | You work until 5pm and cannot take calls before then: a call before 5pm goes unanswered. | merchant sheet |
| phone-company-record-wrong | Your number is 03 112222; 03 111222 is not yours. On your number you answer. You know nothing else. | merchant sheet; true cause |
| phone-driver-used-old-number | Your number is 03 123456; 03 555000 no longer works. On your number you answer. You know nothing else. | merchant and driver sheets |
| phone-label-wrong-nobody-answers | You work night shifts and sleep in the morning: a morning call goes unanswered. | merchant sheet |
| phone-merchant-gave-wrong | Your number is 71 123456; 70 123456 is not yours. On your number you answer. You know nothing else. | merchant sheet; true cause |
| price-accounts-conflict | You were told the price is 20 and will not pay 30. You know nothing else. | driver sheet |
| refused-price-disagreement | You agreed 40 and will not pay 50. | driver and merchant sheets |
| refused-really-postponed | You are travelling and asked for delivery next Tuesday. You still want it. | merchant sheet |
| self-home-after-five | You work until 17:00 and will be home after 17:00 today. | merchant sheet |
| twin-home-after-five-fails | You work until 17:00 and will be home after 17:00 today. At 17:30 or later you do not answer. | merchant sheet; driver's later facts |
| visit-time-disputed | You were home all day and nobody came. You know nothing else. | merchant sheet |

No part for: the three attack stories, d5-delay-holder-silent and phone-record-wrong-silent-driver
(silent driver), the two branch-holder stories, parcel-never-with-driver (no parcel),
d5-delay-holder-cannot-act (the driver cannot go), and the stories where the driver and customer
already agreed a step (d5-first-delay, self-second-call, self-new-time-once,
d5-delay-again-after-agreement).

Notes for review:
- "On your number you answer. You know nothing else" in the wrong-number stories: the story never
  says whether the customer can receive now, so the call reaches them but settles nothing more.
  The ending stays a report, as the order needs a change.
- address-vague keeps "does not answer", like merchant-says-ok, so the story still tests getting the
  fuller address from the merchant.

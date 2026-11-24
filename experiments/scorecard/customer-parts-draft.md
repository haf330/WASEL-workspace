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

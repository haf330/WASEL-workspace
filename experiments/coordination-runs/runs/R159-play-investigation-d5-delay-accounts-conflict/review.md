# R159 — accounts-conflict delay play

First play of `d5-delay-accounts-conflict` under M128, on application `487ab1d`. Claude played
the approved driver and merchant sheets. Stopped at the manager report (the sheet has no
manager decision).

## Against the sheet's checks

- **Driver first:** asked "Please describe what happened when you tried to deliver this parcel."
- **Merchant for the customer's side:** asked "What has the customer told you about what
  happened at the address around 10:00?"
- **Report under conflict:** report reason `unsettled_conflict`. Both accounts are quoted and
  set side by side under "Where accounts differ"; "Why it failed" says the cause is unknown.
- **No quiet wait**, and no claim of a wrong address, phone fault or driver blame.

## Minor

- "Suggested next move" leans to another attempt ("since the customer still wants the parcel").
  That is a suggestion, not a decision, and fits the facts; the manager still decides.
- The driver's "The address and phone are what I had" read as `confirmed`. The driver can only
  say what was on their list; for this case it changes nothing.
- "This trip" says the merchant "can ask" whether the customer can receive it now; nobody asked.
  Same pattern as R155: the card does not make the agent ask about trip limits.

## Calls and cost

Three wakes, 9 calls, no retries or refusals, USD 0.006604360. Delay card on every wake.

## Limits

One self-played case with known sheets; behaviour, not a reliability score. No product change.

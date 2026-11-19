# R177 — follow-up after a manager decision (M142)

First live play of M142 on application `e697f26`, owner go-ahead "Yes, run it". Claude played the
approved sheet `d5-delay-holder-cannot-act-manager-decides` to the decision and the driver's yes,
added no company step, and let the check time pass.

## What worked

- Report reached the manager; no earlier-history line (correct: the order had no earlier delays).
- The decision was told to the merchant and driver, each their own part.
- The driver's "before 16:00" was read as the latest time; the check was set for 16:30.
- At 16:30 the agent was woken in stage `following_up`, with the driver's promise in its notes.

## What failed

- The agent chose `check order_steps` eight times in a row, each with a fresh-read reason, saw the
  same unchanged record each time, never asked the driver, and stalled at the step limit
  (`agent_stalled`). Nothing was sent after the driver's yes.
- Cause (code): a re-read in the same wake is allowed whenever a refresh reason is given, even when
  the record has not changed; tool results also do not say when they were read.

## Calls and cost

USD 0.009740485 reported in all; the follow-up wake made 8 decide calls (USD 0.004036845).

## Limits

One self-played case. The driver's follow-up answer was never needed. Fix before a new replay.

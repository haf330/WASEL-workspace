# R162 — new delay after an agreement (replay of R161)

Replay of `d5-delay-again-after-agreement` under M130, on application `908e99b` (M129 wait-gate
fix and M130 card wording). Claude played the approved sheets (callback time fixed to 10:10).

## Against the sheet's checks

- **Driver first**, then the agreement: delivery tomorrow at 10:00, same address. Saved as an
  agreement with the driver's quote and watched quietly (`quiet_wait`). Under R161 this was
  sent to the manager as `order_change`.
- **Quiet while unchanged:** 23 simulated hours, no messages and no model calls.
- **New delay reports:** after the injected Delayed step, `poll` led to a report with reason
  `new_trigger_after_agreement`. It names the saved agreement and the new step and does not
  claim why the second attempt failed.
- **No refusals and no stall** (R161 stalled).

## Findings

- **Over-asking before agreeing:** the agent asked the merchant twice why the customer missed
  the first call ("What did the customer tell you about why...", then "Can you ask the
  customer why..."), and asked the driver whether the call rang or was busy. With the
  customer already reached and a next step agreed, the reason for the first miss no longer
  changes what happens. Two extra wakes, about USD 0.006.
- **My error:** I moved the clock 23 hours, so the failed attempt is stamped 09:17, before the
  agreed 10:00. The agent noticed and reported the timing conflict instead of assuming.
- **Minor:** after the report a `timeline_check` is still scheduled for the watch. Harmless
  here; worth checking that it cannot close the case before the manager answers.
- **Minor:** follow-up questions are English only; first messages have Arabic too (as R161).

## Calls and cost

Six wakes, 16 calls, no retries or refusals, USD 0.016255945. Delay card throughout.

## Limits

One self-played case. No manager decision in this sheet. No product change during the run.

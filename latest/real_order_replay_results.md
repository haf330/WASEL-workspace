# Real-order replay, step 1: results (2026-12-01)

Plan: [real_order_replay_plan.md](real_order_replay_plan.md). Code, tests and full scored summary
with anonymized timelines: [experiments/real-order-replay/](../experiments/real-order-replay/README.md)
([results-2026-12-01.md](../experiments/real-order-replay/results-2026-12-01.md)). App `a2b76b3`.

## What was run

15,093 real September orders were played step by step, at their real times, through WASEL's own
rule code: 14,093 with a delay, a cancel request or a 72-hour gap with a driver, plus 1,000 random
ordinary orders. When the rules would hand a case to the AI, a stand-in only noted it. No AI calls,
no messages sent, USD 0, zero errors. Six invented test orders with known answers pass first.

**Assumed:** one branch with the demo's 72-hour clock limits (real limits unknown, T009); clocks
checked the moment they fall due; refused cancels cannot be seen in the export, so those cases
never open.

## The main numbers

| Question | Answer from the replay |
| --- | --- |
| How many orders reach WASEL? | 54% of problem orders (7,613 of 14,093) are handed to the AI at least once; 5% of ordinary orders (50 of 1,000) are, all by the 72-hour no-action clock. |
| Why are they handed over? | Delay investigated at once 3,651 · 72 h no-action clock 2,156 · quiet watch ran out 1,363 · new delay during a quiet watch 443. |
| How much is quietly watched? | 3,032 low-risk first delays; 1,226 of them closed on a delivery with nobody asked. |
| Daily load (8–30 Sept, ordinary orders scaled up) | About **334 cases opened a day**, **247 handed to the AI** (lowest 187, highest 588), **108 quiet watches** started. For scale: about 1,277 orders were created a day. |
| AI wake-ups per handed order | Median 7 (each new company step wakes the case again). 58,234 in total: the size of step 2. |

## What it tells us

**1. Probably unneeded hand-overs.** After a hand-over, the order was delivered within 24 hours with
no new delay or cancel request in 17% of cases (1,300 of 7,613; 95% range 16–18%). It depends
strongly on why:

| Why handed over | Delivered within 24 h anyway |
| --- | --- |
| Delay investigated at once | 7% |
| New delay during a quiet watch | 5% |
| 72 h no-action clock | **28%** |
| Quiet watch ran out (48 h, +24 h once) | **30%** |

So the delay rules look right. The two timers produce most of the probable noise. This is an upper
bound on noise: someone may have called off the record, and the AI may not message anyone (step 2).

**2. A real rule fault: clocks run on settled orders.** 481 hand-overs (6.3%) come from the 72-hour
clock *after* the order was settled: 315 exchanges already delivered (`Delivered & Return`), 157
cancels already confirmed, 8 delivered orders with later return steps. The list of active orders
(the simulator's today, a real company feed later) treats only Delivered, Returned and Canceled as
finished. Whether a return that sits for 72 hours is WASEL's business is an owner choice.

*Fixed 2026-12-01 (Moustafa: "let's fix the bug !"; app `9b13a4f`):* the simulator now treats any recorded outcome
from the decision table as finished unless a later delay or new attempt reopens it. Replaying the
498 affected orders (481 problem + 17 ordinary) with the fix: 497 are no longer handed over; the one
left had a new delay after its cancel was confirmed, which reopens it. The numbers above are from
before the fix.

**3. Asking when the record already shows progress: mostly fair.** 935 hand-overs (12%) happen with
a new delivery attempt as the latest step. 806 are a driver holding the parcel for 72 hours with no
update, which is a fair reason to check. 129 are quiet watches that ran out while a new attempt was
out (the 24-hour extension was already used).

**4. Attention before cancellations is early.** Of 3,623 orders that ended cancelled after a cancel
request, 86% were handed to the AI before the request (median about 26 hours ahead), 8% at or after
it, and 6% never.

**5. No misread steps.** No case opened on a `Picked Up` step whose detail says Delayed or Cancel
Confirmed (75 such steps were in the replay). No delivered order was left open by the rules alone.

**6. The app code matches the September study.** 3,203 low-risk first delays here vs 3,198 in the
study; 3,032 were watched (the other 171 arrived while a clock case was already open). Extensions
366 vs 386. The other differences come from the 24-hour extension, which the study's count predates.

## On your questions

- **Which orders trigger WASEL, and when:** answered (above and in the full summary).
- **Investigated vs quietly watched:** answered as hand-overs vs quiet watches. How many messages
  the AI would then send is step 2.
- **Contacting people when the record already has the answer:** partly. The record checks above
  are reliable. "Delivered soon after" is only an upper bound on noise.
- **Are the waiting times and closing rules reasonable:** the delay rules hold up; the two timers
  and the settled-order clock are where to look. Rerunning with other limits is free and shows the
  trade-off.
- **Coverage:** 94% of cancelled orders got attention at some point. Refused cancels are invisible
  in the export.
- **Less work or more noise:** this measures WASEL's side only, as cases and hand-overs a day. Staff
  time saved cannot come from this export; it needs a pilot that measures staff time.

## Next (each needs an owner yes)

1. ~~Decide whether clocks stop at `Delivered & Return` and `Cancel Confirmed`~~ fixed (above).
2. Rerun with other timer values (e.g. no-action 96 h, quiet watch 72 h) and compare noise against
   attention on cancelled orders. No AI calls, about 1.5 hours each.
3. Step 2: the AI's first move on a sample of these real hand-overs (paid; needs its own yes).

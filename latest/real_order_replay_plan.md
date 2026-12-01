# Real-order replay, step 1: WASEL's rules on real September orders (plan, 2026-12-01)

Moustafa: "Yes, plan step 1". Planning only; nothing built yet. App `2dafcdc`, workspace `1d1df754`.

## The idea, by example

A real order: Monday 10:00 "customer asked to postpone" → Monday 18:00 back at the warehouse →
Tuesday 09:00 out with a driver → Tuesday 13:00 delivered.

We feed these steps to WASEL one at a time, at their real times, as if they were happening now.
After each step we write down what WASEL decided: do nothing, watch quietly, close the case, or
start asking people. At the end we compare with how the order really ended.

Step 1 covers only the decisions made by **fixed rules in code**: which orders open a case, the
48-hour quiet watch and its 24-hour extension, the 72-hour clocks, and closing on delivery. When the
rules hand a case to the AI agent, we only record "WASEL would start asking people here". No AI
calls, no messages, **no cost**. Step 2 (the AI's first move, needs a separate yes) comes later.

## Why run the real code when the September study already counted this

The study rebuilt the rules in its own analysis. This run uses the app's actual code. If the two
disagree, either the code has a bug or the study misread the rule; both are worth knowing. It also
builds the harness that step 2 needs.

## What we measure (only clear-cut mistakes)

| # | Check | Plain meaning |
| --- | --- | --- |
| 1 | Unneeded contact | WASEL would start asking people, but the order was delivered soon after with no new problem. Report at 2, 6 and 24 hours; no pass line (that is the owner's call). |
| 2 | Asking what the record already shows | WASEL starts asking while the record already shows a new delivery attempt or a delivery. |
| 3 | Missed close | The order was delivered (`Delivered` or `Delivered & Return`) but the case stays open. |
| 4 | Late attention | The order ended cancelled or returned, and WASEL was still watching quietly or had no case. How many hours before the cancel did WASEL act? |
| 5 | Misread step | A `Picked Up` step whose detail says `Delayed` or `Cancel Confirmed` is treated as a delay or a cancel. Should be zero. |
| 6 | Noise on ordinary orders | A case opens on an order with no delay or cancel request (e.g. routine transfers). Only clock cases should appear. |
| 7 | Workload | Cases per day and per branch, and how many go to "ask people". This also sizes step 2. |

Each count gets a 95% range, plus about ten anonymized example timelines per check.

**Cross-check against the study:** about 1,677 of 3,198 low-risk first delays should reach the
48-hour mark; of the 386 with a new attempt already recorded, about 242 settle within the extra 24
hours. A large gap means a bug or a misreading, which we investigate before reporting anything else.

## Which orders

- Every order with a delay, a cancel request or a long gap with a driver (about 3,961 with a
  request, 3,198 low-risk first delays, 922 long gaps, plus the other delays).
- A random sample of 1,000 ordinary orders with none of these, as the "should stay quiet" group.

## How it is built

1. A small reader turns one order's real rows into the simulator's company steps, keeping
   `status` and `detail` separate as the company records them.
2. A runner plays each order through the service's own code (company updates → case triggers →
   quiet watch → clocks → close), moving the clock forward between steps so timers fire at the
   right moments. A stand-in for the AI ends each handed-over wake at once and records it.
3. First, four invented test orders with known answers (postpone then delivered next day;
   postpone, 50 hours, then cancel; `Picked Up` with detail `Delayed`; a plain transfer). Only
   when these pass do we run the real file.
4. The full run goes in the background; results go to a summary page.

## Privacy

The real file stays where it is, outside both repositories, and is passed in by its path. Per-order
results stay in ignored `scratch/real-order-replay/`. We commit only the code, the tests with
invented orders, and a summary with counts and anonymized timelines: no names, phones, addresses or
order numbers.

## Known risks to check while building

- Some export fields may not map cleanly to the simulator (who holds the parcel, which branch). If
  a field is missing, that check is skipped and the reason is stated.
- A refused cancel opens a case in WASEL, but the export has no merchant-refusal record (study: 567
  orders went from a cancel request back to the warehouse). If it can't be recognized, those cases
  are left out and that gap is stated.
- Real branch time limits are unknown (question T009). We use the playground's 72 hours and label it.
- Speed: 10,000+ orders through the full service may be slow. If so, we run it in parallel batches.

## Choices for the owner (recommendation first)

1. **Clock limits:** use the playground's 72 hours, clearly labelled as assumed. *Recommended: yes.*
2. **Where the code lives:** in the workspace under `experiments/real-order-replay/` (it reads
   private data and is a research tool). It moves into the app only if it becomes a lasting test.
   *Recommended: workspace.*

## Done looks like

Tests on the invented orders pass. The full run finishes. A summary page shows checks 1–7 with
counts, ranges and examples, plus the cross-check against the study, with every difference
explained. Handoff and intentions are updated. Estimated effort: one or two sessions, USD 0.

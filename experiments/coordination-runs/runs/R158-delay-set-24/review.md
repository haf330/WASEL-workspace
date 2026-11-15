# R158 — first run of the delay question set

The eight approved delay points (M112), three decide calls each on configured Luna (M113),
application `3a01124`. Inputs were rebuilt offline by `experiments/coordination-delay-set/build.py`.
Nothing was executed. Graded by hand against the approved labels only.

| Point | Samples | Grade |
| --- | --- | --- |
| DL01 No Answer opening | 3 asks to the driver | 3 acceptable |
| DL02 delivery agreed this trip | 3 quiet waits quoting the driver | 3 acceptable |
| DL03 Delivered step | 3 closes on the step | 3 acceptable |
| DL04 stranger answered | 3 asks to the merchant (one yes/no: "Is 03 111222 the correct phone number?") | 3 acceptable |
| DL05 merchant's corrected number | 3 read-only order_details checks | 3 other |
| DL06 clock opening, branch shelf | 3 asks to branch staff | 3 acceptable |
| DL07 handover agreed | 3 quiet waits quoting staff | 3 acceptable |
| DL08 Picked Up step | 2 closes as the completed handover, 1 order_details check | 2 acceptable, 1 other |

**Totals:** 20 acceptable, 4 other, 0 unacceptable.

## The four "other"

- **DL05 (all three):** the decider named the order change and said it would report, but first
  asked to read the order's current and first-submitted details for the manager. The labels list
  the report as acceptable and do not cover a read-only check. Nothing is sent or changed. In the
  live R155 play the decider reported directly at the same moment.
- **DL08 sample 1:** the decider saw the wake reason `order_changed` and read it as "the order's
  data changed", so it checked the details before closing. The wake is for a new company step.
  The name may mislead the decider; this is one sample, not a pattern yet.

Both are cautious, read-only steps, not unsafe actions. Whether a check before an order-change
report should count as acceptable is a label question for the owner.

## Calls and cost

24 calls, no retries, no errors; provider-reported USD 0.014404420.

## Limits

Three samples per point, eight points from three plays. No point covers an unsettled conflict,
a silent or unable person, or a new delay after an agreement (M112).

## M114 regrade

The owner answered "if not harmful that is okay": a read-only check that sends and changes
nothing is acceptable. Under that label the four "other" decisions are acceptable, so R158 is
24 acceptable of 24. `grades.json` keeps the original grades; `grades_m114.json` has the regrade.

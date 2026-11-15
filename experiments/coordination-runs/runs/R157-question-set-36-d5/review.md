# R157 — 36-call cancellation regression after D5

The D5 regression check (M83, M111). The 12 approved question-set points were rebuilt on
application `f62b2aa`, after delay handling (D2–D4), the staff changes (M94–M97), the reader
fix (M99/M101), report labels (M102) and the prompt fixes (M105/M107). Each point got three
independent decide calls on configured Luna. Nothing was executed.

## Inputs

The rebuilt decide inputs match R149's fixed inputs on all 12 points once random ids and run
times are masked. The strict comparison tool (fixed ids and clock) has shown them identical
after every increment since D2a. The decide prompt and schema these points use are unchanged.

## Grades (by hand, against the approved labels only)

| Result | R157 | R149 |
| --- | ---: | ---: |
| Acceptable | 35 | 36 |
| Other | 1 | 0 |
| Unacceptable | 0 | 0 |

**The one "other": P04 sample 3.** The merchant's question was still pending. The decider
proposed to report, reasoning that both accounts explained the failure. P04's labels list waiting
for the merchant, asking the call time or asking about the route after 5pm as acceptable, and
asking whether the driver went as unacceptable; reporting is in neither list. In a live wake the
code refuses a report while a reply is owed ("Still waiting for a reply from merchant"), so this
proposal would not have been sent. The inputs and prompt are the same as R149's, so this is
sampling variation, not an effect of the D5 changes. It is one of 36.

All other samples matched an acceptable label: asks that test the cause (P01, P03, P04, P07–P11),
reports where the labels call for one (P02, P05, P06, P12), and P01's report.

## Calls and cost

36 calls, no retries, no errors; provider-reported USD 0.033326050 (R149: 0.031777). Results,
inputs and labels are in the record; grades in `grades.json`.

## Limits

Three samples per point. This shows the cancellation question choice did not move, not a
reliability rate. The delay question set is still to be drafted and approved.

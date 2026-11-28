# Postponed deliveries: is a follow-up trigger justified? — September 2026 (aggregates only)

Moustafa's session, 2026-11-28, on the owner's request to study postponed deliveries before
changing triage. Source: the September export, analysed in ignored `scratch/`. Only counts
and shares are here. Every figure is an association in one month, not a cause. Companion to
`presentation_impact_and_roi_2026-11-28.md` (section 5).

## Answer

No. A follow-up for postponed orders whose expected delivery does not happen is not
justified on this data.
- **The export has no expected date.** A postpone is just a `Delayed` step with the reason
  label, entered by the driver (99.7%). There is no agreed day or time in any field.
- **"No attempt yet" is a weak signal.** The company's normal re-attempt takes a median of
  42 h. So the absence of an attempt mostly looks like the normal schedule.
- **The existing triage already catches most postpone failures.** 317 of 430 had a second
  delay before the cancel request.

The justified change found by this study is a different one. The Arabic-only first-delay
label `لم يرد اكثر من مرة` is missing from Proposal 5's risky list. Adding it would catch 64
more failures with 90 cases a month.

## 1. What postponed orders do

- 2,083 orders had `Request Postpone طلب تأجيل` as their first delay; 79.5% were delivered.
  The 2,564 postpone steps across 2,256 orders make it the most common delay reason.
- 430 of them failed:
  - **317** had a new attempt, a second delay, then the cancel request. The triage rule
    "any second delay" already opens a case for these.
  - **17** had a new attempt and then a cancel request without a second delay.
  - **96** had a cancel request with no new attempt at all. These are the only ones triage
    cannot see through a delay.
- What the 96 look like:
  - The cancel request came a median of 46 h after the postpone (quartiles 18 h and 73 h).
  - Cancel reasons: `Cancel By Customer` 43, `Numerous Postpone` 26,
    `لم يرد اكثر من مرة` 17, others 10.
  - Most reasons record a further contact without a new dispatch: the customer refused, or
    postponed again, or did not answer the office's calls. That is the manual follow-up that
    already happens.
- How long the next attempt takes for orders that were then delivered:
  - Median 42 h; 33% within 24 h, 62% within 48 h, 83% within 72 h, 10% after 91 h.
  - That spread is the company's ordinary schedule, so a late attempt is not unusual.

## 2. Backtest of a fixed "no new attempt" clock after a postpone

The clock fires X hours after the postpone. It does not fire if a new attempt, a delivery or
a cancel request came first.

| X | Fires a month (a day) | Share of postpones | Of those, delivered anyway | Failed (base 20.6%) | Of the 96 caught before the cancel | Not an explicit refusal | Fires per catch |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 24 h | 1,407 (47) | 67% | 1,105 | 21.5% | 61 | 40 | 23 |
| 36 h | 1,160 (39) | 56% | 885 | 23.7% | 56 | 38 | 21 |
| 48 h | 838 (28) | 40% | 621 | 25.9% | 46 | 31 | 18 |
| 60 h | 633 (21) | 30% | 459 | 27.5% | 38 | 24 | 17 |
| 72 h | 380 (13) | 18% | 273 | 28.2% | 25 | 16 | 15 |

- **Precision barely moves.** It rises from the 20.6% base to only 22–28% at any delay.
  Waiting longer cuts alerts but also catches, because half of the 96 are cancelled within
  46 h.
- **No feature narrows it.** At 48 h, the share of fired cases that are among the 96 is 4–8%
  whichever split is used: earlier dispatches, amount band, whether the parcel went back to
  the warehouse, or the hour of the postpone. Mondays and Tuesdays run about 10%. A customer
  with an earlier failed order this month runs 20%, but that is only 20 orders.
- **The money ceiling is small.** All 96 together carry about USD 210 of Talabetak delivery
  charges. Model cost is negligible: 838 cases × USD 0.015 = USD 13 a month. The real cost is
  18 contacts with drivers, branches or customers per catch, mostly about orders that were on
  their normal schedule.

## 3. Approaches compared

| Approach | Judgement | Evidence |
| --- | :---: | --- |
| Investigate every postpone | 2/10 | 2,083 cases a month and 79.5% are delivered anyway. This is the cost triage exists to avoid. |
| Fixed "no attempt after X h" clock | 3/10 | 15–23 fires per catch, precision near the base rate, at most 31–40 non-refusal catches a month (table above). |
| Watch the agreed date, once a date is known | 7/10 in principle, untested | It fires only when a stated expectation is missed, so it is discriminating by design. But the export has no date. WASEL learns one only by opening a case and asking, which is the every-postpone cost again. It is affordable only if the company records the date at the postpone. |
| Rely on the second delay and the 72-hour clock (current triage) | 8/10 for postpones | 317 of 430 postpone failures (74%) reached through a second delay before the cancel request. |
| Add `لم يرد اكثر من مرة` to the first-delay risky list | 9/10 | 90 first-delay orders a month, 17.8% delivered. 64 failures reached without a second delay: 1.4 cases per new catch. |

Other first-delay labels triage leaves to watch, by cases per new catch:
- `Specific Time` 5.7 and `Not Available` 6.5: these sit between the two groups.
- `Request Postpone` 19.3 and `Transfer` 26.8: these do not justify a first-delay trigger.
- `Not Available` starts ten approved stories that expect WASEL to ask the driver first.
  That was haf330's earlier reason to stop, so it should not change without the owner.

## 4. Recommendation

1. **No postpone clock.** Keep postpones on watch, as Proposal 5 has them. The second delay
   and the 72-hour clock cover them.
2. **Add the label to the risky list.** Treat a first delay of `لم يرد اكثر من مرة` as risky.
   It is a label gap: the list was written in English terms, and "No Answer" does not match
   this Arabic-only label. This is a product change for the owner to approve; nothing is
   coded.
3. **Ask Talabetak whether drivers or staff can record the agreed postpone date.** If they
   can, a watch on "agreed date passed, no attempt" becomes testable. It should then be
   backtested before it is built.

## Correction to the ROI brief

The ROI brief said most single-attempt cancels missed by triage start with `Request
Postpone`. That is inexact. Of the 284 soft failures triage misses, 111 (39%) start with a
postpone and 66 with `لم يرد اكثر من مرة`. Of the 265 single-attempt misses, 107 (40%) start
with a postpone. The brief is corrected.

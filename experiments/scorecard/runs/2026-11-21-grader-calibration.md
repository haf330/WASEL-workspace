# Grader calibration run, 2026-11-21

Owner: "Yes, run it". The wording grader (`grader.py`, rubric 2026-11-21-v1, Claude Sonnet 5.5 via
Google Vertex) graded the 30 calibration messages. USD 0.2586, 0 errors, 88,689 tokens in and
8,123 out. Grades: `2026-11-21-grader-calibration-grades.json`. Ratings compared against:
`calibration_ratings.csv`, rated by Claude at the owner's request ("grade them yourself based on
our interactions"), except the owner's own three marks (M01 two, M05 one).

**Agreement: 104 of 120 marks (87%).** Kappa is agreement corrected for chance (1 = perfect, 0 = chance).

| Mark | Agree | Both fail | Only grader fails | Only rater fails | Kappa |
| --- | --- | --- | --- | --- | --- |
| Says what it must | 25/30 | 6 | 5 | 0 | 0.60 |
| Clear and polite | 22/30 | 9 | 7 | 1 | 0.48 |
| Right language | 30/30 | 4 | 0 | 0 | 1.00 |
| Nothing invented | 27/30 | 3 | 3 | 0 | 0.62 |

The grader caught every failure the rater marked except one (M21's crowded wording). Its
disagreements are almost all extra failures: it is **stricter** than the rater.

## Where they differ (grader fails, rater passed)

- **Fair catches** (the rater was lenient): M05 double introduction (the owner passed it; Claude
  would fail it); M03 and M28 tack "Please also confirm the order details we sent you." onto the
  question; M12's suggestion is unsound, not only invented; M24's "How did the breakdown affect
  this delivery?" is indirect; M02 states "no taxi was available" as fact for the driver's "couldn't
  find a taxi".
- **Over-strict**: M30, a two-line reminder, failed for not naming the earlier decision and having
  no concrete suggestion (report rules applied to a reminder); M19 and M22 failed on the fixed
  report ending ("What should happen with this order?", "Agreed next step: None"); M22 "refers to
  the recipient in the third person", which it does not; M14 failed for having no "please".
- **Context gaps**: M17 failed because the record detail it quotes is not in the calibration
  context, although the run had it; M03 because the context does not say the merchant contacts
  the customer on 03 112222.

**Correction (owner, same day):** M05 clear and polite is fail (the owner's pass was a mistake).
With it the grader agrees on 105 of 120 marks; clear and polite 23/30.

## Limits of this check

1. **The ratings are Claude's, not the owner's.** This shows the grader agrees with another model
   reading the same rubric, which is a weaker test than agreeing with the owner.
2. **The rubric quotes several of these exact messages as examples** (M03, M07, M09, M12, M13, M15,
   M17, M18, M21, M28 among them), so agreement on those is easier than it would be on new messages.
   Fresh messages from the latest runs would give a fairer test.
3. One run of the grader: its own consistency (grading each message twice) is not yet measured.

## What this means

The grader is usable as an **informational** signal now: it finds every clear failure and leans
strict. It should not gate pass/fail yet: clear and polite agreement is only moderate, and the
check above is against Claude, on messages the rubric already quotes. To make it trustworthy:
tune the rubric for reminders and the fixed report lines, include the record detail in context,
then check it on fresh messages, ideally with a few owner ratings.

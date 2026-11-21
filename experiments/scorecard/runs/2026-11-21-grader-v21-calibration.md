# Grader v2.1 calibration run, 2026-11-21

Owner: "Yes, run it". Rubric v2.1 (`grader_prompt.md`: reason first, then a fault code or `none`
that decides the mark) on the 30 calibration messages. USD 0.3222, 0 errors. Grades:
`2026-11-21-grader-v21-calibration-grades.json`. Ratings: `calibration_ratings.csv` (Claude's,
owner-delegated, with the owner's own marks).

| Mark | v1 | v2 | v2.1 | v2.1 kappa |
| --- | --- | --- | --- | --- |
| Says what it must | 25/30 | 27/30 | 28/30 | 0.79 |
| Clear and polite | 23/30 | 23/30 | 29/30 | 0.93 |
| Right language | 30/30 | 29/30 | 30/30 | 1.00 |
| Nothing invented | 27/30 | 29/30 | 29/30 | 0.78 |
| **All** | **105/120** | **108/120** | **116/120** | |

No verdict contradicts its reason any more, and the over-strict failures are gone (1 extra fail
left, 3 missed). M05's double introduction is now caught (C4) and so is M13's question (S8).

## The 4 differences

- **M09 says what it must (missed):** the report says the phone "was corrected by the merchant",
  which breaks the must-not-say point "the record is already corrected"; the grader read the
  later "WASEL has not changed the order" as covering it. The same message fails `nothing_invented`
  (N2), so the message still fails overall.
- **M07 nothing invented (missed):** the swapped roles ("Please have the parcel ready for the
  driver" to the driver) were judged "who is addressed, not an invented fact". The message still
  fails on the other two marks (S9, C2).
- **M24 says what it must (extra fail, S8):** "How did the breakdown affect this delivery?" asks
  for none of the facts still owed (can they deliver now). A fair reading; the rating was lenient.
- **M21 clear and polite (missed):** the rating failed it for repeating the order number; the
  repeats are code-added lines, which the rubric excludes. The rating was stricter than the rubric.

At message level (all four marks pass or not) the grader and the ratings agree on 29 of 30.

## Limits

The ratings are a model's (owner-delegated), not the owner's own; one grading run, so the grader's
own consistency (grading each message twice) is not measured; 30 messages only.

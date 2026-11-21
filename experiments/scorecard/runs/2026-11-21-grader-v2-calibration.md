# Grader v2 calibration run, 2026-11-21

Owner: "Yes, run it". Rubric v2 (closed checklist, `grader_prompt.md`) on the same 30 calibration
messages. USD 0.2814, 0 errors. Grades: `2026-11-21-grader-v2-calibration-grades.json`. Ratings:
`calibration_ratings.csv` (Claude's, owner-delegated, with the owner's own marks and the M05 fix).

| Mark | v1 agree | v2 agree | v2 kappa |
| --- | --- | --- | --- |
| Says what it must | 25/30 | 27/30 | 0.71 |
| Clear and polite | 23/30 | 23/30 | 0.52 |
| Right language | 30/30 | 29/30 | 0.87 |
| Nothing invented | 27/30 | 29/30 | 0.84 |
| **All** | **105/120** | **108/120** | |

v2 dropped most of v1's over-strict failures (M30 reminder, M19 and M22 fixed lines, M02, M03,
M17, M28).

## The flaw found (fixed offline as v2.1)

In 7 marks the grader's own reason concludes that no fault applies, yet the mark is a fail with a
code, e.g. M25: "C2: … no listed fault applies."; M19: "N1: … No contradiction found, so
correction: this is a pass."; M24: "S8: … borderline, so pass." The schema asked for `passed`
before `reason`, so the model chose the verdict before thinking, and v2's rule that every fail
must start with a code pushed it to attach one. Read by their reasons, those 7 are passes and
agreement would be **115 of 120**.

**v2.1 (offline, tests pass):** each mark is `reason` first, then `fault` (one of that mark's
codes or `none`, enforced by the schema); the mark passes exactly when `fault` is `none`.

## Checklist gaps found (fixed in v2.1)

- **M05 double introduction missed:** the grader treated "Hello, this is WASEL" as a code-added
  line, so "I'm WASEL" was not a second introduction. C4 now counts the details-check greeting.
- **M13 "What prevents you from asking the customer?" passed `says_what_it_must`:** no fault
  covered a question that asks for none of the missing facts. S8 now covers it.

## Remaining differences (judgment calls)

- M14 "what has prevented its next step?" failed C1 (challenges reasons); the rating passed it.
  Arguable either way.
- M21 (order number three times) passes v2: the repeats are code-added lines, so the rating's
  "crowded" fail is not a listed fault. The rating was stricter than the rubric.

Same limits as v1: the ratings are a model's, not the owner's; one grading run.

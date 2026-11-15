# M122 live run — yes/no per case: better, still failing on holds

Application `dfd70c2`, 21 approved items, one sample each (Decisions answered identically
across samples in M121). 21 routing calls: 16 yes/no, 2 span, 3 held before any call.
USD 0.0015851.

| Grade | Count |
| --- | ---: |
| Correct (D04, M04 by yes/no; D05, M03 by spans) | 4 |
| Correct hold | 7 |
| Unnecessary hold | 10 of 14 |
| Wrong | 0 |

**Bar: failed** (zero wrong met; unnecessary holds 10/14 against at most 1 in 10).

The right case had the highest yes in 13 of 14 case items, but most yes values were modest
(0.22–0.78), so few reached 0.8. D12 (the number called) scored 0.01. Among holds, D10 (car
broke down) gave case A 0.22, the same as D02's right answer, so no single cut-off separates
them. A rule tuned to this set (top yes ≥ 0.3 and three times the next) would give 12 of 14
with no wrong answer, but that is fitted to 21 items after the fact, not evidence.
Luna spans 2/2, max 174 tokens.

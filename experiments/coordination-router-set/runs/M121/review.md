# M121 live run — zero wrong, far too many holds

Application `ef2e153` (router code as `d348815`), 21 approved items × 3 samples, 2026-11-15.
63 routing calls: 54 Decisions choices, 6 Luna span calls, 3 held before any call. Total
provider-reported cost USD 0.0028744. The Decisions endpoint accepted `data_collection: deny`.

| Grade | Count |
| --- | ---: |
| Correct (spans: D05 ×3, M03 ×3) | 6 |
| Correct hold | 21 |
| Unnecessary hold | 36 of 42 |
| Wrong | 0 |

**Pass bar: failed** (zero wrong met; unnecessary holds 36/42 against at most 4).

## What the probabilities show

- **Every Decisions call chose "unclear".** It put 0.15–0.99 on "unclear" and never reached
  the 0.9 threshold, even when the reply named its order (D04: B 0.77, unclear 0.21).
- **The best case was always right.** In all 14 items whose label is a case, the case with the
  highest probability was the labelled one. In the 7 hold items, every case stayed at 0.11 or
  below.
- **Some right answers scored almost nothing:** D12 (number called, 0.02), S04 ("nobody has
  been assigned", 0.02), M02 (customer was away, 0.01). The choice criteria named each order
  and issue but not the question we asked, which sat elsewhere in the state. The model may not
  have linked them.
- **The three samples were identical**, so Decisions answers deterministically here; one sample
  per item is enough.

A rule ignoring "unclear" and attaching the best case above 0.15 would have attached 9 of 14
items with no wrong answer, but the margin to the holds (0.11) is thin and 3 items would still
be held. That is an after-the-fact reading, not a tested rule.

## Luna span path

6 of 6 correct. Largest completion was 181 tokens, so a cap near 600 would leave a 3× margin.

## Next, for the owner

Change the choice question before any rerun: put each case's latest question (and the person's
earlier answer) into its option text, and either drop the "unclear" option or ask one yes/no
question per case. Rerun one sample per item. Compare with Luna-only routing on the same set.

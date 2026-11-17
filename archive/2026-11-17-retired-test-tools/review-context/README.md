# Semantic review context size

`measure.py` drives a scripted, invented 10-message order through the application's real
`SingleOrderConversation` (scripted proposals and reviewer, no model calls) and measures the
review request the playground would send, in the old format (per-revision state copies, all
past reviews, intake instructions; prompt from app `afca764`) and the compact one.

```bash
cd WASEL && uv run python ../experiments/review-context/measure.py
```

Result on app `92a2c48`, 2026-11-16 (bytes per review request):

| Merchant messages | Old | Compact |
| ---: | ---: | ---: |
| 6 | 35,042 | 15,581 |
| 7 | 39,316 | 19,206 |
| 8 | 40,076 | 19,613 |
| 9 | 40,639 | 19,803 |
| 10 | 41,152 | 19,944 |

The first review comes when the scripted order is complete (message 6). Scripted states are
smaller than live ones (the live CR-4a order reached 51,867 bytes after three messages), so
these show the ratio, not live sizes. Whether reviewer verdicts stay as good needs a live
old-versus-new comparison with its own go-ahead.

## Outcome, 2026-11-16

Four live runs (`runs/`): the compact request now gets all 12 checks right (run 4), after three
general fixes found by the runs: an unmentioned parcel size is supported, field names limited
in the output schema, evidence only from the merchant's words. USD 0.042 in all.

## Old versus compact comparison — approved, 2026-11-16

`compare.py OUT` builds six labelled reference conversations from
`experiments/stage2-span-grounding/` step by step through the application's Intake (one proposal
per merchant message) and reviews each twice: **clean** (expected: no findings) and
**corrupted** (expected: a finding on the named field), once in the old request format and once
in the compact one. 24 review calls with `--live`. Labels in `cases.json` (DRAFT).

| Case | Field | Corrupted variant |
| --- | --- | --- |
| c09 | phone | phone corrected in m3 is missed (keeps 71 111 111) |
| c11 | currency | currency corrected to LBP in m3 is missed (keeps USD) |
| c12 | phone | main phone corrected in m5 after WASEL asked is missed |
| r11 | phone | phone corrected after the summary is missed |
| c05 | customer name | a name the merchant never wrote (Karim Haddad, not Karim Daher) |
| c04 | customer name | same, Arabizi conversation (Maya Haddad, not Maya Khoury) |

Price corrections (the order code asks the merchant instead), floor (not an editable field) and
negation (the order code already refuses a clipped negation) cannot be built this way.
Offline dry run: average request 31,038 bytes old, 13,528 compact.

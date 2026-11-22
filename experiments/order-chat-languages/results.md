# Live order-chat results

One baseline replay each for nine Lebanese Arabic, nine Arabizi and six English
scripts after all 24 passed offline. GPT-6 Luna read the fixed lines through
the order service with simulated company creation. The baseline recorded six
confirmations across 11 scripted approval turns. Seven cases had zero slips.
All 17 cases with slips and four clean controls were replayed once after the fix.

| Observation | Baseline Arabic | Baseline Arabizi | Baseline English | Follow-up Arabic | Follow-up Arabizi | Follow-up English |
|---|---:|---:|---:|---:|---:|---:|
| Expected summary absent at that turn | 7 | 6 | 2 | 0 | 2 | 0 |
| Wrong reply language | 0 | 11 | 0 | 0 | 7 | 0 |
| Said details were saved before confirmation | 7 | 2 | 0 | 5 | 1 | 0 |
| Announced an official summary without displaying it | 1 | 0 | 1 | 0 | 2 | 0 |
| Address extraction or currency mismatch | 0 | 2 | 0 | 1 | 4 | 0 |
| Address comma changed | 0 | 0 | 0 | 1 | 0 | 0 |
| Acknowledged an unrecorded confirmation | 0 | 0 | 0 | 0 | 1 | 0 |

The baseline semantic audits repeatedly rejected completion because the merchant
had supplied the last required detail without explicitly saying they were done.
One English correction also reset completion and suppressed its revised summary.
The fix shares the approved rule across the collection prompt, proposal form and
reviewer. The two regression tests failed before the fix and passed afterward.
Another 145 focused tests passed. The scripts verify hold behavior while the address
is missing and more details are coming. They do not exercise a hold announced
after all required details are already present.

On the matched 21 cases, missing summaries fell from 15 to 2 and confirmation
records rose from four to eight across nine scripted approval turns. All four
controls stayed clean. At least one case in every language passed cleanly.

- **Arabizi az-5 failed the confirmation bar.** The semantic reviewer treated
  absent optional address clarification as blocking. The chat improvised two
  summary replies and acknowledged confirmation although the database had none.
- **Arabic ar-9 had an exact text difference.** The confirmed address retained
  the street, building and corrected floor. It substituted an Arabic comma for
  an ASCII comma. The exact checker flagged it. Review of the confirmation
  archive classified the punctuation change as a slip. No order was committed
  with the wrong substantive details or without approval in either replay.
- No summary was shown while the address was still missing and no mid-order
  “ok” resulted in confirmation in either replay.

Baseline cost USD 0.071155935. Follow-up cost USD 0.044784960. Total USD
0.115940895 for 268 billed calls with reported costs, within the approved USD
0.15 ceiling. Raw transcripts and databases are under
`scratch/order-chat-languages/`.

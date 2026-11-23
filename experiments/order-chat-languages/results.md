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

## Claims replay — 2026-11-23 (app `dc74cdf`)

One live replay of the 11 cases with the targeted slips (ar-2, ar-3, ar-4, ar-7, ar-8,
az-2, az-3, az-4, az-5, az-7, az-8) and four clean controls (ar-1, az-1, az-9, en-2).
Arabizi replies were checked under OC4: English or Arabic, one language per order.

| Observation | Follow-up (same 15) | Claims replay |
|---|---:|---:|
| Said details were saved before confirmation | 6 | 0 |
| Acknowledged an unrecorded confirmation | 1 | 0 |
| Announced a summary without displaying it | 2 | 0 |
| Reply language switched within an order | 7 | 0 |
| Expected summary absent at that turn | 2 | 1 |
| Currency missing from the draft (out of scope) | 3 | 2 |

The confirmation bar passed. 13 of 15 cases had no slip; all four controls stayed clean.
az-5 now shows its summary and records the confirmation. Code refused the reading's draft
three times (ar-2, ar-3, ar-7, each "saved"); the separate reply call then wrote an
acceptable reply, so the fixed fallback reply was never sent. All nine Arabizi orders kept
one language (English in the seven open orders). Remaining: az-2's reading did not mark the
order finished once the address arrived, so no summary was shown (a completion slip, not a
claim); az-2 and az-3 left currency out of the draft (not in this task).

Cost USD 0.024468480 for 71 calls, no unknown-cost calls, own ledger
`paid-calls-claims.db` capped at USD 0.06. Transcripts are under
`scratch/order-chat-languages/claims/`.

## Completion replay — 2026-11-23 (app `4eb0edb`)

az-2 above showed no summary: the address arrived as the fourth detail, but the reading
said `no_change`. App `4eb0edb` (OC6) asks such a reading once more to apply the completion
rule (`finished` or `continue`); the second answer may change only the intent. One live
replay of az-2, az-7, az-8, ar-2 and ar-7 (details arriving over several turns) and the
controls ar-1, az-1 and en-2: all eight had no slip and the confirmation bar passed.

Evidence that the check ran is indirect: this run predates the trace field
`completion_check`. In the call ledger, az-2's third turn has one extra proposal call whose
prompt grew by the first reading's answer plus the check text, followed by the review and
the summary. No other case shows that pattern, so the model finished the other seven by
itself. Cost USD 0.014879230 for 40 calls (claims ledger total USD 0.039347710 of the
USD 0.06 cap). Transcripts are under `scratch/order-chat-languages/completion/`.

## Currency and address replay — 2026-11-23 (app `a359855`)

Slips left from the replays above: the draft had no currency although the merchant wrote
"dollar" or "دولار" (az-2, az-3, ar-8, az-8; the summary already showed the account default
USD), and the summary showed the Arabizi label "el 3enwen" ("the address") as part of the
address (az-2, az-4 in the follow-up). Code now records the currency written with the cited
price when the reading leaves it out, and drops a plain leading address label (OC7). Owner
decision OC8: this checker treats `،` and `,` in an address as the same, so ar-9's comma
substitution is no longer a slip; `read_results.py` now reads the earlier follow-up's ar-9
as clean.

One live replay of az-2, az-3, az-4, ar-8, az-8 and ar-9 with the controls ar-1, az-1 and
en-2: all nine had no slip and the confirmation bar passed. Every open draft has `USD`; every
shown or confirmed address is the merchant's text without the label. The currency evidence
in each draft is the cited price quote, which is what the code fix records; a reading could
also have proposed it with the same quote, so the run does not prove which one did. ar-9's
confirmed `clarified_address` this time kept the merchant's ASCII comma.

Cost USD 0.014936455 for 42 calls, no unknown-cost calls (claims ledger total USD
0.054284165 of a USD 0.10 cap). Transcripts are under `scratch/order-chat-languages/currency/`.

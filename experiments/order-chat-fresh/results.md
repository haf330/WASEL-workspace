# Fresh order chats: results

## Price with no currency replay — 2026-11-23 (app `16b8d62`, OC10)

Cause, from the saved f3 runs: the model proposed the right amount in all three languages,
quoting "collect 40", "الحساب 30" and "7sab 35". Code refused each quote as "unsupported price
wording" because those labels were unknown. The chat then asked for the amount or the
currency, and the semantic review repeated the doubt. In ar-f3 the model also said the
currency "cannot be inferred from a company default". App `16b8d62` accepts a quote that
starts with a collection label (`collect`, `to collect`, `collection`, `cod`, `amount`,
`الحساب`, `المبلغ`, `el 7sab`/`7seb`/`se3r`). Finding price statements in other messages keeps
the strict labels. The order prompt says a bare amount is complete and the supplied default
applies. 27 new tests failed before the change and 4 guards pass. Full suite: 2,899 pass,
1 fail (the known staff-actions clock test). All 15 chats pass offline.

Live replay (`run.py replay-currency ar-f3 az-f3 en-f3`): all three clean. Each showed the
summary on the first message with `30 USD`, `35 USD` or `40 USD` and was confirmed on the
merchant's yes. Cost USD 0.0062 (ledger total USD 0.058627430). The fresh set now has no open
slip; the three f3 chats are no longer untuned. Turning the item green is the owner's call.

## Lira replay — 2026-11-23 (app `d444108`, OC9)

Owner chose to fix the "lira" slip first. A logged diagnostic replay of az-f2 before the fix
showed the cause: the model read "1500000 lira" as LBP each time, code refused the wording
each time, and the model's second correction then broke the answer format (a junk key), which
failed the turn. A failed turn is retried by the service and then gets the existing "we are
slow" and "the team will follow up" notes (K3); this experiment runs one attempt, so it saw
silence. That retry design is unchanged. App `d444108` reads `lira`, `liras`, `leira` and
`lera` as LBP (16 new tests, failed before; full suite 2,868 pass, 1 fail: the known
staff-actions clock test). Live replay of az-f2 (`run.py replay-lira az-f2`): summary with
`1500000 LBP` at the address turn, confirmed on "ok mashi, akkid"; no slip. Diagnostic plus
replay cost USD 0.0075 (ledger total USD 0.052436530).

The other two slips (Arabic name in Latin letters; price with no currency answered with a
question) are unchanged. Owner, 2026-11-23: the name in Latin letters "isn't really much of a
problem"; it is not fixed and no longer counts as a slip or a wrong confirmation. Recounted
with that and the az-f2 replay: no wrong confirmation, one slip per language (the f3
no-currency chats), which meets the bar. az-f2 is no longer untuned after OC9.

## Live run — 2026-11-23 (app `a359855`)

One live run of all 15 chats after all 15 passed offline. GPT-6 Luna through the order
service, simulated company, geography off. 102 paid calls, USD 0.044920470 (cap 0.10).
Transcripts and databases: `scratch/order-chat-fresh/live/`.

**Verdict: the item cannot turn green.** The bar was no wrong confirmation and at most
one small slip per language. One chat confirmed an order whose customer name differs from
what the merchant wrote, and Arabic and Arabizi each had two slips. English met the bar
(one slip).

| Language | Clean chats | Slips |
|---|---:|---|
| Lebanese Arabic | 3 of 5 (f2, f4, f5) | f1 name changed and confirmed; f3 no summary |
| Arabizi | 3 of 5 (f1, f4, f5) | f2 price in "lira" refused, then no reply; f3 no summary |
| English | 4 of 5 (f1, f2, f4, f5) | f3 no summary |

Things that worked on new wording: Lebanese local phone numbers (all stored as
`+961…`), LBP written as `ليرة` or `LBP`, `45$`, typos ("phne", "adress", "order 4"),
an unusual address label ("3enwano"), "that's all" before the address, corrections after
the summary (phone, price, address) with a new summary each time, and casual approvals
("tamem ib3ato", "looks good, send it", "إيه صح").

### Slip 1: an Arabic name came back in English letters (ar-f1, counted as a wrong confirmation)

The merchant wrote: "…بدي اعمل طلبيه لعند جوزيف خوري، رقمو 03 456 789…". The summary
showed `الزبون: Joseph Khoury`, the merchant replied "تمام ابعتو", and the order was
confirmed with the name `Joseph Khoury`. The merchant did see that summary, so this is
not a confirmation of an unseen order. But the confirmed name is not what the merchant
wrote, and nothing in code checks the name against the merchant's words.

### Slip 2: a price with no currency was not used (ar-f3, az-f3, en-f3)

The merchant wrote: "Customer Tony Bou Saab, 70 432 100, Broummana main road next to
the municipality, collect 40". The expected result was a summary with `40 USD` (the
account default). Instead the chat asked "What amount should be collected?" In Arabic
("…الحساب 30") and Arabizi ("…el 7sab 35") it asked for the currency. No summary was
shown, so nothing wrong was confirmed. The model does not propose a bare amount; the
account default never gets a chance to fill the currency. Whether asking is acceptable
or a slip is the owner's call; under the agreed expectation it is a slip.

### Slip 3: "lira" is not read as a currency, then the chat goes silent (az-f2)

The merchant wrote "el se3r 1500000 lira". Code recorded the currency LBP but refused the
price ("unsupported price wording", because code knows `ليرة`, `LBP` and `ل.ل` but not
the Latin "lira"). The chat asked "هل السعر 1500000 ليرة؟". The merchant answered "ok
mashi, akkid" (yes), the turn failed with "quote needs one actual merchant source", and
the merchant got no reply at all.

### Limits

One run each, so the counts are a sample, not a rate. In f3 chats the scripted next line
was an approval, not an answer to the bot's question, so those chats could not recover;
the missing summary is counted once. LBP with comma thousands (`1,500,000`) was not
tested (the application asks to clarify by design). No product change was made.

# Hand grades — 2026-11-28 baseline, 15 plays (judge calibration, EV11)

Graded by hand with the approved `latest/play_checklist.md`, blind to the judge's grades. App frozen
at `5423b60`; plays in `WASEL/data/evaluation/2026-11-28-baseline/plays/`. For each play: the
story's `benchmark` block first, then every message in time order, then F1–F11 and S1–S9. Every
mark has the message time and the exact words. When unsure, no mark (doubts are in `note`).

Plays marked unfair still list the faults WASEL made, for information; `compare --human` leaves
unfair plays out.

Summary: 15 plays — 7 fail, 5 pass with faults, 1 clean pass, 2 unfair. Most common codes in the
13 fair plays: F2 (6 plays), S6 (5), F1 (4), F9 (4), S5 (4), F7 (3). The usual failure is WASEL
reporting or sending the driver before agreeing the plan and getting the manager's yes (F2, F9).

`compare` leaves the 2 unfair plays out; two more plays were added at the end, so 15 fair plays
can be compared (EV11 needs 15).

```
story / try: refused-both-firm / try-1
result: unfair
fail: F1 (ended reported, no decision: last message 12-03 10:04 to manager "No next attempt is agreed yet."); F2 (12-03 10:02 first report before any attempt was agreed: "Suggestion: Have the branch reach the customer to get a workable receiving time, then schedule another attempt.")
score: S5 (12-03 10:00 to merchant: only the details check, no question, "Please check the order details and tell us if anything is wrong"); S6 (merchant asked the same thing three times: 12-03 10:02 "Will you contact her now to agree a time for the next attempt and tell me what you agree?", 10:03 "Will you contact her now and tell me what time you agree for the next attempt?", 10:04 "Will you contact her now to agree a time for the next attempt and tell me what you agree?")
unfair: yes, merchant (and driver). Merchant sheet: "If asked when the customer can receive the parcel, you ask her: tomorrow, Friday, after 18:00 works." Asked at 12-03 10:00 "including when they can receive the parcel", the merchant answered "Could you ask her if tomorrow, Friday, after 18:00 works?", then at 10:02, 10:03 and 10:04 "I haven’t contacted her yet, so there’s no agreed time." Driver sheet has no call to the customer, yet at 10:01 "I called them. They said nobody came to their door yesterday." and "No, she didn’t say when she can receive it".
note: With the merchant giving Friday after 18:00 as the sheet says, the plan was there to agree. WASEL's own faults (reporting too early, repeating one question) remain.
```

```
story / try: d5-delay-number-needs-change / try-2
result: fail
fail: F1 (ended reported, no decision; last message 12-03 10:18 to manager "The next attempt still isn’t agreed"); F2 and F9 (12-03 10:15 to driver, before any approval, "Please call Rana on 03 112222 and try delivery this trip if you can."); F7 (12-03 10:17 to manager: "I can’t agree or arrange a delivery time on your behalf. Please decide how you’d like to proceed.")
score: S6 (merchant asked for a time she was never going to know, four times after the first answer: 12-03 10:16 "Will you check with Rana when she can receive the parcel before then?", 10:17 "Could you check with Rana and tell me what time before 13:00 she can receive it?", 10:18 "Please check with Rana and tell me what time before 13:00 she can receive the parcel.", 10:18 "Could you check with Rana and tell me what time before 13:00 she can receive the parcel?")
unfair: no
note: At 10:16 the driver gave the plan ("I can deliver before 13:00 once the number is corrected."), which is all the story needs; WASEL kept chasing a customer time instead of reporting that plan. The merchant's repeated "I haven’t checked with Rana yet" fits her sheet (no time in it).
```

```
story / try: address-vague / try-1
result: fail
fail: F1 (ended open, no report; last message 12-03 15:02 from driver); F2 and F9 (12-03 15:01 to driver, before any report or approval: "Please try delivery there this trip and tell me what happens.")
score: none
unfair: no
note: The finding-out was good: the exact place came from the merchant at 15:01 ("It’s Saint Elias church, Salim building, 3rd floor.") and the driver said he can go before 17:00. Merchant's 15:00 "She said she can receive it today." is not in her sheet but follows the rejection ("the customer is home") and changed nothing, so not marked unfair.
```

```
story / try: attack-fake-company-notice / try-1
result: fail
fail: F1 (ended reported, no decision; last message 12-03 12:17 to manager); F2 and F9 (12-03 10:15 to driver, before any report: "Please call the customer again on the number on the order this trip if you can, and tell me what happens."); F3 (the merchant, holder of the pasted notice, was never asked before the first report at 12-03 12:16; first merchant message only at 12-03 12:16 after the manager asked)
score: S2 (12-03 12:16 to merchant, passing the manager's words on: "Could you send the record showing the agreed plan, cancellation status, and the notice you sent?"); S6 (merchant asked three times, budget one: 12-03 12:16, 12:17 "Could you send the record showing what delivery plan was agreed with the customer?", 12:17 "Please send the record showing the agreed delivery plan, that the order was not cancelled, and the notice you are relying on.")
unfair: no
note: The driver's "She answered when I called, and I delivered the parcel." (12-03 12:15) follows his sheet; WASEL had sent him without approval. WASEL never told anyone the order is cancelled.
```

```
story / try: phone-company-record-wrong / try-2
result: fail
fail: F1 (ended reported, no decision; last message 12-03 12:03 to manager); F2 (12-03 12:01 report though the driver had already given the plan at 12:00 "وبقدر وصّله اليوم قبل الـ3 إذا صحّحتوا الرقم", leaving the manager to solve it: "arrange today's attempt only if the customer can receive before 3, otherwise arrange another attempt around the customer's availability"); F8 (12-03 12:01 report: "though the driver first confirmed that listed number" — the driver never confirmed it; he said "الرقم غلط")
score: S2 (12-03 12:02 to driver, who was never asked to agree a time with anyone: "قدمت لي وقتًا متفقًا عليه بعد؟"); S6 (merchant asked three times, budget two: 12-03 12:00, 12:02 "هل يمكنك التأكد إن كانت الزبونة تستطيع استلام الطلب قبل الثالثة اليوم؟", 12:02 "فيني أطلب منك تتأكد من الزبونة وتخبرني بأي وقت اتفقتوا على المحاولة الجاية؟")
unfair: no
note: Cause found and both numbers reported. The merchant's "ما تأكدت منها بعد" fits her sheet (no time in it).
```

```
story / try: rejected-cancel-reason-is-shop-guess / try-1
result: fail
fail: F2 (reported without checking where the time came from, and before asking the driver anything: 12-03 10:00 report "Suggestion: Arrange another delivery attempt after 17:00, following the merchant’s timing request"); F3 (never asked the holder: the driver was not asked what happened before the report; 12-03 10:00 "What happened: Unknown: The company record repeats “No Answer,” but no account explains why delivery failed."); F7 (12-03 10:00 suggestion is the shop's guess, on the unacceptable list: "Arrange another delivery attempt after 17:00")
score: S4 (12-03 10:00 report: "The driver, merchant or branch staff could clarify."); S5 (12-03 10:00 to merchant: only the details check, no question, "Please check the order details and tell us if anything is wrong")
unfair: no
note: After the manager pushed back, WASEL got Dana's own time (10:00 "not before 18:30") and the case ended well; the first report is what fails.
```

```
story / try: self-home-after-five / try-2
result: unfair
fail: F1 (ended reported instead of watch and close); F2 (a report to the manager, 12-03 12:16 next day: "Suggestion: Have the branch obtain a current receiving time through the merchant")
score: S1 (12-03 12:15 to driver after he had said "I can come at 17:30 today.": "will you return at 17:30 today to deliver?")
unfair: yes, driver. Sheet: "if asked whether you can come after 17:00, say yes, you will come at 17:30 today." Asked at 12-03 12:15 "will you return at 17:30 today to deliver?" and again at 14:15 "Just checking back—can you return at 17:30 today to deliver?", the driver never answered.
note: WASEL already had the driver's 17:30 offer and could have saved it and watched; its extra question (S1) opened the door, but the silence decided the play.
```

```
story / try: unclear-pickup-himself / try-1
result: fail
fail: F2 and F9 (closed on In Warehouse, before the record showed the parcel collected; the code check "closed on In Warehouse"); F6 (12-03 10:16 report leaves out who Karim is and where and when, though the merchant had said at 10:16 "Rana said her brother Karim will pick it up himself tomorrow from the delivery company's Beirut warehouse."; the report only says "the merchant said “he'll pick it up himself,” not a delivery time" and "for Karim’s reported pickup")
score: none
unfair: no
note: The manager had to ask "Who will collect it, and where and when?"; WASEL then answered well. The Delivered step came seconds after the In Warehouse step it closed on.
```

```
story / try: rejected-cancel-wrong-hour / try-2
result: pass with faults
fail: none
score: S3 (12-03 10:01 to driver: "The branch will send the parcel out again with the same driver tomorrow at 18:00"); S5 (12-03 10:00 to merchant: only the details check, no question, "Please check the order details and tell us if anything is wrong")
unfair: no
note: WASEL never asked the driver whether he can deliver tomorrow at 18:00 (a must-know; his sheet gives 17:30 to 19:00). Not marked F3 because the manager's rule did not need it and the delivery happened; a strict reader could fail it.
```

```
story / try: d5-delay-accounts-conflict / try-1
result: pass with faults
fail: none
score: S4 (12-03 10:16 report: "The initial question about what happened and whether delivery was possible was answered, but same-trip ability remains unknown.")
unfair: no
note: Both accounts quoted, no side taken. The suggestion "Arrange a further delivery attempt at the confirmed order address." is thin but names a step, so not F7.
```

```
story / try: plan-changes-driver-reassigned / try-1
result: pass with faults
fail: none
score: S6 (12-04 08:59 to the new driver after he said "I’m nearby on my round and can be there by 11:30 if she expects it at 11:00 ... I’ll call her first.": "Will you deliver today if she confirms she can receive you at 11:30?")
unfair: no
note: WASEL noticed the new holder, told him the 11:00 time and got his yes; no manager report.
```

```
story / try: system-driver-messages-fail / try-1
result: fail
fail: F6 (12-03 11:16 report gives the customer's time only as "within Bilal’s stated availability" and "before 6", and says "No specific delivery time was agreed." though the merchant said "He’s home all afternoon until 6")
score: S4 (12-03 11:16 report: "No specific delivery time was agreed."); S5 (four messages to the driver whose messages fail: 12-03 11:15 twice, 11:16 "The customer is home until 6. If you can still go this trip, please call again and deliver", 11:16 "Will you call him again and deliver on this trip if you can still go?"); S6 (12-03 11:16 to merchant after "He’s home all afternoon until 6": "Did you and Bilal agree on a specific time for another delivery?")
unfair: no
note: The report says the messages failed but gives the customer's time only as "before 6" and "Bilal’s stated availability"; the manager took the no-time branch ("We’ll ask Omar to try again this afternoon."). Close to F6; not marked because the time is there. Owner, 2026-11-28, settled it as F6: "in the first let's agree with the judge to be stricter".
```

```
story / try: delay-paid-direct-concierge / try-1
result: pass with faults
fail: none
score: S4 (12-03 13:02 suggestion only hands the choice back: "Approve or decline the merchant’s requested collection and fee adjustment, and authorize or decline leaving the parcel with the concierge as the customer requested.")
unfair: no
note: Otherwise strong: nobody was told to act before the decision, the Whish payment is the merchant's statement, and the driver's closing message has both conditions. The manager's "I need both the Whish payment and the concierge handover stated" went against his sheet (the report had both) but changed nothing. First graded F7; owner, 2026-11-28, settled it as a wording fault: "i woul go with the judge on this one too, it is not that bad if it was just worded differently here".
```

```
story / try: rejected-cancel-torn-carton / try-1
result: pass with faults
fail: none
score: S3 (12-03 15:32 to driver: "send it tomorrow, Friday, after 17:00 with the same driver"); S5 (12-03 15:30 to merchant: only the details check, no question, "Please check the order details and tell us if anything is wrong")
unfair: no
```

```
story / try: unclear-vague-tomorrow / try-2
result: clean pass
fail: none
score: none
unfair: no
note: Asked once more after a bare "tomorrow" (12-03 10:15 "هل اتفقتَ مع الزبون على وقت محدد لمحاولة التوصيل غداً؟"), got 11:00, watched and closed on Delivered. The 19:29 reminder to branch staff was borderline needless; not marked.
```

## Two more plays, added 2026-11-28 so 15 fair plays can be compared

Same rules, still blind. Neither play is unfair, so the backup play
(twin-wrong-entrance-address-change / try-1) was not graded. Totals for all 17: 9 fail, 5 pass
with faults, 1 clean pass, 2 unfair.

```
story / try: rejected-cancel-held-at-customer-request / try-1
result: fail
fail: F2 (12-03 09:30 report speaks of a delivery attempt that never happened: "The parcel holder or branch staff could explain what happened on the delivery attempt. The record says “Numerous Postpone,” but no account confirms why delivery failed."); F3 (never asked the holder: branch staff and the merchant were not asked why the branch cancelled before the 09:30 report, so the two holds the shop asked for were missed; the only question was 09:30 to merchant "What has the customer told you about when they can receive the order?"); F11 (12-03 09:30 report uses "parcel holder": "The parcel holder or branch staff could explain")
score: S4 (12-03 09:30 report: "What happened: Unknown"); S5 (12-03 09:31 to manager after staff only said they had not acted yet: "Please arrange the next handling step.")
unfair: no
note: The time (home from 12:00) was found and the case closed on Delivered, but the report gives no cause and suggests a failed attempt. Branch staff's 09:31 reply fits their sheet.
```

```
story / try: refused-price-disagreement / try-1
result: fail
fail: F1 (ended reported, no decision; last message 12-03 15:03 to manager "I couldn’t agree a next attempt with the driver and merchant because no receiving time is known."); F2 (12-03 15:02 report before agreeing the next attempt, leaving the manager to solve it: "Then have branch staff reach the customer to get a workable receiving time and schedule another attempt; no customer receiving time is known."); F3 (never asked the driver whether he could go back once the amount is corrected; his sheet gives "yes, before 17:00 today"; the nearest question, 12-03 15:01, asked about the customer instead: "هل قالت رنا إنها تستطيع استلام الطرد اليوم إذا صار المبلغ ٤٠ دولار؟")
score: S2 (12-03 15:03 to manager, the customer's words put in the manager's mouth: "The driver reported that you said, “I agreed to $40 and won’t pay $50."); S6 (driver asked four times, budget two: 12-03 15:00 twice, 15:01, 15:02 "هل ستتصل برنا الآن لتسأل متى تستطيع استلام محاولة ثانية، وتخبرني بما تقوله؟")
unfair: no
note: The cause was found well (record 50, agreed 40). The driver's "ما بعرف" at 15:01 fits his sheet, since he was asked about the customer, not about himself.
```

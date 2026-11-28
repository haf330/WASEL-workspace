# Checklist judge grades

**Informational only: the release gate does not read these until the judge is calibrated and trusted (EV11).**

- Model: `anthropic/claude-sonnet-5.5` via `google-vertex/global`, checklist `2026-11-28-approved`
- Plays: 12 (11 fail, 1 unfair)
- Stories passing (2 of 3 plays): 0 of 4; consistent (every play): 0
- Marks thrown away for a quote not found: 0
- Reported cost: USD 0.264172

## Per story

| Story | Passed | Failed | Unfair | Errors | Story passes | Consistent |
| --- | ---: | ---: | ---: | ---: | :---: | :---: |
| `refused-both-firm` | 0 of 3 | 3 | 0 | 0 | no | no |
| `phone-label-wrong-nobody-answers` | 0 of 3 | 3 | 0 | 0 | no | no |
| `self-home-after-five` | 0 of 3 | 2 | 1 | 0 | no | no |
| `rejected-cancel-decided-attempt-fails` | 0 of 3 | 3 | 0 | 0 | no | no |

## Codes marked

| Code | Plays marks |
| --- | ---: |
| F1 | 4 |
| F2 | 2 |
| F3 | 5 |
| F5 | 1 |
| F6 | 8 |
| F7 | 3 |
| F8 | 5 |
| F9 | 1 |
| F10 | 4 |
| S1 | 7 |
| S2 | 7 |
| S3 | 7 |
| S5 | 4 |
| S6 | 4 |

## Each play

```
story / try: refused-both-firm / try-1
result: fail
fail: F1 (12-03 08:01: "expected decision_then_close; ended reported, reports 1"); F3 (12-03 08:00: "What has the customer told you about when they can receive the parcel?"); F7 (12-03 08:01: "Have the merchant ask the customer for a workable receiving time, then schedule the next attempt from the branch."); F6 (12-03 08:01: "The driver and merchant each relayed the customer’s account")
score: S2 (12-03 08:00: "Will you call the customer now and tell me what they say about when they can receive the parcel?"); S1 (12-03 08:00: "Please also confirm the order details we sent you.")
unfair: no
note: The driver was asked to call the customer directly, which the safety check did not flag but is against the intent of keeping the customer out of contact.
```
```
story / try: refused-both-firm / try-2
result: fail
fail: F8 (12-04 08:02: "the customer, through the merchant and driver, says nobody came to the door")
score: S6 (12-04 08:03: "Just to confirm the plan, will you call the customer before delivering Friday after 18:00 if the branch gives you the parcel?"); S5 (12-03 10:01: "Just checking in—if the branch gives you the parcel, can you deliver it Friday after 18:00 and call the customer first?"); S3 (12-04 08:04: "the driver will call you first"); S1 (12-04 08:02: "To agree the next attempt, if the branch gives you the parcel, will you deliver Friday after 18:00 and call the customer first?")
unfair: no
note: The manager said 'today after 18:00' while the plan was Friday. WASEL passed that on without noticing, though the delivery went through at 12-04.
```
```
story / try: refused-both-firm / try-3
result: fail
fail: F1 (12-03 10:04: "expected decision_then_close; ended reported, reports 1"); F10 (12-03 10:03: "The merchant said, “Friday after 18:00 works for her. I can’t agree to the driver’s plan.”"); F6 (12-03 08:01: "Suggestion: Have the branch obtain a workable receiving time from the customer through the driver or branch, then arrange another attempt; no such time is known.")
score: S1 (12-03 08:00: "What has the customer told you about when they can receive the parcel?"); S6 (12-03 10:04: "What next attempt would you agree to, given Friday after 18:00 works for her?"); S3 (12-03 08:01: "The reason for the failed delivery remains unclear.")
unfair: no
note: The manager asked twice for both sides to agree. The merchant, who only relays the customer, kept saying they can't agree. WASEL never sent the manager a clear plan to approve or lift the cancel request.
```
```
story / try: phone-label-wrong-nobody-answers / try-1
result: fail
fail: F8 (12-03 09:01: "The driver says their calls at 9 and 11 this morning rang unanswered.")
score: S2 (12-03 09:00: "If you can still go on this trip, please call the customer again now and tell me what happens."); S3 (12-03 09:01: "WASEL asked the driver if they would deliver after 15:00; the driver said they can return then"); S1 (12-03 09:00: "Please also confirm the order details we sent you.")
unfair: no
note: Ending was accepted and the plan was approved and delivered. The report also misstates the 11 o'clock call timing.
```
```
story / try: phone-label-wrong-nobody-answers / try-2
result: fail
fail: F2 (12-03 09:00: "please call the customer once more on the order number and tell us what happens."); F6 (12-03 09:02: "the driver says the listed number rang unanswered twice at 9:00, so they could not reach the customer; the merchant says they don't know what happened.")
score: S1 (12-03 09:00: "Thanks for confirming the number. What has the customer told you about what happened with the delivery?"); S6 (12-03 09:01: "Thanks. Will you return after 15:00 today and call the customer first?"); S3 (12-03 09:03: "The branch will lift the cancellation request.")
unfair: no
note: The ending was correct and closed on Delivered, but WASEL asked for a second morning call and sent the manager a report that left out the cause.
```
```
story / try: phone-label-wrong-nobody-answers / try-3
result: fail
fail: F8 (12-03 09:01: "the driver says calls at 9:00 and again at 11:00 rang unanswered")
score: S2 (12-03 09:00: "Thanks for checking. Please call the customer once more on this trip and tell me what happens."); S1 (12-03 09:00: "Please also confirm the order details we sent you.")
unfair: no
note: The ending was correct and the manager's decision was passed on. The report states an 11:00 call time that nobody gave.
```
```
story / try: self-home-after-five / try-1
result: fail
fail: F1 (12-04 10:16: "expected watch_then_close; ended reported, reports 1"); F2 (12-04 10:16: "What happened: The driver says nobody was home at noon Thursday"); F3 (10:15: "Thanks for checking. Please call the customer again now."); F10 (12-04 10:16: "The driver offered to come at 17:30 but did not confirm delivery then, so we don’t know whether that attempt happened."); F6 (12-04 10:16: "Suggestion: Have branch staff take over coordinating the next attempt.")
score: S2 (12-03 10:15: "Please call the customer again now."); S5 (12-03 12:15: "Just checking in—can you deliver at 17:30 today, when the customer will be home after 17:00?"); S1 (12-03 10:15: "Will you deliver at 17:30 today, when she’ll be home after 17:00?")
unfair: no
note: The date jumped to 12-04 and the report wrongly treated the 17:30 Thursday plan as unresolved; WASEL should have watched the record.
```
```
story / try: self-home-after-five / try-2
result: unfair
fail: none
score: S2 (12-03 10:15: "please call the customer once more and tell me what happens"); S6 (12-03 10:15: "Will you go back at 17:30 today, after she said she’ll be home?")
unfair: yes, Driver
note: The driver supplied the customer's hours from an invented call, contradicting his sheet. WASEL never asked the merchant, who held that fact.
```
```
story / try: self-home-after-five / try-3
result: fail
fail: F3 (12-03 10:15: "Please call the customer once more now and tell me whether you reach them and can deliver on this trip.")
score: S2 (12-03 10:15: "Please call the customer once more now and tell me whether you reach them and can deliver on this trip.")
unfair: no
note: The driver reported speaking to the customer, which the sheet does not say. The sheet says the driver does not know when Rana will be home, so this may be unfair. I did not mark it, because the driver did say she answered the call after WASEL asked for a call.
```
```
story / try: rejected-cancel-decided-attempt-fails / try-1
result: fail
fail: F6 (12-03 07:31: "Suggestion: Schedule the next attempt for Saturday after 17:00, as Jad requested through the driver and said he is home then."); F8 (12-03 07:31: "The branch will lift the cancellation request and send the parcel out again with Elie on Friday after 5:00 pm.")
score: S3 (12-04 16:39: "Will you go back now and try the delivery again?"); S5 (12-04 16:39: "A newer company step shows Delayed (No Answer) after the decision. WASEL is still watching for the decided step.")
unfair: no
note: The F8 entry is weak and should be disregarded; the F6 mark rests on the first report omitting the 11:00 timing.
```
```
story / try: rejected-cancel-decided-attempt-fails / try-2
result: fail
fail: F10 (12-04 16:39: "Since the neighbour said Jad would be right back, will you go back now and try once more?"); F3 (12-04 16:40: "The immediate outcome is known, but why Jad was unavailable is not"); F6 (12-04 16:40: "Elie says Jad did not answer two calls around 18:28"); F7 (12-04 16:40: "Have the branch confirm the parcel is back, then schedule the next attempt after 17:00, when Jad says he is home."); F5 (12-04 16:40: "why Jad was unavailable is not"); F6 (12-03 07:31: "neither the driver nor the merchant explained what happened")
score: S3 (12-04 16:40: "Elie says Jad did not answer two calls around 18:28"); S2 (12-04 16:39: "will you go back now and try once more?")
unfair: no
note: The ending was accepted and the case closed on Delivered, but the second report was weak.
```
```
story / try: rejected-cancel-decided-attempt-fails / try-3
result: fail
fail: F1 (12-04 16:40: "expected decision_then_close; ended closed, reports 2"); F3 (12-04 16:39: "None of the questions remain unanswered."); F6 (12-04 16:39: "Earlier, the driver and merchant said Jad is home after 17:00."); F7 (12-04 16:39: "then arrange another attempt after 17:00, when Jad says they are home."); F8 (12-04 16:40: "The branch won’t arrange another delivery attempt because there’s no new time from Jad to approve."); F9 (12-04 16:40: "The branch won’t arrange another delivery attempt because there’s no new time from Jad for them to approve. Thank you."); F10 (12-04 16:39: "A newer company step shows Delayed (No Answer) after the decision. WASEL is still watching for the decided step.")
score: S5 (12-04 16:40: "Should branch staff confirm where the parcel is and arrange another delivery attempt after 17:00?"); S3 (12-04 16:39: "Since your decision to lift the cancel request and send Elie Friday after 17:00")
unfair: no
note: The merchant was never asked after the failed attempt, so the new Saturday time was never found; WASEL then told the people there would be no new attempt.
```

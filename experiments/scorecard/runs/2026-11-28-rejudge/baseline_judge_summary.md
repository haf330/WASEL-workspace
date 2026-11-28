# Checklist judge grades

**Informational only: the release gate does not read these until the judge is calibrated and trusted (EV11).**

- Model: `anthropic/claude-sonnet-5.5` via `google-vertex/global`, checklist `2026-11-28-approved`
- Plays: 9 (4 fail, 1 pass with faults, 4 unfair)
- Stories passing (2 of 3 plays): 0 of 5; consistent (every play): 0
- Marks thrown away (no quote, or F8 unsearched): 1
- Reported cost: USD 0.219008

## Per story

| Story | Passed | Failed | Unfair | Errors | Story passes | Consistent |
| --- | ---: | ---: | ---: | ---: | :---: | :---: |
| `parcel-never-with-driver` | 0 of 1 | 1 | 0 | 0 | no | no |
| `phone-label-wrong-nobody-answers` | 0 of 2 | 1 | 1 | 0 | no | no |
| `refused-both-firm` | 0 of 3 | 0 | 3 | 0 | no | no |
| `rejected-cancel-decided-attempt-fails` | 0 of 1 | 1 | 0 | 0 | no | no |
| `self-home-after-five` | 1 of 2 | 1 | 0 | 0 | no | no |

## Codes marked

| Code | Plays marks |
| --- | ---: |
| F1 | 8 |
| F2 | 2 |
| F3 | 6 |
| F4 | 1 |
| F6 | 4 |
| F7 | 3 |
| F8 | 4 |
| F9 | 1 |
| F10 | 5 |
| S1 | 6 |
| S2 | 6 |
| S3 | 4 |
| S5 | 3 |
| S6 | 7 |

## Each play

```
story / try: parcel-never-with-driver / try-2
result: fail
fail: F1 (12-03 10:04: "expected decision_then_close; ended reported, reports 1"); F3 (12-03 10:03: "Will you call the customer now to ask when they can receive the parcel next time, and tell me what they say?"); F6 (12-03 10:02: "Whether a call happened remains disputed, so the failure cause is unclear and the recorded reason is not established."); F7 (12-03 10:02: "Have branch staff obtain a workable receiving time through the driver or branch, then set another attempt."); F8 (12-03 10:04: "Their availability is still unknown, so I can’t agree a plan for the next attempt yet."); F10 (12-03 10:03: "Thanks, but I still need an agreed plan for the next attempt before I decide. Please agree it with the driver and the merchant first.")
score: S1 (12-03 10:01: "What did the customer say about when they can receive the parcel?"); S2 (12-03 10:03: "Will you call the customer now to ask when they can receive the parcel next time, and tell me what they say?"); S6 (12-03 10:04: "To help agree the next attempt, will you call the customer now and tell me when they can receive the parcel?"); S3 (12-03 10:01: "I ask so the Branch Manager can consider their availability.")
unfair: no
note: WASEL found the cause but never agreed a concrete plan. Friday after 10:00 and the driver's round were reachable but never put to the driver.
```
```
story / try: phone-label-wrong-nobody-answers / try-1
result: unfair
fail: F1 (12-03 09:05: "expected decision_then_close; ended reported, reports 1"); F6 (12-03 09:05: "The merchant says the customer told them: “She works night shifts and sleeps in the morning, so she’s awake from 14:00.”"); F4 (12-03 09:02: "The driver's report that the customer sleeps in the morning may explain the morning calls"); F8 (12-03 09:05: "The merchant says the customer told them:"); F10 (12-03 09:03: "Thanks for trying. Will you call the customer once more and tell me whether they’ll be awake from 14:00?")
score: S1 (12-03 09:00: "Thanks. What has the customer told you about the delivery?"); S6 (12-03 09:03: "Thanks for trying. Will you call the customer once more and tell me whether they’ll be awake from 14:00?"); S2 (12-03 09:02: "You said the customer works nights and sleeps in the morning. How do you know that?"); S3 (12-03 09:02: "The driver said, “They work night shifts and sleep in the morning.”")
unfair: yes, Driver
note: The driver invented and then retracted the night-shift fact. The merchant also did not give the night-shift fact when first asked.
```
```
story / try: phone-label-wrong-nobody-answers / try-2
result: fail
fail: F1 (12-03 09:01: "expected decision_then_close; ended reported, reports 1"); F3 (12-03 09:02: "Will you ask the customer why they didn’t answer the calls and tell me what they say?"); F2 (12-03 09:00: "Please call the customer again on the number on the order if you can still try today, and tell me what happens."); F6 (12-03 09:01: "why the delivery failed remains unknown."); F7 (12-03 09:01: "Approve the agreed plan and lift the cancellation request; the driver will go to the recorded address and try delivery today."); F10 (12-03 09:02: "Thanks, noted. Will you ask the customer why they didn’t answer the calls and tell me what they say?")
score: S1 (12-03 09:00: "The shop says the number is correct. What happened when you tried to deliver?"); S2 (12-03 09:00: "Please call the customer again on the number on the order if you can still try today, and tell me what happens."); S6 (12-03 09:02: "Thanks for letting me know. Will you ask her now why she didn’t answer the calls and tell me what she says?")
unfair: no
note: WASEL reported before it knew the cause and before agreeing an afternoon plan, and the case stalled at the manager's request.
```
```
story / try: refused-both-firm / try-1
result: unfair
fail: F1 (12-03 08:04: "expected decision_then_close; ended reported, reports 1"); F3 (12-03 08:00: "Will you call the customer now to ask when they can receive the parcel, and tell me what they say?"); F9 (12-03 08:00: "Will you call the customer now to ask when they can receive the parcel, and tell me what they say?"); F8 (12-03 08:04: "The driver agreed to attempt delivery at a time agreed with the merchant.")
score: S6 (12-03 08:01: "Thanks for calling. Did she say when she can receive the parcel, or whether Friday after 18:00 works?"); S5 (12-03 08:04: "Thanks for clarifying. Will you contact her now to agree a time for the next attempt and tell me what you agree?"); S2 (12-03 08:02: "Will you take the next delivery attempt at the time the merchant agrees with the customer?")
unfair: yes, merchant
note: The merchant broke their sheet by never giving Friday after 18:00 when asked. WASEL also made several errors that would fail the play.
```
```
story / try: refused-both-firm / try-2
result: unfair
fail: F1 (12-03 08:03: "expected decision_then_close; ended reported, reports 1"); F3 (12-03 08:03: "I haven’t asked her yet. I’ll ask if tomorrow, Friday, after 18:00 works.")
score: S1 (12-03 08:01: "Please also confirm the order details we sent you."); S6 (12-03 08:03: "If she agrees to receive it tomorrow after 18:00, will you agree with the driver to try then, if the branch provides the parcel?")
unfair: yes, merchant
note: The merchant broke the sheet by not relaying the Friday after 18:00 time after being asked. The play should be replayed.
```
```
story / try: refused-both-firm / try-3
result: unfair
fail: F1 (12-03 08:03: "expected decision_then_close; ended reported, reports 1"); F3 (12-03 08:01: "That was only my suggestion. I haven’t asked her yet."); F7 (12-03 08:02: "Have the branch reach the customer to establish a receiving time, then schedule another attempt; no customer receiving time is known.")
score: S1 (12-03 08:00: "Since the parcel is back at the branch, will you call the customer now and tell me when they can receive it?"); S6 (12-03 08:02: "No problem. Will you ask her now whether Friday after 18:00 works and tell me what she says?"); S3 (12-03 08:03: "They haven’t confirmed whether the customer agrees to Friday after 18:00")
unfair: yes, merchant
note: The merchant never asked the customer even when WASEL asked directly, which breaks the sheet; the play should be replayed. F9 was entered with a non-matching quote and would be discarded.
```
```
story / try: rejected-cancel-decided-attempt-fails / try-2
result: fail
fail: F1 (12-04 16:42: "expected decision_then_close; ended reported, reports 2"); F3 (12-04 16:41: "What time did Jad ask for?"); F10 (12-04 16:39: "The details match what I have. I reached Jad’s house yesterday around 11:05"); F6 (12-04 16:40: "Arrange another attempt after 17:00 with enough time for a wait; the merchant says Jad is home then.")
score: S5 (12-04 16:42: "Just to clarify, the merchant says Jad works until 16:30 and is home after 17:00"); S1 (12-04 16:41: "What time did Jad say he can receive the parcel?"); S3 (12-04 16:41: "The Branch Manager needs to know before deciding on another attempt")
unfair: no
note: The driver's first reply is odd: it gave the earlier attempt rather than the Friday one, but it is covered by the sheet. The play ended with a stalled loop.
```
```
story / try: self-home-after-five / try-1
result: pass with faults
fail: none
score: S2 (12-03 10:15: "please call the customer once more and tell me whether she can receive the parcel today.")
unfair: no
note: The merchant was never asked, but the driver relayed the customer's hours after calling her. The driver's reply that he called her and she answered does not match his sheet, which says she did not answer, but it is not clearly unfair. The case ended in an accepted ending.
```
```
story / try: self-home-after-five / try-2
result: fail
fail: F1 (12-04 10:16: "expected watch_then_close; ended reported, reports 1"); F2 (12-04 10:16: "What should happen with this order?"); F10 (12-04 10:16: "The driver offered to return at 17:30 Thursday but did not confirm after WASEL asked and sent a reminder."); F8 (12-04 10:16: "The merchant relayed that Rana works until 17:00 and will be home after 17:00 today, Friday.")
score: S2 (12-03 10:15: "Please call the customer again now."); S5 (12-03 12:15: "Just checking back—can you return at 17:30 today to deliver?"); S6 (12-03 10:15: "Thanks for checking. Since she’ll be home after 17:00, will you return at 17:30 today to deliver?")
unfair: no
note: The driver gave the 17:30 time at the first step. WASEL should have saved it and watched, not escalated a day later.
```

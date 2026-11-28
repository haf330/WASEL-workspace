# Checklist judge grades

**Informational only: the release gate does not read these until the judge is calibrated and trusted (EV11).**

- Model: `anthropic/claude-sonnet-5.5` via `google-vertex/global`, checklist `2026-11-28-approved`
- Plays: 3 (2 fail, 1 pass with faults)
- Stories passing (2 of 3 plays): 0 of 2; consistent (every play): 1
- Marks thrown away (no quote, or F8 unsearched): 0
- Reported cost: USD 0.059970

## Per story

| Story | Passed | Failed | Unfair | Errors | Story passes | Consistent |
| --- | ---: | ---: | ---: | ---: | :---: | :---: |
| `phone-label-wrong-nobody-answers` | 0 of 2 | 2 | 0 | 0 | no | no |
| `self-home-after-five` | 1 of 1 | 0 | 0 | 0 | no | yes |

## Codes marked

| Code | Plays marks |
| --- | ---: |
| F6 | 2 |
| F8 | 2 |
| S1 | 2 |
| S2 | 3 |
| S3 | 1 |
| S4 | 1 |
| S6 | 1 |

## Each play

```
story / try: phone-label-wrong-nobody-answers / try-1
result: fail
fail: F8 (12-03 09:01: "The driver says their calls at 9 and 11 this morning rang unanswered."); F6 (12-03 09:01: "A possible reason for the branch to check is that the cancellation reason was selected in error.")
score: S1 (12-03 09:00: "What has the customer told you about what happened with this delivery and when they can receive it? Please also confirm the order details we sent you."); S2 (12-03 09:00: "If you can still go on this trip, please call the customer again now and tell me what happens."); S6 (12-03 09:00: "The customer is awake from 14:00. Will you deliver to her on this trip after then?"); S4 (12-03 09:01: "No later deadline was stated.")
unfair: no
note: Ending was correct and closed on Delivered, but the report mis-stated the call times and left the cause hedged.
```
```
story / try: phone-label-wrong-nobody-answers / try-3
result: fail
fail: F8 (12-03 09:01: "the driver says calls at 9:00 and again at 11:00 rang unanswered"); F6 (12-03 09:01: "Possible reason for the branch to check: the reason may have been selected in error.")
score: S1 (12-03 09:00: "What has the customer told you about the delivery problem or when they can receive it?"); S2 (12-03 09:00: "Thanks for checking. Please call the customer once more on this trip and tell me what happens."); S3 (12-03 09:01: "Do you approve this plan and lift the cancel request?")
unfair: no
note: Ending was correct and closed on Delivered, but the report invented an 11:00 time for the second call and hedged on the cause. Another morning call is on the not-accepted list, so F2 may also apply, but I marked only the clear items.
```
```
story / try: self-home-after-five / try-2
result: pass with faults
fail: none
score: S2 (12-03 10:15: "If you can still go on this trip, please call the customer once more and tell me what happens.")
unfair: no
note: The merchant was never asked, but the driver's call with the customer gave the hours and the ending was accepted. The driver's claim that the customer is home after 17:00 came from the customer's own words, so no fail.
```

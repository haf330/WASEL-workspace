# Case agent smoke play (loop rework step 5)

`play.py` plays one practice story from `WASEL/tests/fixtures/coordination_scenarios.json`
with the reworked case agent on the real model (high effort) and model-played people
(`examples/scorecard-people.toml`). Nobody plays the Branch Manager. **Paid**: ask the owner
first, with the cost stated.

```bash
cd WASEL && uv run python ../experiments/case-agent-smoke/play.py no-answer-bad-hour > ../scratch/case-agent-smoke/play.json
```

Needs `OPENROUTER_API_KEY` in the environment and both usage ledgers (`budget-init` once for
`examples/scorecard-people.toml`).

## Play 1 — 2026-11-29, `no-answer-bad-hour` (owner: "Yes, run it")

First try: every route refused the request (`parallel_tool_calls` with
`require_parameters`); fixed in the app, nothing charged. Second try: 6 wakes, 31 agent calls,
5 played replies, USD 0.0096 agent + 0.0008 people. The play stopped with the merchant owed a
reply: the script looked for the merchant under the wrong contact (fixed since).

Every message, word for word (order-number banner left out):

1. To driver, 11:30: "I see no answer was recorded on the last attempt. What happened when you
   called, which number did you call, and do you still have the parcel?"
2. To merchant, 11:30: "What did the customer tell you about when they can receive the
   delivery?"
3. Driver: "It rang but nobody answered. I called 03 222333, and yes, I still have the parcel."
4. To driver: "Thanks. Is 03 222333 the number listed on the order?"
5. Driver: "Yes, 03 222333 is the number on my list."
6. To driver: "Thanks. Just to make sure I understood: is 03 222333 the number printed on the
   order, or is it a different number?" (a third, near-identical ask was refused by the pace
   limit)
7. Driver: "03 222333 is the number printed on the order."
8. To driver: "Thanks, that is the number printed on the order. Will you call it again now and
   tell me what they say, if you can? If you can't go now, please tell me why."
9. Driver: "I haven't called again yet. My route only passes there in the morning."
10. To merchant, 12:00: "I'm checking back on this: what did the customer tell you about when
    they can receive the delivery?"
11. To driver: "Understood. When your route passes there tomorrow morning, will you call the
    number on the order and tell me what the customer says?"
12. Driver: "I don't know yet if I'll call then."

What worked: real tool calls end to end; driver and merchant asked at once; five facts each
quoting the driver; a clear note each wake; the pace gate stopped a third repeat.

What went wrong:
- The agent asked the driver three times whether the phone matched the order. Cause: the
  `read_order` tool promised the order details but returned only the steps, so the agent could
  not check the phone itself. Fixed in the app (`read_details`).
- It never asked the driver *when* they called, the key to this story (the customer works until
  5 pm; the calls were around 10 am). Not yet fixed; watch in the next play.
- Message 8 mixes "call it again now" with "if you can't go now".
- Message 11 asks a driver who said their route only passes in the morning to try again in the
  morning, which is the time that failed.

## Play 2 — 2026-11-29, same story, after the fixes (owner: "Yes, replay it")

6 wakes (the script's cap), 30 agent calls, 7 played replies, USD 0.0110 agent + 0.0009
people. No refusals. No plan reported.

Every message, word for word (order-number banner left out):

1. To driver, 11:30: "I saw the no-answer updates. What happened when you called, which number
   did you call, and do you still have the parcel? Did the customer say anything?"
2. To merchant, 11:30: "What did the customer tell you about the missed delivery or when they
   could receive another attempt?"
3. Driver: "Both calls were around 10am. The number I called was 03 222333; it rang, but nobody
   answered either time. I still have the parcel, and the customer didn't say anything."
4. Merchant: "They work until 5pm and can't take calls before then. Their number is 03 222333."
5. To driver: "Thanks. The merchant says the customer works until 5 and can't take calls before
   then. Will you call them after 5 today and, if they can receive the parcel, deliver it then?
   If you can't do that today, please tell me why."
6. Driver: "I can't deliver it after 5 today. My route only passes that area in the morning."
7. To merchant: "Thanks. The driver says they only pass the area in the morning. Do you know
   when the customer can receive the parcel?"
8. Merchant: "They work until 5pm and can't take calls before then. I don't know when they can
   receive the parcel."
9. To driver: "The merchant doesn't know when the customer can receive it. Could you call them
   after 5 today to ask when they can receive a delivery, and tell me what they say? If you
   can't call then, please tell me why."
10. Driver: "I can't call after 5. My route only passes that area in the morning."
11. To merchant: "Could you check whether the customer can receive a delivery in the morning,
    when the driver passes the area?"
12. Merchant: "I don't know if they can receive it in the morning. They work until 5pm and can't
    take calls before then."
13. To merchant: "Thanks, understood. Could you ask the customer what time they can receive a
    delivery and let me know? The driver only passes in the morning, so their timing will help
    us find a workable attempt."
14. Merchant: "I haven't asked them yet, so I don't know what time they can receive a delivery."

Better: no phone questions; the cause (calls at 10 am, customer at work until 5) was clear by
message 4, and message 5 was a sensible same-day fix.

Wrong: after message 6 only the branch could settle it (the driver's route clashes with the
customer's hours), yet the agent asked four more questions and never reported. Message 9 asks
the driver to do after 5 what they had just said they cannot. Its notes repeat "settle a
feasible next attempt before reporting": it read "work towards an agreed plan before
reporting" as a must even after the person who must act said no. The charter's worked example
"Knowing when to report" is nearly this story, so this practice story is a weak test of it.

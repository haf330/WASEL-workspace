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

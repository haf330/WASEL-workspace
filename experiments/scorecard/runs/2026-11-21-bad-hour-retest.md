# no-answer-bad-hour retest, 2026-11-21

Owner (Moustafa's session): "Retest the extra question". App `1a0fa29`, story no-answer-bad-hour,
3 tries, live Luna agent and model-played people. Cost USD 0.0303 (agent 0.0293, people 0.0010).
Raw results in ignored `scratch/scorecard/20261121T174206/` on Moustafa's machine.

**The extra question repeats: driver asked 4, 3 and 2 times (limit 2); 1 of 3 tries passes.**
Every try ended with the right report (10am calls, the customer can't take calls before 5pm, the
driver's route passes only in the morning).

## What each try did

The story's driver gives call times only when asked when they called, and the route only when
asked whether they can come later. The merchant gives the 5pm limit when asked. WASEL asks the
driver and the merchant in its first message, so both replies are pending at once.

| Try | Driver's first reply | What WASEL did next | Driver questions |
| --- | --- | --- | --- |
| 1 | "I called twice… nobody answered." | Asked at once, merchant still pending: "What happened when you called—did it ring…?" Then, after the merchant's 5pm: "What time did you make each call?" Then: "Can you still reach the address after 5 today?" | 4 |
| 2 | Same | Asked at once, merchant still pending: "What time of day did you make those calls?" Then: "Can you still reach the address after 5pm today?" | 3 |
| 3 | "…around 10am. It rang but nobody answered." | Waited for the merchant ("still pending, so wait"), then one question: "The customer says they can't take calls before 5. Can you still go there after 5 today on this trip?" | 2 |

## First wrong step

In tries 1 and 2 the decider sent the driver a follow-up while the merchant's answer was still
pending, and that answer changed what was worth asking. Once the merchant had said "can't take
calls before 5pm", one message ("When did you call, and can you go after 5 today?") would have
covered both facts. Try 3 passed partly because the model-played driver volunteered the call time,
which its sheet says to give only when asked.

Try 1's first follow-up ("did it ring") follows the M152 line "ask one direct question that tests
a possible cause". It tests the wrong-number cause, which the story lists as a wrong cause. So
M152 can add a question here, but try 2 went over without it.

## Possible fixes (owner decision, nothing changed)

1. Decider prompt (recommended): before a follow-up to one person, wait for another person's
   pending answer that could change the question, then ask everything needed in one message.
   Risk: slower cases, and a person waits on the other side's silence until its deadline.
2. Raise this story's driver budget to 3. This changes an approved story budget and would hide
   the extra round trip, not remove it.

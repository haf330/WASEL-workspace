# Next increment — the case carries on after staff resend or confirm a message

Draft, 2026-11-21, after stuck coordination messages became visible (app `9c241c6`). Copy the
prompt below into a new session.

Why this one: it is the gap the last increment left on purpose (owner choice G6). Today a
resend that arrives, or a "mark as sent", fixes the message but not the case: the reply
reminder never starts, and a decision message never gets its follow-up record, so if the
person stays silent nothing chases them. The delay case file's missing year is now free
(tracing 2e is done) and is a smaller fix if you would rather start there. Message routing and
conversation memory (the M135 priority) needs its own design talk. Timing: haf330 is running
the first scorecard baseline on the coordination agent (app `16becf4`); start this after that
result is recorded, so the baseline measures one version of the agent.

```text
GOAL
When staff resend a coordination message and it arrives, or mark it as sent, the case should
carry on as if the first send had worked: start the reply reminder, and for a decision, start
its follow-up. Today nothing happens, so a silent driver or manager is never chased.

DECIDE WITH ME FIRST
How the case carries on. My lean: wake the case once with a new reason ("message confirmed by
staff"), clear its "send not confirmed" mark, and let the agent start the reminder as usual.
That costs one model call per staff action. The other way is to start the reminder directly,
with no model call, which repeats the agent's own timing rules. Say which, and why.

DO
1. Start from the latest handoff entry. Wait until haf330's scorecard baseline is recorded;
   then reserve your files.
2. Show me, with a short example, what the case does today after "resend once".
3. After my answer: build it, with a test that fails on today's code; full suite.
4. Check it in the running service offline, then once live on one delay case.

STOP AND ASK BEFORE
Any automatic resend; any change to the agent's reminder times or report wording.

NOT NOW
Showing case marks ("needs a person") on the operations page; the delay case file's missing
year; scorecard runs.
```

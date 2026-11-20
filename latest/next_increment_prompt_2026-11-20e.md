# Next increment — notice coordination messages a crash may have lost

Draft, 2026-11-20, after the order-chat form fix (app `9ff7c13`) and the runner fix
(workspace `7322c00`). Copy the prompt below into a new session.

Why this one: it is one of three gaps haf330's untangle recorded. The other two are worse fits
now. The delay case file's missing year sits in files haf330's tracing step 2e is about to touch.
The order-chat gap is fixed. It is a reliability gap of the kind already solved for order result
messages, so the right behaviour has a precedent. The tracing tests that fail on Windows are
haf330's to look at; tell them.

```text
GOAL
A coordination message (to a driver, branch or manager) is saved as "claimed" just before it is
sent. If the service crashes before the send is recorded, it stays "claimed" for ever: it is
never resent (on purpose) and nothing shows it, so nobody learns the person may not have it.
The code that lists such messages (unresolved_outbound) is never called. Make them visible.

DECIDE WITH ME FIRST
What staff see and can do. My lean: the same as an order result message stopped while sending,
which the operations page already shows with "resend once". So: show each stuck coordination
message there (person, case, text, time), count them on /health, and let staff resend it once
or mark it as sent. Never resend automatically. Say whether "unknown" sends need the same.

DO
1. Start from the latest handoff entry. Check for active reservations on the operations page and
   /health (haf330's tracing step 2g plans to touch them) and reserve your files.
2. Show me, with a short example, what happens today when the service stops mid-send.
3. After my answer: build it, with a test that fails on today's code; full suite.
4. Check it in the running service offline, and say how.

STOP AND ASK BEFORE
Any automatic resend; any change to order-chat or Frinzo sending.

NOT NOW
The delay case file's missing year; the tracing tests failing on Windows; the 23 scorecard endings.
```

# MB1 message bursts — discussion

Started 2026-11-16 by the owner: people send several short messages in a row, and handling
each one alone causes mistakes. Bases: app `a63b533`. Choices settled 2026-11-16 (see
the end); implementation status is in the handoff.

## What the code does today (facts)

- `FrontDoor.receive` takes one message, drops duplicates by delivery key, routes it and runs
  the task to the end. `FrontDoorRuntime` runs one message at a time per process.
- Each task takes one text per call: `OrderTask.receive(topic, text)`, the pickup
  conversation, and coordination's `receive`. An order turn is one message with one id
  (`begin_turn(message_id, text)`), one model run and one reply.
- A message that arrives while a turn runs waits, then gets its own turn and reply.
- Order entry waits for the merchant to say they are done before the summary (accepted: "a
  pause between messages is not completion"). That protects the summary, not the replies.
- Nothing checks for a newer message before an action that cannot be undone. "Yes" then
  "wait, change the price" queues the order before the second message is read.

## Common practice (reviewed 2026-11-16; templates and framework guides, not studies)

- A per-person wait that restarts on each message, then one answer. Seen: 1.5–15 s, mostly
  3–7 s. Pending messages kept in a database so a restart loses nothing.
- Chat SDK separates "latest message replaces earlier ones" from "keep all" (`burst`).
- LangGraph names four rules for a message that arrives mid-run: reject, queue (its
  default, and ours today), interrupt, or roll back and redo.
- Not found: a newer-message check before irreversible actions; any sign that WhatsApp tells
  a business that the customer is typing (not checked against Meta's own reference).

## Proposal: three layers

1. **Group.** Hold a person's messages for a short wait, then handle them as one turn with
   one reply.
2. **Catch up before replying.** If more messages arrived while the turn ran, do not send the
   now-stale reply; handle the new messages first.
3. **Re-check before acting.** Before an action that cannot be undone, look for a newer
   message from that person. If there is one, read it first.

Layer 1 makes the chat natural and cheaper. Layers 2 and 3 prevent the mistakes.

## Choices (recommendations)

- **B1 Wait length:** 4 seconds after the last message; each new message restarts it. A
  setting, to be tuned on real chats.
- **B2 Longest wait:** 20 seconds from the first message of the burst, then handle what we
  have. Later messages form the next burst.
- **B3 Buttons and menu choices skip the wait.** A tap is a complete action. Text sent just
  before the tap is handled first, in order.
- **B4 Keep every message.** Each keeps its own id and time; the model sees them as separate
  messages in one turn. They are not glued into one text and none is dropped.
- **B5 Stale replies are not sent.** State already saved by the turn stays; the newer messages
  run as the next turn and its reply covers both. Messages that are records (the order
  summary to confirm, a result notice) are always sent. At most one skipped reply in a row,
  so a fast typist still gets an answer.
- **B6 Re-check before these actions:** queueing a confirmed order, sending a pickup request,
  and carrying out a manager's decision. With a newer message waiting, the action is not
  taken; the burst is read together and the action happens only if it still stands.
- **B7 Build order:** grouping and layer 3 at the front door for everyone; true multi-message
  turns for order entry first. Pickup and coordination (parked, M135) receive the burst as
  one text with line breaks until each is revisited; each message is still stored separately.
- **B8 No reliance on "customer is typing".** Add one question for Talabetak about what
  their WhatsApp tool reports; design nothing around it until answered.

## Behaviour to verify when built

- Three quick messages give one turn and one reply; a single message waits B1 and no more.
- A restart during the wait loses no message and creates no duplicate turn.
- "Yes" followed by a correction inside the wait, or while the turn runs, queues nothing.
- A failed turn leaves its messages to be retried, as a failed delivery is today.
- Real model runs: order entry reads a multi-message turn correctly (source references,
  corrections, completion). Synthetic tests alone do not show this; a few paid calls needed.

## Not in scope

Real channel, showing our own "typing…" sign, a model that judges whether the person has
finished, voice notes or images, changing existing orders, batch intake.

## Accepted — owner, 2026-11-16

B1 revised by the owner to **7 seconds**; B2 revised to **30 seconds**; B3–B8 accepted as
written ("all the rest is yes"). The numbers above in B1 and B2 are superseded by these.
Implementation is authorized within this scope.

## Revised — owner, 2026-11-17 (SV40)

B1 revised again to **4 seconds** ("Yes, 4 seconds"), superseding the 7 seconds above, to make
replies faster: the SV38 paid baseline showed the 7-second wait on every turn. B2 (30 seconds)
and B3–B8 are unchanged.

**Reverted in code the same day (SV40).** The paid rerun stopped S1 (the agent asked for a
price already given), so under the owner's rule the change was reverted; the code waits 7
seconds again. The cause is not settled: the runner restarted the service while a slow first
turn was still running (route checks took 15 s), and the whole burst, the price correction
included, was then read as one turn. The 4 seconds stays the owner's intended value until the
owner decides what to do next.

**Kept (SV42, owner "Keep 4 seconds", 2026-11-17).** Re-applied after the runner stopped
restarting mid-turn; the next paid S1 stopped on a reviewer error, not the wait. Accepted
cost: when a correction arrives while a turn runs, a summary with the old value may go out
just before the corrected one. B1 is 4 seconds.

## Implemented — 2026-11-16

Built and verified offline; see the handoff entry and `WASEL/docs/message-bursts.md`.
Differences from the plan: B6 covers order confirmation and the pickup request, not yet a
manager's decision in coordination; the real-model check is prepared
(`experiments/intake-playground/live_burst_probe.py`) and waits for the owner's go-ahead.

# OL1 finish the order loop — discussion

Started 2026-11-16 by the owner ("Finish the order loop"). Bases: app `4c5cd08`, workspace
`24d1385`. Choices accepted 2026-11-16 (see the end); implementation status is in the handoff.

## What the code does today (facts)

- **Two submission paths.** In the inline path the merchant's own turn submits and the result
  is shown in the order topic. In the background path (`ConfirmedOrders`, used by CP1 and the
  playground's background profile) confirmation only queues a durable job; the order topic
  closes at once, and a worker later sends the result.
- **The background result bypasses the front door.** The worker sends `submission_reply`
  straight through the messaging port: no "New order" label, not linked to the order topic,
  and not held while the merchant is busy in another task.
- **Messages while the order is being sent.** The topic is already closed, so free text gets
  the generic "choose from the menu" reply, and a reply to an order message gets "That order is
  already finished". Both are wrong while the result is not known yet.
- **The result message has no next step.** Success gives the official number. Rejection,
  not-created, failed and unknown say what happened but not what the merchant can do now.
- **Accepted rule (core intake discussion, "Instructions received during submission"):**
  establish the creation result before handling a new instruction as a separate operation, and
  tell the merchant which operation will be handled. Existing-order changes are deferred
  (owner, 2026-11-16), so a change to a created order cannot be handled yet.

## Choices (recommendations)

1. **One product path: background.** The front door uses only the durable background path;
   the inline path stays for older demos and tests. Reason: it survives restarts and never
   resends creation.
2. **Result goes through the front door.** Send it with the "New order" label, link it to the
   order topic, and send it at once even if the merchant is in another task (it is short and
   expected). Delivery stays claimed-before-send with no automatic resend.
3. **"Being sent" state.** Keep a known state for an order whose result is pending. While it
   lasts, a reply to that order's messages gets a fixed notice: "Your order is being sent.
   We will tell you the result first." Other messages and menu choices work as normal. No
   model guesses which order free text is about.
4. **Next step after the result.** Every result ends with a pointer to the menu. Rejected,
   not created or failed: say nothing was created and that they can start a new order from the
   menu. Unknown: say we are checking and will message them, and send the saved-lookup result
   when it is known. On success, a later change request gets: "Changing an order after it is
   sent is not available yet." No company process is invented.

## Not in scope

Real channel or company, existing-order changes, batch intake, automatic retries, LLM
classification of follow-up messages, coordination, observability. Paid calls only if a
model-written message changes (none planned: all new texts are fixed).

## Accepted — owner, 2026-11-16

The owner accepted choices 1–4 as written ("Yes, accept all"). They are decisions OL1–OL4.
Implementation is authorized within the scope above.
## Implemented — 2026-11-16

Built and verified offline; see the handoff entry. The follow-up after an unknown result
needed new wiring: the host passes a lookup, the worker runs it once on its next pass. Not
decided: how long to wait before that lookup and whether it may repeat. Two wordings added
during the build, “It needs a manual check.” and “Please do not send it again.”, were
accepted by the owner on 2026-11-16 (“Yes, keep them”).

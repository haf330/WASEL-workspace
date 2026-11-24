# Changing an order still being sent — build plan (2026-11-24, Moustafa)

Draft for the owner's go-ahead. Decisions AM17–AM20 are in `order_amendments_discussion.md`.
Simulated company only, every rule assumed (T003). Nothing here is built yet.

## The story

At 14:00 Rana confirms Ahmad's order (USD 25, Hamra). At 14:01 she picks Change an order.
The list shows "Ahmad · Hamra · USD 25 · being sent". She picks it and writes "it's 30 not
25". WASEL: "That order is still being sent. I've kept your change and will show it to you
for a Yes once the company has the order." The order is created as SIM-4013; WASEL sends the
creation message, then "Changes to the order for Ahmad: Price: USD 30 (was: USD 25)", the full
summary and Yes/No. From there it is the existing change flow.

## What exists (checked in the code)

- The change list reads only the company's open orders, so an order being sent is missing;
  with no other order she is told she has no orders (`change_task.py`, `NO_ORDERS`). The
  "try again shortly" text AM9 describes was never built. Step 1 fixes this.
- A confirmed order waits in `topic_results` as `pending`, then `created`, `not_created` or
  `unknown`. Every result, from the send job, the later lookup and the staff actions, goes
  through `FrontDoor.report_result`, so one hook there covers all of them.
- Replying inside the order's own chat while it is pending gives a fixed notice and the
  words are not used (OL3). This plan leaves that notice as it is (see "Open, small").

## Steps

Each step is one app commit with its tests; no paid calls until step 4.

1. **List the order being sent.** The list adds the merchant's own pending and unknown
   confirmed orders from WASEL's record (customer, area, price, "being sent"). Picking one
   opens a kept change: her messages are saved for that order without a model call, and the
   fixed reply above goes out once. *Done when:* tests show the listing, the one-order case,
   another merchant's pending order never shown, and the `NO_ORDERS` mistake gone.
2. **Start the change on the result.** After `report_result` sends the creation message:
   created → read the order from the company and run the change chat with her kept words as
   her first message (AM18); not created → the added line (AM19) and the kept change closes.
   Runs under the person's lock and only once per kept change, so a restart does not repeat
   it. *Done when:* tests cover created, not created, a staff-resolved unknown, and a restart
   between the result and the change.
3. **Close after 24 hours.** An unknown result with a kept change closes it with "nothing was
   changed" after 24 hours idle (AM20, the AM10 timer). *Done when:* a clock test closes it,
   and a "created" after that starts nothing.
4. **Live check.** Three invented chats through the service with the real order model:
   created (English), created (Arabic), not created. About USD 0.02, cap USD 0.10.
   Messages quoted in `experiments/order-changes/results.md`.

Then the README, the three living documents, the dashboard and the handoff, as usual.

## Not in this plan

Changes to the sending job; website orders; Talabetak's real change support (T003);
reading a message inside the pending order's own chat as a change.

## Open, small

A message inside the pending order's own chat keeps today's notice. Recommend adding "To
change it, choose Change an order" to it: a fixed text, no model.

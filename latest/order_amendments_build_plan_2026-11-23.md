# Changing a sent order — build plan (2026-11-23, Moustafa)

Draft for the owner's go-ahead (AM2). Rules AM1–AM8 are in `order_amendments_discussion.md`;
this file only says how to build them. Everything runs against the simulated company and is
labelled assumed (T003 open). Nothing here is built yet.

## The goal in one story

Rana picks **Change an order** from the menu. WASEL lists her unfinished orders by customer,
area and price; she taps Ahmad's (SIM-4012). WASEL reads it from the company: New Order. She
writes "deliver to Achrafieh, Sassine street". WASEL shows the whole order with
"Address: Achrafieh, Sassine street (was: Hamra)" and asks Yes / No. She taps Yes. WASEL reads
the status again, sends the change, and replies "Done. Order SIM-4012 now goes to Achrafieh."
If the order had already been picked up, she is told it went to staff, and staff see her exact
words in a new **Change requests** list.

## What exists today (checked in the code)

- The simulated company can create orders, read an order's details (`read_order_details`)
  and its status steps (`read_order_history`). It cannot change an order.
- A freshly created simulated order has **no status steps**, so its status reads as "no
  information", not New Order. The change operation needs its own answer to this (step 1).
- The company's order details have no separate currency or parcel count; WASEL's own
  confirmed order (the creation request) has all six details.
- The menu has two tasks, order and pickup (`TopicKind`); drafts, the CR5 "Continue / Save
  and start new" question and topic labels already work for any task.
- The order chat already reads Arabic, Arabizi and English, checks every change against the
  merchant's words, shows a full summary, and only the newest summary can be confirmed.
- Confirmed orders are sent by a background job that handles refused, failed and unknown
  answers. The operations page has lists such as "Turns to retry"; none for change requests.

## Decide with the owner first

1. **Orders still being sent.** Already decided: a change asked during creation waits for
   the result. Lean: leave this out of the first build. Such an order is not in the list
   yet; Rana is told "that order is still being sent, try again in a minute". Built later.
2. **Orders entered outside WASEL** (company website). Lean: first build lists only orders
   WASEL sent, because only those have all six details (currency and parcel count). Website
   orders come later, once the company's order record is known (T003).

## Steps

Each step is a separate app commit with its tests; no paid calls until step 6.

1. **Simulator: change an order.** A new company port with two operations, simulator only:
   *change order* answers changed, refused (with reasons), not allowed now (with the
   status), failed or unknown; *look up a change* says whether a given change was applied,
   so an unknown answer is checked before any retry (AM7). The change carries its own
   reference; sending the same change twice applies it once. Simulator choices, labelled
   assumed: an order with no steps yet counts as New Order; at least one parcel stays (AM4);
   each change is kept with old and new values. Plus a read that lists a merchant's
   unfinished orders with customer, area, price and status (AM5).
   *Done when:* offline tests cover every answer, the repeat, and another merchant's order
   reading as no information.
2. **Menu task and order choice.** A third menu task, **Change an order**. It always asks
   which order, as buttons (numbered text without buttons), only her own unfinished orders,
   even when one fits (AM5). No orders: a short reply and back to the menu. WASEL reads the
   status when she picks; not New Order goes straight to staff (AM1, step 5).
   *Done when:* tests show the list, the one-order case still asking, another merchant's
   orders never shown, and drafts / CR5 working for the new task.
3. **The change conversation.** The order chat starts from the current order instead of an
   empty one; the merchant's words change only what she names, with the same checks as a new
   order (AM6; geography stays deferred). The summary marks changed lines "(was: …)". A
   further change before Yes joins the same pending change; only the newest summary can be
   confirmed (AM3). "Cancel the whole order" goes to staff (AM4). The prompt gets a short
   section for changes; most rules are shared with new orders.
   *Done when:* offline scripts in the three languages show the address, price + phone
   (combined), parcel removal and cancellation stories with the right summary or hand-off.
   *Risk to check first:* the order chat's evidence checks expect every detail to come from
   the merchant's messages; details taken from the company order need their own source label.
4. **Sending the change.** On Yes, a background job reads the status again (AM1), then sends.
   Changed: "Done…" reply and the change kept in the order's history. Refused for bad details:
   back to the conversation, as for a refused new order. Not allowed now: to staff. Unknown:
   look the change up before any retry; never send twice blindly (AM7). Restarts resume.
   *Done when:* offline tests cover each answer, a restart mid-send, and a status change
   between Yes and sending.
5. **Change requests list.** A new list on the operations page and the "Needs you" queue:
   order number, status, the merchant's exact words, when, and a **Done** button that records
   who closed it (AM8). It does not wake the coordination agent and is separate from "Turns to
   retry". The merchant is told "I've passed your request to our team".
   *Done when:* the page shows and closes a request in a browser check.
6. **Live check.** Six invented chats through the service (two per language: an address
   change, and price + phone combined), plus one after pickup, real order model, simulated
   company. About USD 0.03, cap USD 0.10 (standing approval). Every message quoted in
   `experiments/order-changes/results.md`.

Then README, the three living documents, the dashboard and the handoff, as usual.

## Not in this build

Changes to an order still being sent (decision 1); website orders (decision 2); whole-order
cancellation by WASEL (AM4); a real company adapter (T003); geography for a new address
(deferred as for new orders); staff editing the order from the change request.

## Dashboard

"Existing-order amendments" stays **white** after this build: its scope is changing the
*actual* order through supported company operations, which is unverified (T003). The
evidence line will record the simulator build and live check.

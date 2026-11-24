# Changing an order already sent to the company — discussion

Design only, under discussion with the owner (Moustafa). Nothing here is built. Set aside on
16 Nov under CR15 (`conversation_routing_discussion.md`); picked up again 2026-11-23. Dashboard
item: `amend`. Whether Talabetak lets anyone change a created order, which details and until
when is **unknown** (T003, question 21 in `questions_for_talabetak.md`). Every rule below is
**our assumption, built against the simulated company**, until the company answers.
Decisions are numbered AM1, AM2, … as the owner accepts them.

## What already exists and what is already decided

- **Code today.** The simulated company can create, look up and read orders and their status
  history (New Order, In Warehouse, Transfer, Picked Up, Delayed, Request Cancel, Canceled,
  In Return, Returned, Delivered, Paid). It has **no** way to change or cancel an order.
  An order has one parcel count and description, not separate parcels. A whole-order
  cancellation exists only as the `Request Cancel` status that staff act on.
- **Already accepted (no new question):**
  - Every change goes through checks again, shows the **full updated summary** and needs a
    **fresh confirmation**, then is sent automatically (`core_order_intake_discussion.md`,
    "Other accepted inputs").
  - A change sent while the order is still being created waits until creation is known;
    WASEL says which it will do (change the created order, or correct and create). It never
    changes an order it only assumes exists (same file, "Instructions received during
    submission").
  - The menu picks the task; a new task mid-task asks first (CR5).

## The three example chats

All data invented. Rana is a merchant; her order SIM-4012 goes to Ahmad in Hamra, USD 25,
two bags.

**1. New address — the normal case.**
Rana picks "Change an order" from the menu and writes: "Ahmad moved, deliver to Achrafieh,
Sassine street, near the Sodeco bridge." She has three open orders, so WASEL asks which one
and lists them by customer and area. She picks Ahmad's. WASEL reads the order from the
company: still New Order. It checks the new address the same way as for a new order and
shows the whole order again, the changed line marked: "Address: Achrafieh, Sassine street,
near the Sodeco bridge (was: Hamra)". "Send this change? Yes / No." She taps Yes. WASEL reads
the order once more, it is still New Order, so it sends the change. Reply: "Done. Order
SIM-4012 now goes to Achrafieh." The history keeps the old and new address and her message.

**2. Two changes at once — price, then phone.**
Rana writes "Ahmad's order is 30 not 25." WASEL shows the full summary with "Price: USD 30
(was: USD 25)" and asks Yes / No. Before answering, she adds: "and his number is 03 123 456."
WASEL does **not** send the price alone. It puts both changes in one new summary (price and
phone both marked) and asks again; the first summary can no longer be confirmed. She taps
Yes; one change with both details is sent.

**3. One bag fewer, after pickup.**
Rana writes "Ahmad only wants one bag, remove one." WASEL reads the order: Picked Up. It
does not try to change it: "Order SIM-4012 has already been picked up, so I can't change it
here. I've passed your request to our team: one bag instead of two." Staff get the request
with her exact words. The same happens if the order is New Order when she asks but has moved
on by the time she taps Yes: WASEL reads it again before sending, does not send, and tells
her it went to staff.

## Proposed rules (to accept one by one)

1. **Which orders can change.** Only while the company still shows the order as **New Order**
   (the company has not taken the parcel). Every other status goes to staff. WASEL reads the
   status when the change starts and again right before sending.
2. **Built against the simulator.** The simulated company gets a "change order" operation
   with three answers: changed, refused (with the reason) and not allowed now (status). Every
   rule is labelled as assumed; nothing is claimed about Talabetak.
3. **One pending change per order.** A further change before the merchant confirms joins the
   same pending change and shows one new summary; only the newest summary can be confirmed.
4. **Whole-order cancellation is not part of this.** "Cancel the whole order" goes to staff
   like case 3. Removing parcels from an order is a change of the parcel count (at least one
   stays).
5. **Which order.** The merchant names or picks the order; WASEL never guesses. It offers
   only that merchant's own orders.
6. **What can change.** The details a merchant gives for a new order: customer name, phone,
   address, price and currency, parcel count and description. The changed details are
   checked by the same rules as a new order (geography stays deferred, as for new orders).
7. **When sending fails.** Refused for bad details: back to the change, as for a refused new
   order. Not allowed now: hand to staff. No clear answer: look the order up before trying
   again, never send twice blindly.

## What can go wrong (and the proposed answer)

| Situation | Proposed answer |
| --- | --- |
| Second change before Yes | Rule 3: one combined summary, ask again. |
| Order moves on while waiting for Yes | Read again before sending; not New Order → staff. |
| Staff change the same order meanwhile | Read again before sending; if a changed detail differs from the summary, show the new summary and ask again. |
| Change asked while the order is still being created | Already decided: wait for creation, say which it will do. |
| Several orders for the same customer | Ask which, list by date, area and price. |
| No answer from the company when sending | Rule 7: look up first. |

## Decisions

All are our assumptions against the simulated company, not company rules (T003 open).

**AM1 — change only while New Order (owner, 2026-11-23: "Yes, New Order only").** Rule 1.
Any later status (In Warehouse, Transfer, Picked Up, …) goes to staff. WASEL reads the status
when the change starts and again right before sending.

**AM2 — build against the simulator, every rule labelled assumed (owner, 2026-11-23: "Yes,
simulator").** Rule 2. Building still needs its own go-ahead and plan.

**AM3 — one pending change per order (owner, 2026-11-23: "Yes, combine").** Rule 3.

**AM4 — whole-order cancellation goes to staff for now (owner, 2026-11-23: "Yes, staff for
now").** Rule 4. Removing parcels lowers the parcel count; at least one stays.

**AM5 — always ask which order (owner, 2026-11-23: "Ask, never guess").** Rule 5. The
merchant picks from a list of her own unfinished orders (customer, area, price), even when
only one fits.

**AM6 — all six details can change (owner, 2026-11-23: "Yes, all six").** Rule 6. Customer
name, phone, address, price and currency, parcel count and description, each checked by the
same rules as a new order; geography stays deferred.

**AM7 — failed sends as proposed (owner, 2026-11-23: "Yes, as proposed").** Rule 7. Refused
for bad details: back to the change. Not New Order any more: to staff. No clear answer: look
the order up before any retry; never send twice blindly.

**AM8 — staff requests in a new list on the operations page (owner, 2026-11-23: "New list on
ops page").** A "Change requests" list shows the order, its status, the merchant's exact
words and a Done button. It does not wake the coordination agent and is separate from the
waiting-for-the-team list of failed messages.

**AM9 — build plan accepted, first build leaves two things out (owner, 2026-11-23: "Yes,
start step 1").** `order_amendments_build_plan_2026-11-23.md`. An order still being sent is
not listed yet (the merchant is told to try again shortly); only orders WASEL sent can be
changed, not website orders, until the company's order record is known (T003).

**AM10 — an unfinished change closes like a pickup (owner, 2026-11-23: "Close it, like
pickup").** After 24 hours idle, or on "Save and start new", the change task closes and the
merchant is told nothing was changed; it is never kept as a draft (as CR7 for pickups).

**AM11 — a separate "cancel the order" reading in change chats (owner, 2026-11-23: "Separate
reading").** "Never mind" closes the change with "Nothing was changed"; "cancel the whole
order" ends it with her words kept for staff (AM4; the list is step 5). The value is refused
outside change chats.

**AM12 — "(was: …)" lines in a short message before the summary (owner, 2026-11-23: "Short
message first").** The full summary stays exactly as for new orders, so its checks are
unchanged. Revises the build plan's "the summary marks changed lines".

**AM13 — the summary says "Address" unless there is a clarified address (owner, 2026-11-23:
"\"Address\" when no correction").** Every summary, new orders included, labels a single
address "Address" (العنوان); with a clarified delivery address it keeps "Original address" and
"Clarified delivery address". Revises the summary wording only; older saved summaries stay valid.

**AM14 — staff record a manual check like a new order (owner, 2026-11-24: "Same as new
orders").** On a stopped change that needs a manual check, staff press "Change applied" or
"Change not applied" after checking with the company. WASEL then tells the merchant once ("Done…"
with the "(was: …)" lines, or nothing changed), and the staff name and time are saved.

**AM15 — an unconfirmed result message: resend once or mark as told (owner, 2026-11-24:
"Resend once or mark told").** The same rules as new orders: at most one resend, then only
"Mark as told".

**AM16 — an unexpected error closes with a written reason (owner, 2026-11-24: "Close with a
reason").** Staff checks with the company and tells the merchant if needed. The close sends
nothing and saves the reason, name and time. New orders keep no action for this case.

**AM17 — a change asked while the order is being sent waits (owner, 2026-11-24: "Yes, all
four, go with waiting").** Keeps the accepted "Instructions received during submission" rule;
AM9 had only left it out of the first build. Refusing with "try again in a minute" was
rejected: sending is usually seconds, up to the 180 s address limit when geography is on, but
an unclear company answer can wait for a lookup or a staff check for hours.

**AM18 — her words are kept and used once the order is created (same answer).** WASEL replies
that the order is still being sent and her change is kept. When the result is created, the
normal change chat starts with her kept words: "(was: …)" lines, full summary, Yes/No. Later
messages join the same change (AM3). The in-flight order shows in the Change an order list,
marked as being sent, from WASEL's own confirmed order.

**AM19 — not created: one added line, nothing else (same answer).** The result message keeps
its next step and adds "Your change wasn't used because the order wasn't created." The kept
change closes.

**AM20 — unknown result: the kept change waits up to 24 hours (same answer).** As AM10; then
it closes with "nothing was changed". A staff "created" within that time starts the change
chat as AM18. The owner accepted the one new step after a creation result is reported; the
sending job, its retries and checks are unchanged.

Already accepted earlier and not asked again: full updated summary and fresh confirmation for
every change; a change during creation waits for the creation result.

## Still open
- New company question added under T003 (status cut-off, removing parcels, cancellation).

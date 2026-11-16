# Conversation routing and memory — discussion

Design under discussion with the owner (haf330). Nothing here is implemented. Company channel
capabilities (buttons, reply-to, forms, extra numbers) are general WhatsApp Business features,
not verified for Talabetak (T009). Decisions are numbered CR1, CR2, … as they are accepted.

## The problem

All of WASEL's work reaches a person through one WhatsApp chat: order intake and pickup (started
from the company menu, P7) and coordination cases (merchants, drivers, staff, managers). A
merchant can be entering an order while a coordination case is waiting for their answer. Typed
messages must reach the right work, and coordination must not interrupt order entry or be lost.

## Accepted direction

**CR1 — one current topic per person, switched with buttons (owner, 2026-11-15: “that's a great
idea”).** The owner's starting notes: while a merchant is entering an order or a pickup,
coordination does not interrupt; it notifies them that a case needs their attention, and they
finish the order or save it as a draft first. The idea built from that:

- Each person has one current topic: a new order, a pickup, or one coordination case. Typed
  messages go to the current topic.
- Every message WASEL sends starts with a short label for its topic (for example “New order” or
  “Order SIM-123 — delivery issue”), so the person always knows where they are.
- When a case needs a merchant who is in an order or pickup, they get one notice with two
  buttons: **Answer now** (the order is saved as a draft and the topic switches to the case; when
  the case no longer needs them, a **Back to your new order** button returns them) and **After
  this order** (the notice waits until the order is submitted or saved, then shows again).
- A reply to one of WASEL's messages always goes to that message's topic, whatever the current
  topic is. Several open coordination cases keep using the existing reply router.
- Without buttons on the channel, numbered text choices stand in.

**CR2 — no urgent cases for now (owner, 2026-11-15: “ignore urgent cases for now, say we do not
have such things”).** “After this order” waits until the order or pickup is submitted or saved;
nothing overrides it. Revisit only if real cases show urgency.

**CR3 — the merchant's silence clock starts when they are free (owner, 2026-11-15: “your
recommendation for the clock is on point”).** For a merchant who chose “After this order”, the
reminder and 24-hour silence clock start only when the notice is shown again after the order or
pickup is done. With “Answer now”, or when not in an order, they start as today.

**CR4 — hold coordination messages while a merchant is in an order or pickup (owner, 2026-11-15:
“Yes, hold them”).** Questions and other messages to that merchant are held; one short notice
says how many orders need them (“2 orders need your answer”) with **Answer now** and **After this
order**. A case that comes up while the notice waits joins the same notice. On “Answer now” or
when the order is done, the held questions go out as one numbered message with real-world anchors
(order number, area, customer name), and replies use the existing reply router. Drivers, staff
and managers are unaffected.

**CR5 — a new menu choice mid-task asks first (owner, 2026-11-15: “yes that works”).** When a
merchant picks a task from the menu while one is unfinished, one question offers **Continue** or
**Save and start new**; the unfinished one is kept as a draft they can reopen from the menu.
Nothing is dropped silently and no two tasks run at once; no pickup exception.

**CR6 — WASEL sets its own retention defaults (owner, 2026-11-15).** The owner: we do not need to
wait for Talabetak on how long a draft is stored and similar points; we can handle them
ourselves. WASEL chooses its own defaults as settings, labelled as our choices; the company may
change them later. T001 no longer blocks this design.

**CR7 — draft defaults (owner, 2026-11-15: “Yes, use them”).** Settings, our choices under CR6:
an unfinished order idle 24 hours is saved as a draft, not dropped; a draft is kept 7 days from
the merchant's last change; on day 6 one reminder offers **Open draft** and **Delete now**; after
7 days the customer details are removed and only a record without personal data stays (that a
draft existed, created and deleted times). An unfinished pickup is not kept: after 24 hours it
closes, since nothing was sent. Before real use, check these against Lebanese data-protection
law and the company's privacy rules.

**CR8 — topic labels (owner, 2026-11-15: “Yes, use them”).** Every message starts with a label:
“New order”, “Draft order from 14 Nov”, “Pickup request” for a merchant's own tasks; for a
coordination case, order number, area and customer name, then a plain neutral issue word
(“Order 4001 · Hamra (Ahmad) — delivery issue”). Everyone gets labels, including drivers, staff
and managers. Language follows the existing rule (English and Arabic until the person's language
is known); numbers, names and areas stay as written.

**CR9 — coordination labels without an area (owner, 2026-11-16: “we might never get an area
field, so yes, use those”).** Revises CR8 for coordination: the label is the order number and the
customer's name, then a neutral issue word (“Order 4001 · Ahmad — delivery delay”); the area is
left out.

**CR10 — CR-4 split, playground first (owner, 2026-11-16: “Yes, playground first”).** The order
conversation's model loop lives in the workspace playground, and intake state can be exported
but not restored. CR-4a: route the playground chat through the front door with the real order
and pickup flows behind it; drafts last while the playground runs; then one live check with
its own go-ahead. CR-4b (next): move the order turn into the application and add state restore
so drafts survive restarts.

**CR11 — CR-4a live check authorized (owner, 2026-11-16: “Yes, run it”).** One scripted session
on the playground `/front-door` page with `--live --synthetic-submission`: an order with a
simulated coordination question, Answer now, back to the order and finish; then one pickup.
About 25 model calls, under USD 0.15, invented data, Claude playing the merchant. Every WASEL
message quoted.

**CR12 — CR-4b plan (owner, 2026-11-16: “Yes, accept all”).** Three steps: (1) save and restore an
order's state, drafts hold the real order state; (2) move the playground's order turn into the
application unchanged, tool calls included (a later step may convert it to structured answers),
with costs in the application's usage ledger (no spending limit, every call recorded) and the
six-calls-per-message limit kept; the playground then calls the application's version; (3) an
application order task on the front door with real drafts and a timer for the draft rules.
Live checks each need their own go-ahead. Step 1 done 2026-11-16 (app `f023415`). Step 2 moved in app `64fd0c5`; playground
startup now supplies an unlimited application ledger. CR13 replay passed. Step 3 now adds
the application order task, active-state checkpoints and serialized automatic timer; offline
verification is complete. CR14 checked the final composition live; deadline-date correction
is offline-verified, while internal-routing reply wording remains open.

**CR13 — post-move replay authorized (owner, 2026-11-15: “go on”).** One short invented
order replay after CR-4b step 2, through the front door and application turn with usage
recording. No real company/channel or geography calls. Step 3 follows under CR12.
Result: summary, confirmation, one background job and closed topic in 2 calls,
USD 0.000603715; intake-only mode, no semantic-review call.

**CR14 — final task/timer live test authorized (owner, 2026-11-15: “go on then do the live
test”).** One invented-data run of the final application task through real process restarts,
confirmation, saved-draft reopen and automatic timings (accelerated test clock). Real
intake/review model, local simulator and recording channel; no Google or real company.
Result: state/restart/timer paths completed in 9 calls, USD 0.004708780. A local assertion
error was continued from the saved receipt without resending confirmation. Deadline-date
mismatch corrected offline under CR7; one reply exposing internal routing remains open.
Exact transcript: `experiments/intake-playground/cr4b_final_live_2026-11-15.md`.

**CR15 — reply defect first; batch and amendments deferred (owner, 2026-11-16).** Fix
CR14's merchant reply exposing internal geographic routing status. The accepted distinction
stays: useful destination questions belong in chat; internal company routing/mapping does
not. Batch intake and existing-order changes move out of the immediate sequence until the
owner returns to them. This revises the previously suggested next-work order, not their
accepted future scope. Real-model verification keeps the separate CR12 go-ahead.
The owner chose “Keep it offline for now” for the prepared three-message check (2026-11-16).
The fresh-summary confirmation is now code-owned; other-turn routing privacy instructions
are strengthened but not live-verified. Six regressions / 2,200 app tests / 97 playground
tests pass; no paid calls.

What the topic memory keeps for restarts (current topic, waiting notices, held messages,
drafts) is an implementation detail settled from the code.

## Open questions

1. ~~Urgent cases~~ — set aside by CR2.
2. ~~Coordination clocks~~ — settled by CR3.
3. ~~Drafts and retention~~ — settled by CR6 and CR7.
4. ~~A new menu choice mid-task~~ — settled by CR5.
5. ~~Coordination messages while the topic is elsewhere~~ — settled by CR4.
6. ~~Labels~~ — settled by CR8.
7. Topic memory contents — implementation detail (see CR8).

## Build order (CR-1 approved by the owner, 2026-11-15: “Yes, build CR-1”)

What exists: coordination has its own entry (`receive`, with reply-to and taps) and threads;
pickup has its own conversation; intake state is transient (in memory); `SQLiteOperationMemory`
stores conversations and messages but no workflow uses it. Nothing routes one incoming message
to the right work.

- **CR-1 Front door and topic memory — done 2026-11-16 (app `2161687`).** One entry for every incoming message. A per-person topic
  memory in SQLite (current topic, waiting notice). Rules in order: a menu choice (CR5 question
  when a task is unfinished); reply-to or tap → that message's topic; current order or pickup →
  that task; open coordination cases → the existing coordination entry; otherwise a fixed menu
  reply. Topic labels (CR8) on the front door's own messages. Intake, pickup and coordination sit
  behind small ports; tests use stand-ins. Code only, no model calls. Done when offline tests show
  each rule, the CR5 question, and that a restart keeps the current topic.
- **CR-2 Holding coordination for busy merchants — done 2026-11-16 (app `d44816e`); coordination labels per CR9 in app `2d90ccd`.** CR4 notice with Answer now / After this
  order, held messages released as one numbered message, CR3 clock start, CR8 labels on
  coordination messages.
- **CR-3 Drafts — done 2026-11-16 (app `261feb1`).** Persist unfinished intake state; CR7 auto-save, reminder, deletion; reopen a
  draft from the menu.
- **CR-4 Connect the real intake and pickup conversations and the playground** — CR-4a (playground page) built and live-checked 2026-11-16; CR-4b steps 1–3 implemented (state restore, application order turn, application task/timer).
  Step 2 and final step-3 live checks completed; CR14 findings and limits are recorded above.

## Related input — Moustafa's review notes (2026-11-15)

In `reply_attribution_research_2026-11-15.md`. Relevant here: topic labels and questions should
carry real-world anchors people remember (area, customer name, merchant), not only the order
number, and the router should receive them; one numbered message for several orders to the
same person; lean on reply-to and buttons; strict one-at-a-time queueing would build a backlog.
His note that Talabetak has a digital manifest could replace many coordination questions; that
belongs with T009.

## Options considered, not chosen

- Guessing the topic from the text (order numbers, a model's judgement): misses unmarked answers
  or adds model errors to order entry.
- WhatsApp forms for order entry: separates order entry from the chat, but replaces the
  free-text intake conversation.
- A second business number for coordination: clearest separation; the company's decision and
  cost.

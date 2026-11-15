# Front door live check (CR-4a, CR11) — 2026-11-16

Playground `/front-door`, `--live --synthetic-submission`, application `8551ac3`, model
`openai/gpt-6-luna` (Azure). Claude played the merchant with invented data. Coordination was
simulated (test button). Intake: 28 calls, USD 0.0157 reported (session 1: 8 calls, USD 0.0045;
session 2: 20 calls, USD 0.0112). Pickup: 3 turns on its own shared ledger (not separated).

## Session 1 — order, coordination question, Answer now, back, confirm

- Merchant: [menu: order]
- WASEL: “New order / طلب جديد” — “Please send the order details: customer, phone, address and price.”
- Merchant: “New order for Rami Haddad, 03 123456, Hamra, Bliss street, building 12, 2nd floor. Price 25 USD.”
- WASEL: “New order / طلب جديد” — “Got it—I’ve saved Rami’s order details. Is there anything else to add, or are these all the details?”
- [test button: coordination asks]
- WASEL: “An order needs your answer. You can answer now or after you finish.” (+ Arabic) [Answer now | After this order]
- Merchant: [tap: Answer now] → order saved as a draft
- WASEL: “SIMULATED - no real delivery / Order SIM-4001 · Invented Customer — delivery delay / Order SIM-4001: what has the customer told you about the delivery?”
- WASEL: “When you are done, tap below to go back to your new order.” (+ Arabic) [Back to my task]
- Merchant: “The customer says she was at work and wants it tomorrow after 5.” → routed to (simulated) coordination
- Merchant: [tap: Back to my task]
- WASEL: “Draft order from 15 Nov / مسودة طلب من 15 تشرين الثاني” — “Here is where you left off: Got it—I’ve saved Rami’s order details. Is there anything else to add, or are these all the details?”
- Merchant: “That's all the details.”
- WASEL: summary (Rami Haddad, +9613123456, Hamra, Bliss street, building 12, 2nd floor, 25 USD, 1 parcel) and “The order details have been reviewed, but the delivery location couldn’t be mapped to a route yet. Please review the full summary above and confirm it or tell me what to correct.”
- Merchant: “Yes, confirm.” → **no message reached the merchant** (bug, below); order topic closed.

## Session 2 (after the fix) — order, context-limit failure, save and start new, confirm, pickup

- Merchant: [menu: order] → WASEL: “Please send the order details: …”
- Merchant: “Order for Lina Saab, 70 555123, Achrafieh, Sassine square, Nour building, 4th floor. Price 40 USD. That's everything.”
- WASEL: “Thanks, I’ve saved the order details. Is the parcel bulky or heavy? If you’re unsure, you can say so.”
- Merchant: “No, it's a small box.”
- WASEL: “Thanks, I’ve saved “small box” as the parcel description. Is it normal-sized for delivery, or is it bulky or heavy? If you can’t classify it, just let me know.”
- Merchant: “Normal size.”
- WASEL: “Conversation context limit reached (51867 bytes; audit=True); no silent truncation. Export and start a new conversation.”
- Merchant: [menu: order] → WASEL: “You have an unfinished new order. Continue it, or save it as a draft and start the new order?” (+ Arabic) [Continue | Save and start new]
- Merchant: [tap: Save and start new] → WASEL: “Please send the order details: …”
- Merchant: “Order for Lina Saab, … Price 40 USD. One small box, normal size. That's everything.”
- WASEL: summary and “Your order details are saved, and the review is awaiting your approval. The geographic route/branch could not be matched and needs operations review; no order has been submitted. …”
- Merchant: “Yes, confirm.”
- WASEL: “SYNTHETIC COMPANY · The company confirmed your order. Official order number: SIM-309e…-000001”
- Merchant: [menu: pickup]
- WASEL: “Pickup request / طلب استلام” — “SIMULATED - no real pickup / Pickup request for Simulated playground merchant. Company records show 1 order(s) awaiting pickup: SIM-309e…-000001. Pickup address: Invented pickup street 1, Fixture Area Alpha. Reply yes to send this to the pickup team, …” (+ Arabic)
- Merchant: “Yes, ready after 3pm.” → WASEL: “Noted: ready after 3pm. Should I send the pickup request now?”
- Merchant: “Yes, send it.” → WASEL: “Done. Your pickup request was sent to the pickup team (reference a4c7bee4-…).”

## Findings

- **Routing worked as designed throughout:** menu choices, labels, the held question and notice,
  Answer now (draft saved, question released, timers restarted), a typed answer reaching
  coordination, Back to my task reopening the draft with its label, the continue-or-save
  question, and pickup start to finish.
- **Bug fixed during the run (playground wrapper):** the order flow adds its submission outcome
  only to the page view it returns, so the merchant got nothing after “Yes, confirm.”
  `front_door_host.py` now reads the returned view; session 2 shows the confirmation. Offline
  test added.
- **Order conversation (not routing):** a three-message order hit the playground's
  conversation context limit (51,867 bytes with the audit on), and the parcel-size question was
  asked twice. The front door passed the technical limit message to the merchant; a real channel
  should not show such text.
- Simulated coordination sends no acknowledgement after the merchant answers; the real
  coordinator would continue the case.

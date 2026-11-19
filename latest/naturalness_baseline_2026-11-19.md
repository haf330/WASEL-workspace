# Naturalness baseline — 20 real messages (2026-11-19)

Owner to rate each 1–5 (5 = sounds like a capable, friendly person) with an optional note.
Taken word for word from today's runs (S1, S4, S3 offline, load test SV64, play R168); the
test-only “SIMULATED …” line is removed. Scores are recorded below once given.

## 1. Order chat — to Merchant

```
New order / طلب جديد
Please send the order details: customer, phone, address and price.
```

## 2. Order chat — to Merchant

```
New order
Thanks, Karim Saad. What are the phone number, address, and order amount?
```

## 3. Order chat — to Merchant

```
New order
I’ve updated the price to 25 USD. Thanks!
```

## 4. Order chat — to Merchant (code-written summary)

```
New order
Full order summary
Customer: Rana Khoury
Phone: +12025550123
Original address: Synthetic Area Alpha, building A
Order price (excluding delivery charge): 25 USD
Parcels: 1
Parcel description: normal parcel

Confirm these details to proceed, or tell us what to correct.
```

## 5. Order chat — to Merchant

```
New order
Thanks. Please confirm the summary so I can proceed, or let me know if anything needs correcting.
```

## 6. Order chat — to Merchant

```
New order
Your order is saved. We will notify you when processing is complete.
```

## 7. Order chat — to Merchant

```
New order
The company confirmed your order. Official order number: SIM-64c5f55d75a94341926b6d009b67cb9c-000001 Choose from the menu for anything else.
```

## 8. Switching topics — to Merchant (busy in an order) (code-written)

```
An order needs your answer. You can answer now or after you finish.
```
Buttons: Answer now | After this order

## 9. Switching topics — to Merchant (code-written)

```
When you are done, tap below to go back to your new order.
```
Buttons: Back to my task

## 10. Pickup — to Merchant (code-written)

```
Pickup request / طلب استلام
Pickup request for Fixture Shop. Company records show 2 order(s) awaiting pickup: SIM-e59f54f5cc5d436894d8c3c3d53c684a-000001, SIM-e59f54f5cc5d436894d8c3c3d53c684a-000002. Pickup address: Invented pickup street 1, Fixture Area Alpha.
When will the orders be ready, and should we send a car or a motorcycle? You can also add anything else (extra packages, a different location), or say cancel.

طلب استلام لـ Fixture Shop. تُظهر سجلات الشركة 2 طلب/طلبات بانتظار الاستلام: SIM-e59f54f5cc5d436894d8c3c3d53c684a-000001, SIM-e59f54f5cc5d436894d8c3c3d53c684a-000002. عنوان الاستلام: Invented pickup street 1, Fixture Area Alpha.
متى ستكون الطلبات جاهزة، وهل نرسل سيارة أم دراجة نارية؟ يمكنك أيضاً إضافة أي شيء آخر (طرود إضافية، موقع مختلف)، أو اكتب إلغاء.
```
Buttons: Car / سيارة | Motorcycle / موتو

## 11. Pickup — to Merchant (code-written)

```
Pickup request / طلب استلام
Done. Your pickup request was sent to the pickup team (reference 97fd0833-6108-4a50-a301-8c46b71e6527).
Ready: ready at 3 pm. Vehicle: car.
```

## 12. Coordination — to Driver (first message: header and details check are code-written)

```
Order SIM-3f24b26daf3149499bdb151bfdcd5f64-000001 · Invented Customer — delivery delay / تأخير التوصيل
Order SIM-3f24b26daf3149499bdb151bfdcd5f64-000001: please check these details and tell us if anything is wrong. Customer: Invented Customer. Phone: 03 111222. Address: Invented street 5. Price to collect: 10 USD.

الطلب SIM-3f24b26daf3149499bdb151bfdcd5f64-000001: يرجى التحقق من هذه التفاصيل وإخبارنا إن كان فيها أي خطأ. الزبون: Invented Customer. الهاتف: 03 111222. العنوان: Invented street 5. المبلغ المطلوب: 10 USD.

Order SIM-3f24b26daf3149499bdb151bfdcd5f64-000001: What happened when you tried to deliver this order?

ماذا حدث عندما حاولت تسليم هذا الطلب؟
```

## 13. Coordination — to Driver

```
Order SIM-3f24b26daf3149499bdb151bfdcd5f64-000001 · Invented Customer — delivery delay
Order SIM-3f24b26daf3149499bdb151bfdcd5f64-000001: On those calls, did it ring with no answer, or was the phone switched off, busy, or out of service?
```

## 14. Coordination — to Driver

```
Order SIM-3f24b26daf3149499bdb151bfdcd5f64-000001 · Invented Customer — delivery delay
Order SIM-3f24b26daf3149499bdb151bfdcd5f64-000001: About what time did you make those two calls?
```

## 15. Coordination — to Merchant

```
Order SIM-3f24b26daf3149499bdb151bfdcd5f64-000001 · Invented Customer — delivery delay / تأخير التوصيل
Order SIM-3f24b26daf3149499bdb151bfdcd5f64-000001: please check these details and tell us if anything is wrong. Customer: Invented Customer. Phone: 03 111222. Address: Invented street 5. Price to collect: 10 USD.

الطلب SIM-3f24b26daf3149499bdb151bfdcd5f64-000001: يرجى التحقق من هذه التفاصيل وإخبارنا إن كان فيها أي خطأ. الزبون: Invented Customer. الهاتف: 03 111222. العنوان: Invented street 5. المبلغ المطلوب: 10 USD.

Order SIM-3f24b26daf3149499bdb151bfdcd5f64-000001: What has the customer told you about the missed calls or whether they could answer around 2 and 2:30 pm?
```

## 16. Coordination — to Driver

```
Order SIM-9b06e839a0cf432eb381a00a2e10fa97-000033 · Invented Customer — cancellation request
Order SIM-9b06e839a0cf432eb381a00a2e10fa97-000033: You said the calls were around 2 pm, but it is 10:45 now. When did those calls happen?
```

## 17. Coordination — to Driver (the last line is code-written)

```
Order SIM-9b06e839a0cf432eb381a00a2e10fa97-000002 · Invented Customer — cancellation request
SIM-9b06e839a0cf432eb381a00a2e10fa97-000002: The branch will arrange for you to try delivering the parcel again after 5 pm today. Thank you.

Will you do this? Please reply. / هل ستقوم بذلك؟ الرجاء الرد.
```

## 18. Coordination — to Branch Manager

```
Order SIM-9b06e839a0cf432eb381a00a2e10fa97-000002 · Invented Customer — cancellation request
SIM-9b06e839a0cf432eb381a00a2e10fa97-000002 — The driver replied: “I called the number on the order; it rang with no answer. I can try again after 5 pm today.”
```

## 19. Coordination — to Merchant (closing after the manager's decision)

```
Order SIM-d9687f02753a4e6b824654af12c9334d-000001 · Invented Customer — cancellation request
SIM-d9687f02753a4e6b824654af12c9334d-000001: The branch will arrange delivery at a later date. The case is closed on our side, and the branch will follow up if needed. Thank you.
```

## 20. Coordination — to Branch Manager (report)

```
Order SIM-d9687f02753a4e6b824654af12c9334d-000001 · Invented Customer — cancellation request / طلب إلغاء
WASEL report for order SIM-d9687f02753a4e6b824654af12c9334d-000001
Case: 7c4b856f-e8eb-4ab6-9d63-60ffe64685b4

The record and the merchant's rejection:
The company record shows step 1 Delayed (“will be delivered next time”) and step 2 Request Cancel (“Customer refused”); it lists the driver as holder. Rejecting the cancellation, the merchant wrote: “The customer did not refuse, they just asked for another day.”

The driver's account:
The driver confirmed the order details. They reported that the customer could not receive the order today and said “maybe next week.”

The customer's account:
The driver passed on that the customer said they cannot receive the order today.

Why it failed:
The driver reports the customer could not receive the order today; the merchant says they asked for another day, not refused. These accounts point to customer unavailability as the reason delivery failed.

This trip:
Ruled out today: the driver reports that the customer cannot receive the order today.

Requests made and their results:
None. WASEL asked questions and requested details confirmation, but made no request for someone to take an action.

Limits for the next step:
For a later delivery, the driver reports the customer said “maybe next week.” The merchant described the request only as “another day.”

What you need to decide:
The Branch Manager needs to decide the order’s next handling after the rejected cancellation. No fact requiring manager-only verification is identified.

Errors on the record:
- The merchant’s account indicates step 2’s “Customer refused” reason should be that the customer asked for another day. The record remains unchanged pending the Branch Manager’s approval.

Suggested next move:
Arrange a later delivery using the customer’s reported tentative “maybe next week” window; it is not a confirmed date.

What each person said:
- Merchant, rejecting the cancellation: "The customer did not refuse, they just asked for another day."
- Parcel holder, asked "What happened on this delivery, including what the customer said if you spoke with them?": "order details are correct, but the cutomer said they cannot receive the order today and said maybe next week"
- Merchant: "order details are correct"

Reply with what should happen.
```

## Scores (owner, 2026-11-19)

| # | Score | Owner's note |
| --- | --- | --- |
| 1 | 4 | |
| 2 | 3 | Say "Mr. Saad" or no name. "New order" should not appear on every message: only the first, separated by a clear space from the text. |
| 3 | 5 | |
| 4 | 5 | Automated message, no need to humanize it. |
| 5 | 5 | |
| 6 | 1 | With 7, should become one confirmation, sent only when the order reaches the company. |
| 7 | 1 | (see 6) |
| 8 | 5 | |
| 9 | 5 | |
| 10 | 1 | Too crowded. |
| 11 | 3 | "Pickup request / طلب استلام" should not be on every message. |
| 12 | 1 | Too crowded and confusing; make it structured. |
| 13 | 1 | |
| 14 | 4 | "delivery delay" again on every message. |
| 15 | 1 | Crowded, overwhelming. |
| 16 | 2 | Does not make sense; needs context. |
| 17 | 3 | |
| 18 | 4 | |
| 19 | 3 | |
| 20 | 1 | Long and crowded. |

Average 3.0. Order-chat model replies and the topic notices score well (4–5); code-built frames
(labels on every message, first coordination messages, pickup opening, the report) score 1–3.

**Message 16 context.** Load-test case 27 (scripted driver). The test script made the driver
say "I called the customer twice around 2 pm" while the simulated clock showed 10:45 in the
morning, so to the agent the calls were in the future; it asked to clarify. The reasoning was
right (the facts conflicted, a test-script fault), but the wording sounds like an accusation.

## Decisions from the ratings (owner, 2026-11-19)

- **NC6 Suggestions:** WASEL may make small suggestions to merchants and drivers, but never
  outside our rules: nothing that changes the order, the company record or a decision that is
  the Branch Manager's (date, address, value, return, cancel).
- **NC7 Topic label once:** "New order", "Pickup request" or the case label appears on the
  first message of a conversation only, separated by a clear space from the text.
- **NC8 One order confirmation:** "Your order is saved…" and "The company confirmed your
  order…" become one message, sent only when the order reaches the company.
- **NC9 Automated records stay as they are** (for example the order summary to confirm).
- **NC10 Structured first messages:** first coordination and pickup messages must be
  structured and easy to read, not crowded.
- **NC11 Names:** use a polite form such as "Mr. Saad" or no name. (In message 2 the name was
  the customer's, from "New order for Karim Saad", which the reply used to address the merchant.)
- **NC12 Both languages at first contact, readable:** while a person's language is unknown,
  messages stay in English and Arabic, laid out so each language is a clean, separate block.
- **NC13 NC7 covers every case label**, including "cancellation request".

## Step 1 built — 2026-11-19

Labels once (order chat, pickup, coordination; repeated on results after a topic closes and on
every message while a person has several open cases); structured bilingual first messages with
a "— — —" separator; one order confirmation when the company has the order; replies in English
or Arabic only (Arabizi gets Arabic); no addressing the merchant by the customer's name.
**Revises** the coordination rule that every message names its order number (store and
`check_outgoing`): now the person's first message about a case must name it. Offline: 2,494
tests, S1–S4 pass. Not yet checked with real models.

## Steps 2–3 built and the paid check — 2026-11-19

App `86717ef` and `1c37eef`: shared coordination voice (`prompts/voice.md`, small suggestions
within the rules), short manager report with the full one on "details" (no model call).
Paid runs once each: **S1 8/8, S3 5/5, S4 7/7** (S4 ended in an agreed attempt after 5 pm).
An earlier S4 stopped because OpenRouter's model route check returned 404 for a few minutes
(external), and a second failed on two runner faults now fixed: the scripted merchant answered
the topic notice instead of the case question, and the script's "2 pm" call times were in the
future of the 10:00 test clock (now 9 and 9:30 am). Not yet seen live: the short report and the
"details" reply (S4 ended in an agreement, not a report). 2,495 tests pass.

## Live check of the short report, and two fixes — 2026-11-19

R172 (owner "Yes, run it"): the short report reached the manager, "details" returned the full
report with no model call, and the decision was passed on. It showed a double greeting and
closings saying "The case is closed on our side". Fixed in app `c8b88fd` (owner "Yes, fix both"):
a greeting at the start of written text is dropped when code adds WASEL's greeting; closings end
politely without case language. R173 confirmed both. Still open from R172 and R168: the agent
reports without asking the merchant what the customer said (parked coordination item).

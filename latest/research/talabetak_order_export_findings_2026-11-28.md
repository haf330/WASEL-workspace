# Talabetak September 2026 order export — findings (aggregates only)

haf330's session, 2026-11-28. Source: Talabetak's export of all 38,322 orders created
1–30 September 2026 with 306,036 status steps (extracted 2026-11-27; every order had
finished by then). The export holds personal data and stays outside both repositories.
This note holds only counts, shares, reason labels and branch names. Every figure is an
association, not a cause.

## 1. The shape of the month

- 38,322 orders, about 1,280 a day. 90.5% delivered (including exchanges), 9.5% cancelled or returned.
- 18.5% had at least one Delayed step (about 236 orders a day); 10.3% had a Request Cancel
  (about 132 a day).
- Delays alone almost always end well: delayed orders with no cancel request were 99.6% delivered.
  Orders with a cancel request were 8.5% delivered. **Nearly every failed order passes through
  a cancel request**, so the cancel request is the point of no return.
- Each extra failed attempt lowers the odds: the attempt after a first delay delivered 46% of the
  time, after a second 27%, after a third 21%.
- Sunday is quiet (about a fifth of a weekday's delays and deliveries).

## 2. Who records what

- Delayed: recorded by the driver (99.6%). Only 27 by a Branch Manager.
- Request Cancel, Cancel Confirmed, Canceled: recorded under a system holder ("Virtual Driver"),
  by about 20 staff accounts. No step was made by a merchant account.
- **A merchant's rejection is not a status.** It shows as a Request Cancel with no Cancel
  Confirmed, after which the parcel is booked back "In Warehouse" and dispatched again. 335 orders
  (8.5% of cancel requests) went this way; 334 were then delivered. No rejection text is in the export.
- 15.5% of cancel requests had no earlier delivery attempt (the parcel was still in a warehouse).
  These look like merchant- or office-started cancellations (M97 says WASEL skips those).

**Delivered updates, checked 2026-12-02.** Of 33,284 `Delivered` steps (excluding
`Delivered & Return`), 31,479 (94.6%) name the driver holding the parcel as the updater.
Of 636 `Delivered` steps immediately following `Delayed` in the same order history, 612
(96.2%) name the same driver as the holder on both steps and the updater on `Delivered`.
The check sorts by `step_no` within `order_id`, requires the `Driver` holder role and compares
nonblank `assigned_by` and `actor_name` after normalizing Unicode, case and whitespace. The export
identifies the updater but has no entry-channel field. The owner described driver-app updates
appearing directly in Talabetak's system in [M142](../stage4_coordination_discussion.md#m142--flexible-timings-from-peoples-words-within-working-hours-direction-2026-11-19).

## 3. Real timeline (for grounding stories)

- Delays happen 07:00–23:00, peak 13:00–17:00. Cancel requests are entered mostly 09:00–11:00
  and 16:00–20:00.
- After a delay, the parcel is booked back into the warehouse the same day 61% of the time
  (around 15:00 on average) and otherwise the next morning.
- The cancel request comes on average **20 hours after** a delay with the same reason, usually the
  next day, never minutes later. 46% of cancel requests come within a day of the first delay.
- Cancel request to Cancel Confirmed: 45 hours on average; 14% under 6 h, 24% 6–24 h, 30% 1–2 days,
  19% 2–3 days, 13% over 3 days. The return to the merchant follows about 4 days after confirmation.
- Rejected cancellations: next dispatch about 60 hours after the request, delivery about 100 hours after.
- Next attempt after a delay: 1.5–2 days later for postpone and no answer, 3–4 days for refusals.
- Delivered orders that had a delay took 5.2 days from pickup (2.4 without a delay); 44% were
  delivered within 2 days of the first delay, 5% after more than a week.
- Long silences: 4,343 orders had a gap over 72 hours between steps while still open, most often
  while "To Be Delivered" with a driver (937 gaps), "In Return" (889), in a warehouse, or at
  Request Cancel (299).

## 4. Reasons as the system writes them

First delay reason, share of delayed orders, and how often the order was then delivered:

| First delay reason (exact label) | Orders | Delivered | Later cancel request |
| --- | --- | --- | --- |
| Request Postpone طلب تأجيل | 2,083 (29%) | 80% | 22% |
| No Answer لم يرد | 1,586 (22%) | 52% | 53% |
| لا يريد الاستلام - Cancel By Customer | 1,004 (14%) | 7% | 96% |
| سيتم توصيله في المرة الثانية | 585 (8%) | 85% | 16% |
| Transfer تحويل لمنطقة اخرى | 535 (8%) | 85% | 16% |
| Wrong Number رقم غلط | 240 | 43% | 75% |
| Not Ordered مش طالب | 209 | 26% | 86% |
| Not Available غير موجود | 142 | 60% | 45% |
| Wrong Item الطرد خطأ | 96 | 5% | 95% |
| Specific Time طلب توصيل بوقت محدد | 91 | 69% | 34% |
| لم يرد اكثر من مرة | 90 | 18% | 91% |
| Duplicate مكرر | 81 | 10% | 94% |
| No Whatsapp - لا يوجد واتس اب | 73 | 51% | 64% |
| URGENT/Wrong Price سعر خطأ | 39 | 49% | 72% |
| يريد فتح الطرد / طلب فتح الطرد | 59 | 24% | 83% |
| Numerous Postpone تأجيل أكثر من مرة | 32 | 56% | 47% |
| Change Address تغيير عنوان | 24 | 75% | 29% |

Rarer labels: By Customer Service Dep. بعلم قسم خدمة الزبائن, Late Order تأخير, Missing Item
الطرد غير مكتمل, No Reason لا يوجد سبب, Block - رقم محظور, Damage طلب مكسور, and
لا نستطيع الوصول الى المنطقة بسبب الحرب (area unreachable because of the war).

Cancel request reasons: Cancel By Customer 47%, لم يرد اكثر من مرة (no answer several times) 28%,
Wrong Number 6%, Numerous Postpone 5%, Not Ordered 5%, Duplicate 3%, By Customer Service 3%,
Wrong Item 2%. The request often escalates the delay's reason: "No Answer" becomes "no answer
several times" (644 cases), or "Cancel By Customer".

## 5. Which cases WASEL could save, and when

- Failed orders by first delay reason: 1,742 "soft" (reach, time or number: no answer,
  postpone, wrong number, not available, no WhatsApp, specific time, transfer); 1,129 "hard"
  (refusal, wrong item, duplicate, damage); 227 middle (not ordered, price, wants to open);
  550 with no delay at all. The soft group is about 58 orders a day, 4.5% of all orders.
- **68% of soft-reason cancel requests came after a single failed attempt.** The window to step
  in is the roughly 20 hours between that first delay and the cancel request.
- A corrected number helps: orders tagged "Number Correct تم تصحيح الرقم" (368) were 82% delivered,
  against 43% for orders whose first delay was Wrong Number.
- Hard reasons rarely end in delivery (5–10%). There WASEL's value is a fast, correct cause and a
  quick decision, not a rescue.
- Changing the hour of the next attempt after "No Answer" showed no clear gain (56–62% either way).
- Signals for a report: a customer with an earlier failed order this month was 63% delivered
  (459 orders) against 90% for first orders; merchants with 100+ orders ranged from 1% to 51%
  cancel-request rate. Repeat customers are uncommon (about 11% of orders).

## 6. Branches and places

- Current branch of the order (`in_branch`): Ein Remene, Tripoli, Beirut Main, Riyaq, Ghaziyeh,
  Zouk, Jiyeh. Cancelled parcels end in the first three, so use the warehouse instead.
- Delivering warehouse (last warehouse before the first attempt), orders and delivered share:
  Ein Remene 7,882 (93%), Beirut 5,911 (87%), Tripoli 5,733 (89%), Riyaq 5,677 (89%),
  El Nabatieh 4,777 (93%), Keserwan 3,318 (94%), Chouf 2,503 (90%), Tripoli 1 (89%), Sour (few).
- Delivery cities (pricing zones) include Beirut, Tripoli, Sour, Alley, Riyaq, Chouf, Keserwan,
  Maten, Jbail, El Nabatieh, Bchamoun - Aramoun.
- Order conditions: "no opening ممنوع فتح الطرد" on 43% of orders, fragile on 21%, exchange on 4%.
  Map links on 0.7%. Amount to collect is in USD on 95% of orders, LBP only on 0.1%, both on 10,
  and blank on 4.6%.

## 7. Against our stories and simulator (app `ad0049f`)

- Story reason labels are made-up English ("No Answer" 35 steps, "Customer not at address" 11,
  "Customer refused" 6, "will be delivered next time" 5, "Wrong Number" 4, "Numerous Postpone" 3,
  "Address not found" 1, "Other" 1). The real system writes bilingual labels; "Address not found"
  and "Other" do not exist, and "Customer not at address" is "Not Available غير موجود".
- The most common real reason, Request Postpone, is in no story. Also missing: Transfer to another
  area, Not Ordered, Wrong Item, Duplicate, wants to open the parcel, No WhatsApp, Specific Time.
- Stories put the cancel request minutes after the delay (for example 40 minutes) and give it a
  driver holder. In the record it comes about a day later under the system holder, and a rejection
  shows as the parcel back in the warehouse.
- Cast branches are Beirut, Jounieh, Zahle, Saida and Tripoli. Real branches are Beirut Main,
  Ein Remene, Tripoli, Riyaq, Ghaziyeh, Zouk and Jiyeh.
- 18 of 47 stories start from a rejected cancellation. In the month there were about 11 rejected
  cancellations a day against about 236 delays and 132 cancel requests.

## 8. What the export answers among the open Talabetak questions

- **Answered:** the record has every step with status, detail, holder role, assigner, time and
  reason, plus delay, dispatch and cancel-request counts (T009 order history). Cancel requests
  can come before any attempt (15.5%). The full lists of statuses and observed reasons are above.
  The amount's currency is a separate USD or LBP column. Phone corrections happen (Number Correct
  tag). Customers do ask for a specific time and a change of address (reason labels exist).
- **Partly answered:** who requested a cancellation is not recorded directly, but a cancel request
  after a driver's delay with the same or an escalated reason is a good sign of a driver request.
  The rejection exists only as the absence of Cancel Confirmed and a return to the warehouse.
- **Still open:** the merchant's rejection text, who lifts a cancel request, the exact 72-hour
  rules, and the driver's access to the customer's number.

## 9. Proposals (awaiting owner approval, in priority order)

Each step needs the owner's yes before any story, simulator or product change. Moustafa's seven
stories are left to him.

1. **Real reason labels.** Use the exact bilingual labels in story steps and the simulator, and
   map ours: "Customer not at address" → Not Available غير موجود, "Customer refused" →
   لا يريد الاستلام - Cancel By Customer, "will be delivered next time" →
   سيتم توصيله في المرة الثانية, "No Answer" → No Answer لم يرد. Replace "Address not found"
   and "Other", which the system never writes.
2. **Real timeline.** Cancel request about a day after the delay, under the system holder, with
   the parcel back in the warehouse first; a rejection shows as the parcel back "In Warehouse"
   and dispatched again.
3. **Real branch names in the cast.** Beirut Main, Ein Remene, Tripoli, Riyaq, Ghaziyeh, Zouk,
   Jiyeh, with real warehouse names (Keserwan, Chouf, El Nabatieh, Sour) where a story needs one.
4. **New stories for the biggest gaps:** Request Postpone that becomes Numerous Postpone (the most
   common reason); Not Ordered (someone else in the household ordered); Wrong Item or Duplicate
   (a merchant mistake: fast correct report, not a rescue); wants to open a no-opening parcel;
   No WhatsApp; a Transfer to another area. Each fills a gap in `benchmark_dataset.md`.
5. **When to step in (product decision).** Do not chase every delay: 99.6% of delays without a
   cancel request end delivered. Step in after a first delay with a risky reason (No Answer,
   Wrong Number, Not Ordered, No WhatsApp, Numerous Postpone) or any second delay, inside the
   roughly 20 hours before the cancel request.
6. **Speed as a measure.** Rejected cancellations waited about 60 hours for the next dispatch, and
   confirmations about 45 hours. Add time to an agreed plan to the scorecard, and treat a parcel
   silent over 72 hours with a driver as a clock case.
7. **Update the Talabetak questions** with what section 8 answers, so the next round asks only
   what is still open.
8. **Report signals (later):** an earlier failed order for the same customer, the merchant's
   cancel rate, and the "Cancel Order" tag, as context for the manager, labelled as associations.

**Proposals status (2026-11-28, after the owner's "finish the list"):** 1 labels done; 2 timelines
done; 3 branch names done; 4 new stories done as drafts (six, not approved or played); 5 when to
step in done (48-hour quiet watch, app `cfb4132`); 6 speed done (reported only, app `55aab7d`);
7 Talabetak questions done; 8 report signals open (no data in WASEL's order reads; asked in T009).

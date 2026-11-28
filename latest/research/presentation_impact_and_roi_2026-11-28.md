# Presentation impact, unit economics and triage backtest — September 2026 (aggregates only)

Moustafa's session, 2026-11-28. Source: Talabetak's September 2026 export (`orders` 38,322,
`order_events` 306,036, `merchant_payment_lines` 38,540), joined locally in ignored `scratch/`.
No row, ID, name, phone, address, link or note is in this file. Every figure is an association
in one month, not a cause. Companion to `talabetak_order_export_findings_2026-11-28.md`.

## The main point

Talabetak already handles most exceptions by hand, and handles them well. 68.6% of orders
whose first delay had a soft reason were still delivered. 334 of 335 rejected cancellations
were delivered. So the data does not support selling WASEL as a rescue engine. It does
measure the size of the manual work WASEL could take over: about 163–268 coordination episodes
a day. The model cost of WASEL is small: about USD 73–121 a month at USD 0.015 a case. The
data cannot price the staff time involved, because no call, message or minute is recorded.
That number has to come from Talabetak.

## 1. What "failed" means in this export

- A failed order is one with a `Canceled` step: **3,648** (9.5%). The other **34,674** were
  delivered.
- Status `Returned` (3,900) is not the same thing. 1,292 of those are delivered exchanges:
  `Delivered & Return`, then the item goes back. Also, 1,040 orders now in status `Paid`
  were cancelled ("Return After Paid" on prepaid accounts). The brief uses 3,648.
- Soft-reason failures (first delay was no answer, postpone, wrong number, not available,
  no WhatsApp, specific time, transfer or similar reach/time reasons): **1,742**. Hard:
  1,129. Middle: 227. No delay before the cancel: 550. These match the earlier findings.

## 2. Monthly financial stakes (USD)

The merchant is owed nothing on a failed order. The invoice product price for the 3,648 is
USD −49, with USD −2,060 in prepaid adjustments. Talabetak charged only USD 91 in delivery
charges on them. "Expected" delivery charge is each merchant's median charge on its
delivered orders (overall median USD 3.00, mean USD 2.79).

| Group | Orders | Amount to collect (COD) | Merchant sale value (COD − expected charge) | Delivery charge forgone by Talabetak |
| --- | ---: | ---: | ---: | ---: |
| Delivered (reference) | 34,674 | 1,363,704 | 1,277,208 | 96,605 charged |
| (a) All failed | 3,648 | 108,734 | 100,738 | 8,012 |
| (b) Soft-reason failed | 1,742 | 50,137 | 46,385 | 3,737 |
| (c) Soft, cancel after a single attempt | 858 | 24,963 | 23,120 | 1,840 |

- Median COD: USD 25 on delivered orders and USD 21 on failed ones.
- (c) is soft failures with exactly one Delayed step before the first `Request Cancel`. That
  is 49% of soft failures. The earlier study's 68% counted cancel requests rather than
  orders. From that one delay to the cancel request: median 21.2 h, mean 32.7 h.
- Talabetak's own revenue at stake is small: about USD 8k a month in delivery charges. The
  larger amount, about USD 100k, is the merchants' lost sales.

## 3. Observed recovery benchmarks (the manual baseline)

- **Corrected numbers.** 368 orders carry the `Number Correct تم تصحيح الرقم` tag; 82.1% were
  delivered. Orders whose first delay was `Wrong Number` and that were corrected: 91, 83.5%
  delivered. Not corrected: 168, 21.4% delivered. Correction is strongly associated with
  delivery, but the tag may be added only when a correct number was found.
- **Rejected cancellations.** 335 orders had a `Request Cancel` with no `Cancel Confirmed`.
  334 were delivered. From the request to the next dispatch: median 50 h (mean 60 h). To
  delivery: median 94 h (mean 100 h). The process already saves these; the room is speed.
- **Soft first delays.** 5,548 orders had a soft first delay; 68.6% were delivered by hand.
- **Silent gaps over 72 h** (no step while the parcel is not yet delivered or returned):
  3,885 orders, 4,298 gaps. In warehouse: 1,553. `To Be Delivered` with a driver: 940
  (median gap 80 h; 82.9% of those orders were still delivered). In return: 646. Not yet
  picked up: 383. At `Request Cancel`: 305. After `Delayed`: 181. 2,868 orders had such a
  gap while active (after pickup and before the cancel was confirmed).

## 4. Manual workload that is recorded

- **Per day (30-day average):** 307 Delayed steps, 143 cancel requests, 121 cancel
  confirmations, 122 cancellations, and 89 re-dispatches after a delay.
- **Who enters them:** Delayed steps come from 95 driver accounts. Cancel requests come
  from 20 staff accounts, and the top five enter 70%. Confirmations come from 7 accounts,
  and the top five enter 99.9%. A few people do the cancellation desk work.
- **Steps per order (median):** clean delivery 6; delayed then delivered 10; rejected
  cancellation 13; failed 16. The 7,683 exception orders carry about 56,500 recorded steps
  a month beyond the clean six.
- **Not recorded:** the calls and messages behind each step, how long they take, and who
  makes them. So this brief gives **no USD labour saving**. WASEL would not remove recorded
  steps either: drivers still record delays and staff still record cancellations. What WASEL
  could absorb is the unrecorded follow-up around them.

## 5. Trigger triage backtest

The backtest replays September's timeline under two rules:
- **(i) Every delay.** Every Delayed step, every rejected cancellation, and every 72-hour clock.
- **(ii) Proposal 5 triage.** A first delay with a risky reason (No Answer, Wrong Number,
  Not Ordered, No WhatsApp, Numerous Postpone), any second delay, rejected cancellations and
  72-hour clocks.

Replay assumptions:
- One case per order. It opens at the first trigger and closes at the first Delivered,
  Cancel Confirmed, Canceled or Returned step. A rejected cancellation stays open until
  delivery. Each case lasts at least 1 h and at most 7 days.
- A rejection is dated at the first step after the cancel request.
- Clocks count only active silence (section 3).
- Load is measured per delivering warehouse, which stands in for a branch.

| | (i) Every delay | (ii) Triage |
| --- | ---: | ---: |
| Cases opened in September | 8,034 | 4,875 |
| Cases per day (Mon–Sat) | 268 (288) | 163 (168) |
| Opened by: delay / rejected cancel / 72 h clock (orders, overlapping) | 7,081 / 335 / 2,868 | 3,164 / 335 / 2,868 |
| Cases on orders delivered with no cancel request | 59% | 55% |
| Soft failures (1,742) reached before the cancel request | 98.7% | 87.4% |
| — by delay triggers alone | 98.5% | 83.7% |
| Single-attempt soft cancels (858) reached by delay triggers | 99.1% | 69.1% |
| Median time from first case to cancel request | 65 h | 45 h |
| Median case length | 53 h | 49 h |
| Peak open cases, busiest warehouse (Beirut) | 277 | 184 |
| Mean daily peak: Beirut / Tripoli / Riyaq / Ein Remene | 196 / 154 / 138 / 108 | 120 / 88 / 87 / 64 |
| OpenRouter spend at USD 0.015 a case (3× for long cases) | USD 121 (362) | USD 73 (219) |

- **Open cases are WASEL's load, not the manager's.** The export has no manager reports,
  so the number of cases needing a Branch Manager decision is not measured.
- **Triage cuts about 40% of cases** and still reaches 87% of soft failures in time. It
  misses 284 soft failures. 111 start with `Request Postpone طلب تأجيل` and 66 with
  `لم يرد اكثر من مرة`, a label not on Proposal 5's list. (Corrected the same day: an earlier
  version said "most" were postpones.) The postpone study,
  [postponed_deliveries_2026-11-28.md](postponed_deliveries_2026-11-28.md), finds that a
  postpone clock is not justified, and that adding that label is.
- **Most cases duplicate work that already succeeds.** More than half of the cases under
  either rule are on orders Talabetak delivered with no cancel request. On those, WASEL's
  value can only be the follow-up workload or speed, not the outcome.
- **Source of the USD 0.015.** It is the per-case figure given for this brief. It matches
  one recorded coordination play (R198, 25 calls, USD 0.0154). Hosting, WhatsApp fees and
  development are excluded.

## 6. Net monthly ROI: break-even first, then sensitivity

The figures here are Talabetak's delivery charge only, using the triage rule (ii). Each
extra delivery would earn the mean forgone charge of a soft failure, USD 2.15.

- **Break-even:** 34 extra deliveries a month at USD 0.015 a case (2.2% of the 1,522 soft
  failures reached), or 102 at USD 0.045 (6.7%).
- **Sensitivity on top of the manual baseline.** No evidence supports any of these rescue
  rates. The 1,742 failed even after manual handling.

| Rescue of the 1,522 reached | Extra deliveries | Talabetak charge | Net at USD 0.015 | Net at USD 0.045 | Merchants' sales |
| --- | ---: | ---: | ---: | ---: | ---: |
| 10% | 152 | +327 | +253 | +107 | +4,053 |
| 20% | 304 | +653 | +580 | +434 | +8,105 |
| 30% | 457 | +980 | +906 | +760 | +12,158 |

Limits:
- A re-attempt costs driver time, and that cost is not in the data.
- The merchants' sales are their value, not Talabetak's.
- The decision does not turn on model cost. It turns on staff time per episode and on
  speed: 50 h to re-dispatch a rejected cancellation, and 940 driver-held gaps over 72 h.

**Ask Talabetak:**
- Minutes of follow-up per delay, cancel request and rejected cancellation, and who does it.
- Whether a faster re-dispatch is worth money to them or to merchants.

## 7. Loop 2 schema facts for the agent rework (no adapter code)

1. `status = "Picked Up"` is a container. Location is in `detail`: `In Warehouse <warehouse>`,
   `To Be Delivered` (with a driver), `In Transit`, or `In Return`. Read `detail`, not only
   `status`.
2. A failure is a `Canceled` step (detail `Merchant Cancel`). `Returned` also ends delivered
   exchanges (`Delivered & Return`, 1,292), and `Paid` is merchant settlement, even after a
   cancel (1,040).
3. Cancel flow: `Request Cancel` → `Cancel Confirmed` → `Canceled`, under the `Virtual Driver`
   office holder. A rejection has no status; it is a `Request Cancel` with no confirmation,
   then back to `In Warehouse`.
4. Reasons appear only on Delayed, Request Cancel and Canceled steps, as exact bilingual
   labels. `actor_role` is the holder's role and `assigned_by` the user who entered the step.
   Times are Lebanon local, to the minute.
5. `order_conditions` is `; `-separated: `ممنوع فتح الطرد` 43%, `الطرد قابل للكسر` 21%,
   `Exchange يوجد بدل` 4%, `مسموح فتح الطرد` 3%.
6. `tags` is `; `-separated, on 17% of orders: `Resend اعادة الارسال` 5,996,
   `Cancel Order الغاء الطلب` 1,862, `Number Correct تم تصحيح الرقم` 368,
   `Urgent مستعجل` 11.
7. `order_size` is a weight band: 1X = 1–5 kg (95.8%), 1.5X = 5–15, 2X = 15–25, 3X = 25–40,
   4X = 40–80, 5X = 80–120, 6X = 120–140. Stray `7x` and `9x` values exist.
8. `edited_by_merchant` and `edited_by_staff` (8.6% each) are booleans for a price edit after
   creation. There is no `originally_submitted` snapshot, so WASEL must keep its own record of
   what was first submitted.
9. COD (`cod_amount_*`) includes the delivery charge. USD and LBP are separate columns and are
   never converted. Product price and delivery charge exist only once an order is on a merchant
   invoice (`merchant_payment_lines`, with `price_adjustment` and `prepaid_difference` lines).
10. Order-level counters (`dispatch_count`, `delay_count`, `request_cancel_count`) and the
    first and last timestamps duplicate what the events hold. Prefer the events for
    timelines, and use the counters as checks.

# What happens after a Talabetak delivery exception?

September 2026 operational evaluation for WASEL · 28 November 2026

## 1. Reconstructing the workflow

**What the data establishes.** The cohort is all 38,322 orders **created** in September. Their 306,036 event rows extend to the 27 November extraction. Monthly totals below describe that cohort's histories, including later work. They are not counts of actions performed during September. Each order has one unique order key and at least one event. Every event ID is unique and joins to one order. The workbook's README, orders and order_events sheets supply the source definitions. Workbook SHA-256 starts `0ac70de28dcc945c`.

Events were read in exported `step_no` order, using Lebanon local minutes for elapsed time. All orders start at step 1. No step number repeats within an order and elapsed time never goes backward. There are numbering gaps on 130/38,322 orders and tied adjacent minutes on 21,580/38,322. The sequence orders the entries within a minute. It cannot establish how much time an observer had to respond. Order-level event counts match all 38,322 histories. Delay counters differ from counted Delayed events for 73/38,322. Counts here use events. Warehouse names, free text, identifiers, account names and absolute times are suppressed. Each lettered history is one actual order. Arrows connect selected recorded steps and times are hours relative to the named anchor, rounded to 0.1 h unless stated otherwise. Examples illustrate counts calculated on the full cohort.

| Events anywhere in the history | All orders | Delivered or Delivered & Return event | Canceled event |
|---|---:|---:|---:|
| Neither delay nor request | 30,651 | 30,639 | 12 |
| Delay, no request | 3,710 | 3,697 | 13 |
| Request, no delay | 590 | 52 | 538 |
| Both | 3,371 | 286 | 3,085 |
| **Total** | **38,322** | **34,674** | **3,648** |

All histories have exactly one of these two outcome *types*. A terminal accounting or return status answers a different question. Of 3,900 orders whose summary says Returned, 1,292 have a delivery event. Of 9,906 whose summary says Paid, 1,040 have a Canceled event. Order B below illustrates an exchange completing both legs.

| Decision point | Next observed movement | Interpretation at that moment |
|---|---|---|
| First Delayed (7,081 orders) | Immediate next row is a warehouse entry on 6,292/7,081. Looking through custody and accounting rows to the next delay, request, cancellation or delivery gives 3,187 deliveries (134 exchanges), 2,394 requests, 1,492 further delays and 8 cancellations. | A failed attempt is evidence of a problem then. The 3,697/3,710 deliveries among delayed orders *later known* to have no request cannot be used to pick which current orders to ignore. |
| First Request Cancel (3,961 orders) | Next row is confirmation on 3,351, warehouse on 560, another request on 25 and Paid on 25. A previous delay exists on 3,347. Of the other 614, 359 have a preceding explicit To Be Delivered entry. | “No recorded prior delay” is identifiable. A prior dispatch can exist without a recorded delay. The requester’s identity and private reason for choosing cancellation remain unknown. |
| Last delay before the first request (3,347 orders) | Median gap 19.1 h, middle half 2.6–36.3 h. 376/3,347 gaps are under one hour and 7 are in the same minute. With identical recorded reasons, 232/1,830 are under one hour and 5 are in the same minute. | A next-day horizon describes some orders. A “never minutes later” rule or guaranteed time to intervene fails on the source events. |
| All request entries (4,285 on 3,961 orders) | Immediately followed by confirm on 3,607, warehouse on 615, request on 35, Paid on 25, and one each by dispatch, delivery or delay. Among the 615 warehouse transitions, 358 occur on orders later delivered and 257 on orders later canceled. | Warehouse re-entry supports a custody update. An explicit merchant response, the authority to retry and the next action need separate evidence. These are event-weighted counts. |
| Repeated requests | 288/3,961 requested orders have multiple entries (254 twice, 32 three times, two four times). Of 335 orders with a request and **no confirmation anywhere**, 334 delivered and one canceled. Among 3,626 with both request and confirmation, four later delivered. | Selecting the 335 requires looking to the end of the order. It misses prior release/re-request cycles and supplies neither the time nor the existence of a merchant rejection. |

**Anonymized histories**

- **A · first failed attempt.** Not Ordered delay at 0 → warehouse +3.4 → customer-cancel request +24.4 → confirmation +26.5 → cancellation +48.4 → return +346.5. The reported reason changed. The export supplies no explanation from the customer.
- **B · exchange.** Postpone delay at 0 → two warehouse entries +7.5 → Delivered & Return +63.1 → Paid +98.7 → In Return +100.0 → Returned +266.2. There was a delivery and a physical reverse leg.
- **C · rapid continuation.** Repeated-no-answer delay about 0.1 h before request → warehouse → request at 0 → warehouse +0.1 → delivery +0.7. The entry sequence is compatible with a resumed order. Nobody's approval or message is recorded.
- **D · more than one cancellation cycle.** First request at 0 (numerous postponements) → warehouse +22.2 → customer-cancel delay +46.6 → warehouse +46.8 → second request +46.9 → confirmation +70.9 → cancellation +71.5. Earlier warehouse re-entry and ultimate cancellation coexist.
- **E · no usable lead time in the recorded minute.** Dispatch, customer-refusal delay, warehouse entry and request in the same minute → confirmation +19.1 → cancellation +21.7. Count this as zero observable warning at minute resolution.
- **F · no request or delay.** Dispatch −77.1 → warehouse −48.5 → cancellation at 0 → In Return +20.9 → Returned +47.3. The export includes 25/3,648 canceled orders with no request ever, including 12 without a delay.
- **G · confirmation followed by delivery.** Refusal request at 0 → warehouse +19.5 → postpone delay +75.0 → another request +117.2 → confirmation +206.4 → warehouse +229.8 → delivery +238.3. A later authenticated event can supersede an apparently terminal branch. No reversal cause is recorded.

**Reasonable inference.** Talabetak commonly records warehouse movements between a problem and its next disposition. The order, the request episode and a party's decision are different units. A controller that treats them as interchangeable will sometimes close a case or contact someone on the basis of stale information.

**Unknown.** Physical attempts without a corresponding entry, exact live event availability, company overrides, who talked to whom, the initiator behind the recording account, and what would have happened under another policy. “Manual baseline” in this report means the observed Talabetak process, which may include automated work.

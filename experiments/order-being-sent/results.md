# Changes kept while an order is being sent — live check (2026-11-24)

App `25289b2`, real order model for the change chat only (the new order was confirmed with
the free scripted chat), simulated company. One try each. 7 paid calls, USD 0.0032 reported,
cap USD 0.10. Data invented.

| Chat | Result |
|---|---|
| en-created | Clean: kept change shown with "(was: …)" and the full summary right after the result; yes → Done; company price 30 |
| ar-created | Mechanism clean (change chat started with her kept words, in Arabic). The model asked which price she meant instead of changing it: "مش 20" read as a conflict |
| en-not-created | Clean: refusal, then the added line; no model call; change closed |

Finding: "السعر صار 35 دولار مش 20" ("the price is now 35 dollars, not 20") got a
clarifying question; the 23 Nov chat "صار السعر 35 دولار" without "مش 20" changed the price.
English "30 dollars now, not 20" worked. One try only. This is the ordinary change chat's
reading, not the kept-change path. Its reply also added "لا يمكن تعديل تفاصيل أخرى للطلب هنا"
("no other details of the order can be changed here"), which nobody asked.

Before this run, the offline dry run found that a failure in the first change turn lost the
kept words; fixed in app `25289b2` with a test, before any paid call.

## en-created — English: price change kept while the order is sent; created

**Merchant:** [menu: change]

**WASEL:**

```text
Order change

Which order do you want to change?

أي طلب تريد تعديله؟

1. Rana Khoury · Synthetic Area Alpha, building A · USD 20 · being sent · قيد الإرسال
```

**Merchant:** the price is 30 dollars now, not 20

**WASEL:**

```text
Please pick the order from the list first.

يرجى اختيار الطلب من القائمة أولاً.

1. Rana Khoury · Synthetic Area Alpha, building A · USD 20 · being sent · قيد الإرسال
```

**Merchant:** 1

**WASEL:**

```text
The order for Rana Khoury is still being sent. I've kept your change and will show it to you for a Yes once the company has the order.

طلب Rana Khoury لا يزال قيد الإرسال. احتفظت بتعديلك وسأعرضه عليك للموافقة عندما تستلم الشركة الطلب.
```

**Worker:** [worker: order result]

**WASEL:**

```text
New order

Your order is confirmed. Order number: SIM-73887eb6c95f4f4191b10e49f6f67898-000001
Choose from the menu for anything else.
```

**WASEL:**

```text
Here is the order for Rana Khoury as it is now:
Customer: Rana Khoury
Phone: +12025550123
Address: Synthetic Area Alpha, building A
Price: 20 USD
Parcels: 1

What would you like to change?
```

**WASEL:**

```text
Changes to the order for Rana Khoury:
Price: 30 USD (was: 20 USD)
```

**WASEL:**

```text
SIMULATED COMPANY CHECKS · Review this order:
Full order summary
Customer: Rana Khoury
Phone: +12025550123
Address: Synthetic Area Alpha, building A
Order price (excluding delivery charge): 30 USD
Parcels: 1

Confirm these details to proceed, or tell us what to correct.
```

**Merchant:** yes go ahead

**WASEL:**

```text
Order change

Done. The order for Rana Khoury was changed:
Price: 30 USD (was: 20 USD)
```

## ar-created — Lebanese Arabic: price change kept while the order is sent; created

**Merchant:** [menu: change]

**WASEL:**

```text
Order change

Which order do you want to change?

أي طلب تريد تعديله؟

1. Rana Khoury · Synthetic Area Alpha, building A · USD 20 · being sent · قيد الإرسال
```

**Merchant:** السعر صار 35 دولار مش 20

**WASEL:**

```text
Please pick the order from the list first.

يرجى اختيار الطلب من القائمة أولاً.

1. Rana Khoury · Synthetic Area Alpha, building A · USD 20 · being sent · قيد الإرسال
```

**Merchant:** 1

**WASEL:**

```text
The order for Rana Khoury is still being sent. I've kept your change and will show it to you for a Yes once the company has the order.

طلب Rana Khoury لا يزال قيد الإرسال. احتفظت بتعديلك وسأعرضه عليك للموافقة عندما تستلم الشركة الطلب.
```

**Worker:** [worker: order result] — slips: missing change lines, missing summary

**WASEL:**

```text
New order

Your order is confirmed. Order number: SIM-052c4704438242f389c17dfa4a3bae30-000001
Choose from the menu for anything else.
```

**WASEL:**

```text
Here is the order for Rana Khoury as it is now:
Customer: Rana Khoury
Phone: +12025550123
Address: Synthetic Area Alpha, building A
Price: 20 USD
Parcels: 1

What would you like to change?
```

**WASEL:**

```text
ذكرتَ السعر 35 دولارًا، بينما السعر الحالي 20 دولارًا. أيهما تريد اعتماده؟ لا يمكن تعديل تفاصيل أخرى للطلب هنا.
```

## en-not-created — English: phone change kept; the company refuses the order

**Merchant:** [menu: change]

**WASEL:**

```text
Order change

Which order do you want to change?

أي طلب تريد تعديله؟

1. Rana Khoury · Synthetic Area Alpha, building A · USD 20 · being sent · قيد الإرسال
```

**Merchant:** her number is 03 123 456 now

**WASEL:**

```text
Please pick the order from the list first.

يرجى اختيار الطلب من القائمة أولاً.

1. Rana Khoury · Synthetic Area Alpha, building A · USD 20 · being sent · قيد الإرسال
```

**Merchant:** 1

**WASEL:**

```text
The order for Rana Khoury is still being sent. I've kept your change and will show it to you for a Yes once the company has the order.

طلب Rana Khoury لا يزال قيد الإرسال. احتفظت بتعديلك وسأعرضه عليك للموافقة عندما تستلم الشركة الطلب.
```

**Worker:** [worker: order result]

**WASEL:**

```text
New order

The company rejected the order: Synthetic final noncreation; Synthetic test parcel restriction No order was created. You can start a new order from the menu.
```

**WASEL:**

```text
Your change wasn't used because the order for Rana Khoury wasn't created.

لم يُستخدم تعديلك لأن طلب Rana Khoury لم يُنشأ.
```

## Diagnosis: why "السعر صار 35 دولار مش 20" got a question (2026-11-24)

`diagnose.py`, app `5d47e4b`, real order model, 9 runs, 25 calls, USD 0.0068.

| Variant | Price changed |
|---|---|
| Arabic "السعر صار 35 دولار مش 20", kept while sending | 0 of 3 |
| Same words typed after the order is shown | 0 of 2 |
| Arabic "صار السعر 35 دولار" | 2 of 2 |
| English "the price is 35 dollars now, not 20" | 2 of 2 |

The model read the change correctly every time (price 35, USD, finished; the review also
said "supported"). The application's own price check refused it before the summary:
`check_price_context` in `wasel_core/intake/grounding.py` treats a clause that starts with a
price label ("السعر", "price", "price:") and holds two amounts as ambiguous, with no exception
for a negated amount. The model then wrote the question. Offline, free: "price 35 dollars, not
20" and "price: 35 dollars not 20" are refused the same way; "the price is 35 dollars now, not
20" and "صار 35 دولار مش 20" pass (no label at the start). "السعر 35 دولار و التوصيل 5 دولار"
(price plus delivery) is also refused, which may be right. The kept-change path is not involved;
the check is shared with new orders. No fix made.

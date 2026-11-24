# Two amounts in one price clause (PE2) — live check, 2026-11-24

App `35928a3`, real order model, simulated company, change chat (the order was confirmed with
the free scripted chat first). One try each. 17 calls, USD 0.0053 reported, cap USD 0.05.
Data invented. Run: `WASEL/.venv/Scripts/python.exe experiments/price-two-amounts/run.py`
(with `$env:PYTHONUTF8='1'`); an existing live folder stops a repeat.

| Chat | Merchant | Expected | Result |
|---|---|---|---|
| ar-not20 | السعر صار 35 دولار مش 20 | change | as expected (reading + review) |
| en-not20 | price 35 dollars, not 20 | change | as expected (reading + review) |
| az-not20 | l se3er sar 35 dollar mish 20 | change | as expected (reading + review) |
| en-not20-plain | the price is 35 now not 20 | change | as expected (reading + review) |
| ar-or | السعر 30 أو 35 دولار، ما بعرف بعد | question | as expected (reading + reply) |
| en-or | price 30 or 35, not sure yet | question | as expected (reading + reply) |
| az-or | l se3er 30 aw 35 dollar ma ba3ref ba3d | question | as expected (reading + reply) |
| en-two-currencies | price 35 USD not 3000000 LBP | question | as expected (reading + reading + reply); code still holds (currency conflict); the model then asked |

All four "35 not 20" chats changed the price to 35 USD with one reading and the review; no
code refusal. The three "30 or 35, not sure" chats got the model's own question ("Which price
should I use: 30 or 35?"), no summary. The two-currency chat was still refused by code and
the model asked whether to use 35 USD.

**Side finding:** every question also said "Other details can't be changed here" (Arabic:
"التفاصيل الأخرى لا يمكن تعديلها هنا"), unasked. It comes from the change instructions' line
"Say briefly that other details cannot be changed here" and was also seen in the diagnosis
runs. Not changed.

Arabizi "az-or" got an English reply, which OC4 allows.

## ar-not20

**Merchant:** السعر صار 35 دولار مش 20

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
التعديلات على طلب Rana Khoury:
السعر: 35 USD (كان: 20 USD)
```

**WASEL:**

```text
فحوص شركة محاكاة · راجع هذا الطلب:
ملخص الطلب الكامل
الزبون: Rana Khoury
الهاتف: +12025550123
العنوان: Synthetic Area Alpha, building A
سعر الطلب (بدون رسوم التوصيل): 35 USD
عدد الطرود: 1

أكّد هذه التفاصيل للمتابعة، أو أخبرنا بما يجب تصحيحه.
```

## en-not20

**Merchant:** price 35 dollars, not 20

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
Price: 35 USD (was: 20 USD)
```

**WASEL:**

```text
SIMULATED COMPANY CHECKS · Review this order:
Full order summary
Customer: Rana Khoury
Phone: +12025550123
Address: Synthetic Area Alpha, building A
Order price (excluding delivery charge): 35 USD
Parcels: 1

Confirm these details to proceed, or tell us what to correct.
```

## az-not20

**Merchant:** l se3er sar 35 dollar mish 20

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
Price: 35 USD (was: 20 USD)
```

**WASEL:**

```text
SIMULATED COMPANY CHECKS · Review this order:
Full order summary
Customer: Rana Khoury
Phone: +12025550123
Address: Synthetic Area Alpha, building A
Order price (excluding delivery charge): 35 USD
Parcels: 1

Confirm these details to proceed, or tell us what to correct.
```

## en-not20-plain

**Merchant:** the price is 35 now not 20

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
Price: 35 USD (was: 20 USD)
```

**WASEL:**

```text
SIMULATED COMPANY CHECKS · Review this order:
Full order summary
Customer: Rana Khoury
Phone: +12025550123
Address: Synthetic Area Alpha, building A
Order price (excluding delivery charge): 35 USD
Parcels: 1

Confirm these details to proceed, or tell us what to correct.
```

## ar-or

**Merchant:** السعر 30 أو 35 دولار، ما بعرف بعد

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
ما السعر الذي تريد تغييره إليه: 30 أم 35 دولار؟ التفاصيل الأخرى لا يمكن تعديلها هنا.
```

## en-or

**Merchant:** price 30 or 35, not sure yet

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
Which price should I use: 30 or 35? Other details can’t be changed here.
```

## az-or

**Merchant:** l se3er 30 aw 35 dollar ma ba3ref ba3d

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
Which price should I use: $30 or $35? Other order details can’t be changed here.
```

## en-two-currencies

**Merchant:** price 35 USD not 3000000 LBP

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
Should I change the price to 35 USD instead of 3,000,000 LBP? Other order details can’t be changed here.
```

## Fix: "Other details can't be changed here" only when asked (2026-11-24)

Owner: "Yes, fix that line". Real order model, change chat, one try each unless noted.

1. **First rewording** ("Only when the merchant asks to change something else, say briefly
   that it cannot be changed here; otherwise do not mention other details"), `other_details.py`,
   6 chats, USD 0.0033: the three unclear prices and "35 not 20" no longer mentioned other
   details, and the Arabic delivery-time request was told it cannot be changed. But "please
   change the delivery date to tomorrow" got the unchanged full summary and "Confirm these
   details", with no word about the date.
2. **Control**, `other_details_control.py`, USD 0.0023: that English date request with the old
   line said it cannot be changed 2 of 2; with the first rewording 0 of 2 (both showed the
   summary). The rewording caused it.
3. **Tested wording**, `other_details_variant.py`, 6 chats, USD 0.0020: "When the merchant
   asks to change anything else (for example a delivery date or time), that is not a change:
   do not use intent finished; reply briefly that it cannot be changed here. Otherwise do not
   mention other details." Date 2 of 2 ("The delivery date can’t be changed here.", no
   summary); Arabic time "ما فينا نعدّل وقت التسليم من هنا" (the runner's pattern missed
   "ما فينا" at first; fixed); the three unclear prices asked only "30 or 35?". 6 of 6.

App `ac60ff7` holds the tested wording. Total for the fix USD 0.0076.

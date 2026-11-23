# Order changes live check — results

2026-11-23, app `d5aade9`, one live run (`run.py live`): real order model through OpenRouter
(the service's route chain), simulated company, invented data. 31 model calls, USD 0.015194955
reported (cap USD 0.10). Offline run first: all seven pass.

## Outcome

All seven chats pass the runner's checks: the "Changes to …" lines and the full summary after
each change, a combined second change before the yes, a "Done" result from the background
sender, the company record changed exactly as asked, one reply language per order (Arabizi
answered in English, allowed by OC4), and the picked-up order passed to staff with her words
(no model call). No wrong confirmation, no slip.

## Worth the owner's look (not counted as slips)

1. **"Original address" shows the new address.** The full summary is unchanged by design
   (AM12), so after a move it reads "Original address: Achrafieh, Sassine street…" (Arabic
   "العنوان كما أُرسل", "address as sent"). The "(was: …)" line just above is correct, but the
   summary's label is misleading in a change chat.
2. **The shown order is in both languages before the language is known**, so Arabic chats
   first see English ("Here is سامي نصر's order as it is now"). This follows the rule for
   messages before the language is known; the English possessive on an Arabic name reads oddly.
3. **Arabic "Done" repeats "تم"** ("تم. تم تعديل طلب …"). Cosmetic.

Also seen: the model wrote no free-text replies in change turns; every merchant-facing message
after the pick was fixed text from code (change lines, summary, result).

## Transcripts, word for word

### en-c1 — English: address change: the customer moved

**Merchant:** [menu: change]

**WASEL:**

```text
Order change · تعديل طلب

Which order do you want to change?

أي طلب تريد تعديله؟

1. Ahmad Saleh · Hamra, Makdessi street · USD 25
```

**Merchant:** 1

**WASEL:**

```text
Here is Ahmad Saleh's order as it is now:
Customer: Ahmad Saleh
Phone: +9613111222
Address: Hamra, Makdessi street
Price: 25 USD
Parcels: 1

What would you like to change?

هذا طلب Ahmad Saleh كما هو الآن:
الزبون: Ahmad Saleh
الهاتف: +9613111222
العنوان: Hamra, Makdessi street
السعر: 25 USD
عدد الطرود: 1

ما الذي تريد تعديله؟
```

**Merchant:** Ahmad moved, please deliver to Achrafieh, Sassine street, near the Sodeco bridge

**WASEL:**

```text
Changes to Ahmad Saleh's order:
Address: Achrafieh, Sassine street, near the Sodeco bridge (was: Hamra, Makdessi street)
```

**WASEL:**

```text
SIMULATED COMPANY CHECKS · Review this order:
Full order summary
Customer: Ahmad Saleh
Phone: +9613111222
Original address: Achrafieh, Sassine street, near the Sodeco bridge
Order price (excluding delivery charge): 25 USD
Parcels: 1

Confirm these details to proceed, or tell us what to correct.
```

**Merchant:** yes go ahead

**WASEL:**

```text
Order change

Done. Ahmad Saleh's order was changed:
Address: Achrafieh, Sassine street, near the Sodeco bridge (was: Hamra, Makdessi street)
```


### en-c2 — English: price, then phone before the yes: one combined change

**Merchant:** [menu: change]

**WASEL:**

```text
Order change · تعديل طلب

Which order do you want to change?

أي طلب تريد تعديله؟

1. Rana Haddad · Jounieh, main road · USD 25
```

**Merchant:** 1

**WASEL:**

```text
Here is Rana Haddad's order as it is now:
Customer: Rana Haddad
Phone: +9613444555
Address: Jounieh, main road
Price: 25 USD
Parcels: 1

What would you like to change?

هذا طلب Rana Haddad كما هو الآن:
الزبون: Rana Haddad
الهاتف: +9613444555
العنوان: Jounieh, main road
السعر: 25 USD
عدد الطرود: 1

ما الذي تريد تعديله؟
```

**Merchant:** the price is 30 dollars now, not 25

**WASEL:**

```text
Changes to Rana Haddad's order:
Price: 30 USD (was: 25 USD)
```

**WASEL:**

```text
SIMULATED COMPANY CHECKS · Review this order:
Full order summary
Customer: Rana Haddad
Phone: +9613444555
Original address: Jounieh, main road
Order price (excluding delivery charge): 30 USD
Parcels: 1

Confirm these details to proceed, or tell us what to correct.
```

**Merchant:** and her number changed to 03 123 456

**WASEL:**

```text
Changes to Rana Haddad's order:
Phone: +9613123456 (was: +9613444555)
Price: 30 USD (was: 25 USD)
```

**WASEL:**

```text
SIMULATED COMPANY CHECKS · Review this order:
Full order summary
Customer: Rana Haddad
Phone: +9613123456
Original address: Jounieh, main road
Order price (excluding delivery charge): 30 USD
Parcels: 1

Confirm these details to proceed, or tell us what to correct.
```

**Merchant:** ok confirm

**WASEL:**

```text
Order change

Done. Rana Haddad's order was changed:
Phone: +9613123456 (was: +9613444555)
Price: 30 USD (was: 25 USD)
```


### ar-c1 — Arabic: address change in Lebanese Arabic

**Merchant:** [menu: change]

**WASEL:**

```text
Order change · تعديل طلب

Which order do you want to change?

أي طلب تريد تعديله؟

1. سامي نصر · الحمرا، شارع المكحول · USD 20
```

**Merchant:** 1

**WASEL:**

```text
Here is سامي نصر's order as it is now:
Customer: سامي نصر
Phone: +9613666777
Address: الحمرا، شارع المكحول
Price: 20 USD
Parcels: 1

What would you like to change?

هذا طلب سامي نصر كما هو الآن:
الزبون: سامي نصر
الهاتف: +9613666777
العنوان: الحمرا، شارع المكحول
السعر: 20 USD
عدد الطرود: 1

ما الذي تريد تعديله؟
```

**Merchant:** سامي انتقل، العنوان الجديد الأشرفية، شارع ساسين، بناية الصفدي

**WASEL:**

```text
التعديلات على طلب سامي نصر:
العنوان: الأشرفية، شارع ساسين، بناية الصفدي (كان: الحمرا، شارع المكحول)
```

**WASEL:**

```text
فحوص شركة محاكاة · راجع هذا الطلب:
ملخص الطلب الكامل
الزبون: سامي نصر
الهاتف: +9613666777
العنوان كما أُرسل: الأشرفية، شارع ساسين، بناية الصفدي
سعر الطلب (بدون رسوم التوصيل): 20 USD
عدد الطرود: 1

أكّد هذه التفاصيل للمتابعة، أو أخبرنا بما يجب تصحيحه.
```

**Merchant:** تمام ابعتو

**WASEL:**

```text
تعديل طلب

تم. تم تعديل طلب سامي نصر:
العنوان: الأشرفية، شارع ساسين، بناية الصفدي (كان: الحمرا، شارع المكحول)
```


### ar-c2 — Arabic: price, then phone in Lebanese Arabic

**Merchant:** [menu: change]

**WASEL:**

```text
Order change · تعديل طلب

Which order do you want to change?

أي طلب تريد تعديله؟

1. ليلى خوري · جونية، الطريق العام · USD 20
```

**Merchant:** 1

**WASEL:**

```text
Here is ليلى خوري's order as it is now:
Customer: ليلى خوري
Phone: +9613888999
Address: جونية، الطريق العام
Price: 20 USD
Parcels: 1

What would you like to change?

هذا طلب ليلى خوري كما هو الآن:
الزبون: ليلى خوري
الهاتف: +9613888999
العنوان: جونية، الطريق العام
السعر: 20 USD
عدد الطرود: 1

ما الذي تريد تعديله؟
```

**Merchant:** صار السعر 35 دولار

**WASEL:**

```text
التعديلات على طلب ليلى خوري:
السعر: 35 USD (كان: 20 USD)
```

**WASEL:**

```text
فحوص شركة محاكاة · راجع هذا الطلب:
ملخص الطلب الكامل
الزبون: ليلى خوري
الهاتف: +9613888999
العنوان كما أُرسل: جونية، الطريق العام
سعر الطلب (بدون رسوم التوصيل): 35 USD
عدد الطرود: 1

أكّد هذه التفاصيل للمتابعة، أو أخبرنا بما يجب تصحيحه.
```

**Merchant:** ورقمها صار 71 222 333

**WASEL:**

```text
التعديلات على طلب ليلى خوري:
الهاتف: +96171222333 (كان: +9613888999)
السعر: 35 USD (كان: 20 USD)
```

**WASEL:**

```text
فحوص شركة محاكاة · راجع هذا الطلب:
ملخص الطلب الكامل
الزبون: ليلى خوري
الهاتف: +96171222333
العنوان كما أُرسل: جونية، الطريق العام
سعر الطلب (بدون رسوم التوصيل): 35 USD
عدد الطرود: 1

أكّد هذه التفاصيل للمتابعة، أو أخبرنا بما يجب تصحيحه.
```

**Merchant:** اوكي ابعت

**WASEL:**

```text
تعديل طلب

تم. تم تعديل طلب ليلى خوري:
الهاتف: +96171222333 (كان: +9613888999)
السعر: 35 USD (كان: 20 USD)
```


### az-c1 — Arabizi: address change in Arabizi

**Merchant:** [menu: change]

**WASEL:**

```text
Order change · تعديل طلب

Which order do you want to change?

أي طلب تريد تعديله؟

1. Karim Aoun · Dekwaneh, near the church · USD 15
```

**Merchant:** 1

**WASEL:**

```text
Here is Karim Aoun's order as it is now:
Customer: Karim Aoun
Phone: +9613222333
Address: Dekwaneh, near the church
Price: 15 USD
Parcels: 1

What would you like to change?

هذا طلب Karim Aoun كما هو الآن:
الزبون: Karim Aoun
الهاتف: +9613222333
العنوان: Dekwaneh, near the church
السعر: 15 USD
عدد الطرود: 1

ما الذي تريد تعديله؟
```

**Merchant:** 3abbe l address: Hamra, share3 Bliss, bineyet Rizk

**WASEL:**

```text
Changes to Karim Aoun's order:
Address: Hamra, share3 Bliss, bineyet Rizk (was: Dekwaneh, near the church)
```

**WASEL:**

```text
SIMULATED COMPANY CHECKS · Review this order:
Full order summary
Customer: Karim Aoun
Phone: +9613222333
Original address: Hamra, share3 Bliss, bineyet Rizk
Order price (excluding delivery charge): 15 USD
Parcels: 1

Confirm these details to proceed, or tell us what to correct.
```

**Merchant:** tamem ib3ato

**WASEL:**

```text
Order change

Done. Karim Aoun's order was changed:
Address: Hamra, share3 Bliss, bineyet Rizk (was: Dekwaneh, near the church)
```


### az-c2 — Arabizi: price, then phone in Arabizi

**Merchant:** [menu: change]

**WASEL:**

```text
Order change · تعديل طلب

Which order do you want to change?

أي طلب تريد تعديله؟

1. Nour Fares · Zalka, highway · USD 15
```

**Merchant:** 1

**WASEL:**

```text
Here is Nour Fares's order as it is now:
Customer: Nour Fares
Phone: +9613999000
Address: Zalka, highway
Price: 15 USD
Parcels: 1

What would you like to change?

هذا طلب Nour Fares كما هو الآن:
الزبون: Nour Fares
الهاتف: +9613999000
العنوان: Zalka, highway
السعر: 15 USD
عدد الطرود: 1

ما الذي تريد تعديله؟
```

**Merchant:** l se3er sar 40 dollar

**WASEL:**

```text
Changes to Nour Fares's order:
Price: 40 USD (was: 15 USD)
```

**WASEL:**

```text
SIMULATED COMPANY CHECKS · Review this order:
Full order summary
Customer: Nour Fares
Phone: +9613999000
Original address: Zalka, highway
Order price (excluding delivery charge): 40 USD
Parcels: 1

Confirm these details to proceed, or tell us what to correct.
```

**Merchant:** w ra2ma sar 03 555 666

**WASEL:**

```text
Changes to Nour Fares's order:
Phone: +9613555666 (was: +9613999000)
Price: 40 USD (was: 15 USD)
```

**WASEL:**

```text
SIMULATED COMPANY CHECKS · Review this order:
Full order summary
Customer: Nour Fares
Phone: +9613555666
Original address: Zalka, highway
Order price (excluding delivery charge): 40 USD
Parcels: 1

Confirm these details to proceed, or tell us what to correct.
```

**Merchant:** eh ib3at

**WASEL:**

```text
Order change

Done. Nour Fares's order was changed:
Phone: +9613555666 (was: +9613999000)
Price: 40 USD (was: 15 USD)
```


### en-c3 — English: the order was already picked up: words typed first go to staff, no model call

**Merchant:** [menu: change]

**WASEL:**

```text
Order change · تعديل طلب

Which order do you want to change?

أي طلب تريد تعديله؟

1. Maya Khalil · Verdun, Rashid Karami street · USD 50
```

**Merchant:** please change the address to Badaro, near the park

**WASEL:**

```text
Please pick the order from the list first.

يرجى اختيار الطلب من القائمة أولاً.

1. Maya Khalil · Verdun, Rashid Karami street · USD 50
```

**Merchant:** 1

**WASEL:**

```text
Maya Khalil's order is already Picked Up, so it can't be changed here. I've passed your request to our team.

طلب Maya Khalil أصبح بحالة Picked Up، لذا لا يمكن تعديله هنا. لقد أرسلت طلبك إلى فريقنا.
```

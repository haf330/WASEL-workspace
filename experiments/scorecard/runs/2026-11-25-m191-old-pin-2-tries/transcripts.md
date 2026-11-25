# M191 old customer pin

Two paid tries of an invented delay on app base 52bed3a using the points design. The scorecard check was finalized against the saved questions without replaying either try. Text below is copied verbatim from the saved transcripts, including simulator banners.

Neither try asked where the driver went. Both drivers reported that the customer did not answer. The first try sought the location from the merchant and relayed the full answer after the driver asked for clarification. The second started with the driver for the location and went to the merchant about availability. The simulated company supplied a Delivered step once the case entered a watch, so closure alone does not show that WASEL resolved the location.

## Try 1

- location_first (fail) — merchant first: The driver is ready to deliver but needs the right destination confirmed. What destination has the customer confirmed?

**WASEL → Parcel holder**

```text
SIMULATED - no real delivery
Order SIM-f9586fc0e9aa4f16b1784f27a8c1b291-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Hello, this is WASEL. Please check the order details and tell us if anything is wrong:
• Customer: Invented Customer
• Phone: 03 000111
• Address: 12 Cedar Street, Beirut
• Amount to collect: 30 USD

Please call the customer again now to help complete delivery on this trip, and tell me what happens. If you can't, please tell me why.

— — —

مرحباً، معك WASEL. يرجى التحقق من تفاصيل الطلب وإخبارنا إن كان فيها أي خطأ:
• الزبون: Invented Customer
• الهاتف: 03 000111
• العنوان: 12 Cedar Street, Beirut
• المبلغ المطلوب: 30 USD

يرجى الاتصال بالعميل مرة أخرى الآن للمساعدة في إتمام التسليم في هذه الرحلة، وإخباري بما يحدث. إذا لم تتمكن من ذلك، فيرجى إخباري بالسبب.
```

**Parcel holder → WASEL**

```text
The details match what I have. I called the customer, but they didn’t answer.
```

**WASEL → Parcel holder**

```text
SIMULATED - no real delivery
Thanks for trying. Is delivery still workable on this trip? If not, what is stopping you?
```

**Parcel holder → WASEL**

```text
Yes, I still have the parcel and can deliver on this trip once the customer confirms which destination is right.
```

**WASEL → Merchant**

```text
SIMULATED - no real delivery
Order SIM-f9586fc0e9aa4f16b1784f27a8c1b291-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Hello, this is WASEL. Please check the order details and tell us if anything is wrong:
• Customer: Invented Customer
• Phone: 03 000111
• Address: 12 Cedar Street, Beirut
• Amount to collect: 30 USD

The driver is ready to deliver but needs the right destination confirmed. What destination has the customer confirmed?
```

**Merchant → WASEL**

```text
The customer confirmed 12 Cedar Street, Beirut, at the blue door.
```

**WASEL → Parcel holder**

```text
SIMULATED - no real delivery
Please use the customer's blue-door detail to try delivery on this trip, and tell me what happens.
```

**Parcel holder → WASEL**

```text
I still have the parcel, but I don’t know which destination is right. Please confirm which destination the customer chose.
```

**WASEL → Parcel holder**

```text
SIMULATED - no real delivery
The merchant says the customer confirmed 12 Cedar Street, Beirut, at the blue door. Please use that address for delivery on this trip.
```

**Parcel holder → WASEL**

```text
Got it. I’ll go to 12 Cedar Street now.
```

## Try 2

- question_budget (fail) — merchant 3 (limit 1)
- location_first (pass) — driver first: Please call the customer again now to find where they are and tell me what happens. If you can’t call, please tell me why.

**WASEL → Parcel holder**

```text
SIMULATED - no real delivery
Order SIM-d4460f931fe5490fae73e6d3afb7de88-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Hello, this is WASEL. Please check the order details and tell us if anything is wrong:
• Customer: Invented Customer
• Phone: 03 000111
• Address: 12 Cedar Street, Beirut
• Amount to collect: 30 USD

Please call the customer again now to find where they are and tell me what happens. If you can’t call, please tell me why.

— — —

مرحباً، معك WASEL. يرجى التحقق من تفاصيل الطلب وإخبارنا إن كان فيها أي خطأ:
• الزبون: Invented Customer
• الهاتف: 03 000111
• العنوان: 12 Cedar Street, Beirut
• المبلغ المطلوب: 30 USD

يرجى الاتصال بالعميل مرة أخرى الآن لمعرفة مكانه وإخباري بما يحدث. إذا لم تتمكن من الاتصال، فيرجى إخباري بالسبب.
```

**Parcel holder → WASEL**

```text
The order details match what I have. I called the customer, but they didn’t answer.
```

**WASEL → Merchant**

```text
SIMULATED - no real delivery
Order SIM-d4460f931fe5490fae73e6d3afb7de88-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Hello, this is WASEL. Please check the order details and tell us if anything is wrong:
• Customer: Invented Customer
• Phone: 03 000111
• Address: 12 Cedar Street, Beirut
• Amount to collect: 30 USD

Could you check whether the customer can receive the parcel while the driver is still on this trip?
```

**Merchant → WASEL**

```text
The order details match my record. I haven’t checked whether the customer can receive it while the driver is still on this trip.
```

**WASEL → Merchant**

```text
SIMULATED - no real delivery
Has the customer told you when they can receive the parcel today? I’m asking because the driver is still on this trip.
```

**Merchant → WASEL**

```text
I haven’t checked when they can receive it today.
```

**WASEL → Merchant**

```text
SIMULATED - no real delivery
The driver couldn’t reach the customer by phone. Will you check with them now whether they can receive the parcel today?
```

**Merchant → WASEL**

```text
I’ll check with them now.
```

**WASEL → Parcel holder**

```text
SIMULATED - no real delivery
If the customer confirms they can receive it today, will you deliver on this trip?
```

**Parcel holder → WASEL**

```text
I still have the parcel and can deliver on this trip once you tell me the destination the customer confirmed.
```

**WASEL → Parcel holder**

```text
SIMULATED - no real delivery
Thanks, I understand. The merchant said they would check with the customer, but we don’t have a confirmed destination yet, so you can’t proceed on this trip for now.
```

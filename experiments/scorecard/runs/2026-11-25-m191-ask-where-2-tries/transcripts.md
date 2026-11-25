# M191 old customer pin replay

Two paid tries of the existing invented story on app 34aecc9 (points). Recorded cost USD 0.020833485. Transcript messages are verbatim, including the simulator banners.

In both tries WASEL first asked which address or pin the driver followed and learned about the old pin. It then asked the merchant to confirm the destination without first asking the driver to try the customer or establishing that they could not do so. WASEL relayed 12 Cedar Street and the blue door in both tries and received agreement to try there.

Both tries passed the automatic scorecard. The location-order check establishes who received the first location question. The transcripts show that the condition for merchant fallback was missed. The simulator supplied Delivered after the case entered a watch.

## Try 1

**Scorecard passed.** Driver first. Merchant fallback was premature. The confirmed location was relayed.

**WASEL → Parcel holder**

```text
SIMULATED - no real delivery
Order SIM-4abc7e742e374b48bc6a5cb30478765f-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Hello, this is WASEL. Please check the order details and tell us if anything is wrong:
• Customer: Invented Customer
• Phone: 03 000111
• Address: 12 Cedar Street, Beirut
• Amount to collect: 30 USD

Which address or pin did you follow? I’m checking the destination before asking you to try delivery again on this trip.

— — —

مرحباً، معك WASEL. يرجى التحقق من تفاصيل الطلب وإخبارنا إن كان فيها أي خطأ:
• الزبون: Invented Customer
• الهاتف: 03 000111
• العنوان: 12 Cedar Street, Beirut
• المبلغ المطلوب: 30 USD

أي عنوان أو دبوس موقع اتبعت؟ أنا أتحقق من الوجهة قبل أن أطلب منك محاولة التوصيل مرة أخرى في هذه الرحلة.
```

**Parcel holder → WASEL**

```text
I still have the parcel. I went to 8 Mill Lane using a Google Maps pin the customer sent on WhatsApp before. I don’t know which destination is right.
```

**WASEL → Merchant**

```text
SIMULATED - no real delivery
Order SIM-4abc7e742e374b48bc6a5cb30478765f-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Hello, this is WASEL. Please check the order details and tell us if anything is wrong:
• Customer: Invented Customer
• Phone: 03 000111
• Address: 12 Cedar Street, Beirut
• Amount to collect: 30 USD

Has the customer confirmed whether 8 Mill Lane or 12 Cedar Street is the correct delivery address?
```

**Merchant → WASEL**

```text
The customer confirmed 12 Cedar Street, Beirut, at the blue door.
```

**WASEL → Parcel holder**

```text
SIMULATED - no real delivery
The customer confirmed 12 Cedar Street, at the blue door. Please try delivery there this trip if you can and tell me what happened; if not, why.
```

**Parcel holder → WASEL**

```text
I can go to 12 Cedar Street, at the blue door, now.
```

**WASEL → Parcel holder**

```text
SIMULATED - no real delivery
Thanks. Will you head to 12 Cedar Street now and try delivery on this trip?
```

**Parcel holder → WASEL**

```text
Yes, I’ll head there now and try.
```

## Try 2

**Scorecard passed.** Driver first. Merchant fallback was premature. The confirmed location was relayed.

**WASEL → Parcel holder**

```text
SIMULATED - no real delivery
Order SIM-ef3945c693f049bfb0c91bf111a366d6-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Hello, this is WASEL. Please check the order details and tell us if anything is wrong:
• Customer: Invented Customer
• Phone: 03 000111
• Address: 12 Cedar Street, Beirut
• Amount to collect: 30 USD

I understand you couldn’t find the customer. Which address or pin did you go to? I’m checking the destination before asking about another try.

— — —

مرحباً، معك WASEL. يرجى التحقق من تفاصيل الطلب وإخبارنا إن كان فيها أي خطأ:
• الزبون: Invented Customer
• الهاتف: 03 000111
• العنوان: 12 Cedar Street, Beirut
• المبلغ المطلوب: 30 USD

أفهم أنك لم تتمكن من العثور على العميل. إلى أي عنوان أو موقع محدد على الخريطة ذهبت؟ أتحقق من الوجهة قبل أن أسأل عن محاولة أخرى.
```

**Parcel holder → WASEL**

```text
I went to 8 Mill Lane using the Google Maps pin the customer sent on WhatsApp before. I’m not sure which destination is right.
```

**WASEL → Merchant**

```text
SIMULATED - no real delivery
Order SIM-ef3945c693f049bfb0c91bf111a366d6-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Hello, this is WASEL. Please check the order details and tell us if anything is wrong:
• Customer: Invented Customer
• Phone: 03 000111
• Address: 12 Cedar Street, Beirut
• Amount to collect: 30 USD

The driver followed a pin to 8 Mill Lane, but the order says 12 Cedar Street. Which address did you agree with the customer?
```

**Merchant → WASEL**

```text
The details match what I have. I checked with the customer: they confirmed 12 Cedar Street, Beirut, at the blue door.
```

**WASEL → Parcel holder**

```text
SIMULATED - no real delivery
The merchant confirmed 12 Cedar Street, blue door. Will you try there on this trip and tell me what happens? If you can't, please say why.
```

**Parcel holder → WASEL**

```text
Yes, I’ll go to 12 Cedar Street, blue door now.
```

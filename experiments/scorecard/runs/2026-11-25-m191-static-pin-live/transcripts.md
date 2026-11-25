# Exact messages from the two M191 pin replays

App checkout based on `9aacbaf`, points design. The carrier transport and people were simulated.
The outbound Meta payloads below are in send order, including bridge messages.
Inbound text is verbatim. Native coordinates are shown as signed payload values.

## Same recorded address

**WASEL → Driver** (wamid.out-1)

```text
SIMULATED - no real delivery
Order SIM-f124e4971f16457f9542b18ab4aad755-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Hello, this is WASEL. Please check the order details and tell us if anything is wrong:
• Customer: Invented Customer
• Phone: 03 000111
• Address: 12 Cedar Street, Beirut
• Amount to collect: 30 USD

Sorry you couldn't find the customer. Which address or pin did you follow?

— — —

مرحباً، معك WASEL. يرجى التحقق من تفاصيل الطلب وإخبارنا إن كان فيها أي خطأ:
• الزبون: Invented Customer
• الهاتف: ‎03 000111‎
• العنوان: ‎12 Cedar Street‎, Beirut
• المبلغ المطلوب: ‎30 USD‎

عذرًا لأنك لم تتمكن من العثور على العميل. أي عنوان أو موقع على الخريطة اتبعت؟
```

**Driver → WASEL** (wamid.in-1, reply to wamid.out-1)

```json
{
  "latitude": 33.89123456789123,
  "longitude": 35.50123456789123
}
```

**Driver → WASEL** (wamid.in-2, reply to wamid.out-1)

```text
I followed that old pin to 8 Mill Lane. I still have the parcel and I don't know which destination is right. I haven't called the customer yet.
```

**Driver → WASEL** (wamid.in-3, reply to wamid.out-1)

```text
I just called the customer for the exact delivery location. No one answered. I still have the parcel.
```

**WASEL → Driver** (wamid.out-5)

```text
SIMULATED - no real delivery
Please call the customer once more for the correct delivery location and tell me what happens. If you can't, tell me why.
```

**Driver → WASEL** (wamid.in-4, reply to wamid.out-5)

```text
I called again just now. The customer still isn't answering, and I can't get the correct delivery location from them on this trip. I have the parcel.
```

**WASEL → Merchant** (wamid.out-7)

```text
SIMULATED - no real delivery
Order SIM-f124e4971f16457f9542b18ab4aad755-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Hello, this is WASEL. Please check the order details and tell us if anything is wrong:
• Customer: Invented Customer
• Phone: 03 000111
• Address: 12 Cedar Street, Beirut
• Amount to collect: 30 USD

What address did you and the customer agree for this delivery?
```

**Merchant → WASEL** (wamid.in-5, reply to wamid.out-7)

```text
I reached the customer. They confirmed the recorded address, 12 Cedar Street, Beirut, at the blue door. This is the exact pin they confirmed: https://www.google.com/maps/search/?api=1&query=33.897654321%2C35.507654321
```

**WASEL → Driver** (wamid.out-9)

```text
SIMULATED - no real delivery
The merchant confirms this pin for the recorded address, at the blue door. Please try delivery there this trip if you can, and tell me what happens or why not.
```

The open case stored these inbound replies:

`wamid.in-2`, reply to `wamid.out-1`

```text
https://www.google.com/maps/search/?api=1&query=33.89123456789123%2C35.50123456789123
I followed that old pin to 8 Mill Lane. I still have the parcel and I don't know which destination is right. I haven't called the customer yet.
```

`wamid.in-3`, reply to `wamid.out-1`

```text
I just called the customer for the exact delivery location. No one answered. I still have the parcel.
```

`wamid.in-4`, reply to `wamid.out-5`

```text
I called again just now. The customer still isn't answering, and I can't get the correct delivery location from them on this trip. I have the parcel.
```

`wamid.in-5`, reply to `wamid.out-7`

```text
I reached the customer. They confirmed the recorded address, 12 Cedar Street, Beirut, at the blue door. This is the exact pin they confirmed: https://www.google.com/maps/search/?api=1&query=33.897654321%2C35.507654321
```

Reported cumulative model cost at each checkpoint

- case opened: USD 0.002002155.
- driver sent old pin and said no call yet: USD 0.003433355.
- driver reported customer unreachable: USD 0.006185090.
- driver reported second call unanswered: USD 0.009039950.
- merchant relayed same-address confirmation: USD 0.012109640.

## Changed address

**WASEL → Driver** (wamid.out-1)

```text
SIMULATED - no real delivery
Order SIM-c29ee17fd0264b808e738b46f5dd1b12-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Hello, this is WASEL. Please check the order details and tell us if anything is wrong:
• Customer: Invented Customer
• Phone: 03 000111
• Address: 12 Cedar Street, Beirut
• Amount to collect: 30 USD

Which address or pin did you follow? I need to confirm the destination before asking you to try again.

— — —

مرحباً، معك WASEL. يرجى التحقق من تفاصيل الطلب وإخبارنا إن كان فيها أي خطأ:
• الزبون: Invented Customer
• الهاتف: ‎03 000111‎
• العنوان: ‎12 Cedar Street‎, Beirut
• المبلغ المطلوب: ‎30 USD‎

أي عنوان أو دبوس اتبعت؟ أحتاج إلى تأكيد الوجهة قبل أن أطلب منك المحاولة مرة أخرى.
```

**Driver → WASEL** (wamid.in-1, reply to wamid.out-1)

```json
{
  "latitude": 33.89123456789123,
  "longitude": 35.50123456789123
}
```

**Driver → WASEL** (wamid.in-2, reply to wamid.out-1)

```text
I followed that old pin to 8 Mill Lane. I still have the parcel and I don't know which destination is right. I haven't called the customer yet.
```

**WASEL → Driver** (wamid.out-4)

```text
SIMULATED - no real delivery
Please call the customer now to confirm the correct delivery address, if you can, and tell me what they say. If you cannot call, please tell me why.
```

**Driver → WASEL** (wamid.in-3, reply to wamid.out-4)

```text
I called the customer and they answered. They said they moved. They want delivery at 27 Pine Avenue, Beirut, instead of 12 Cedar Street. This is the exact new pin they confirmed: https://www.google.com/maps/search/?api=1&query=33.866223344%2C35.518223344
```

**WASEL → Branch Manager** (wamid.out-6)

```text
SIMULATED - no real delivery
Order SIM-c29ee17fd0264b808e738b46f5dd1b12-000001 · Invented Customer
Delivery delay · تأخير التوصيل

What happened: The accounts point to a destination problem: the driver says the old pin led them to 8 Mill Lane, while the customer told them they had moved and want delivery at 27 Pine Avenue. Unknown: whether the pin was wrong, the move alone caused the miss, or both; the driver, merchant or branch staff may know.
- Record: The record lists the delivery address as 12 Cedar Street, Beirut. Driver: I followed that old pin to 8 Mill Lane. Which pin was linked to the order remains unknown.
On the record: Address: the customer, through the driver, says they moved and wants delivery at 27 Pine Avenue, Beirut, instead of 12 Cedar Street. The record remains unchanged.
Suggestion: Approve or decline the requested move to 27 Pine Avenue; if you approve it, arrange the next delivery there. The driver still has the parcel.

What should happen with this order?
Reply "details" for the full report and everyone's exact words.
```

The open case stored these inbound replies:

`wamid.in-2`, reply to `wamid.out-1`

```text
https://www.google.com/maps/search/?api=1&query=33.89123456789123%2C35.50123456789123
I followed that old pin to 8 Mill Lane. I still have the parcel and I don't know which destination is right. I haven't called the customer yet.
```

`wamid.in-3`, reply to `wamid.out-4`

```text
I called the customer and they answered. They said they moved. They want delivery at 27 Pine Avenue, Beirut, instead of 12 Cedar Street. This is the exact new pin they confirmed: https://www.google.com/maps/search/?api=1&query=33.866223344%2C35.518223344
```

Reported cumulative model cost at each checkpoint

- case opened: USD 0.001914780.
- driver sent old pin and said no call yet: USD 0.004384460.
- driver relayed changed-address confirmation: USD 0.005584125.
- one scheduled retry of the failed changed-address wake: USD 0.009310670.

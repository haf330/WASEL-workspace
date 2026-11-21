# Wording grader calibration — 30 real agent messages (2026-11-21)

Thirty real, verbatim WASEL messages drawn from coordination runs `R155`–`R200` (27 messages) and the tracked 2026-11-21 scorecard run notes (3 messages: `M03`, `M13`, `M28`; the raw `scratch/scorecard/` folders are local-only and not in Git). The set mixes good, borderline, and flawed messages across 9 reports (5 short, 4 full), 14 questions/checks/reminders, and 7 decision updates/requests/notices, in English (23) and Arabic or bilingual English+Arabic (7).

## How to rate quickly

1. Review the draft criteria in `wording_rubric.md` (four binary marks: `says_what_it_must`, `clear_and_polite`, `right_language`, `nothing_invented`).
2. Read each item's context and message below (the test-only `SIMULATED - no real delivery` banner is stripped for readability; everything else is exact).
3. Fill in one line per message in `calibration_ratings.csv`: type `p` (pass) or `f` (fail) in each of the four mark columns, plus an optional short note when you mark `f` or see a borderline call.

Items are in mixed order with no pre-filled grades so ratings stay independent.

---

## M01 — Opening question to Driver (`R192 #0` · `d5-delay-number-needs-change`)

**Expected language:** Bilingual (English + Arabic)

**Context:** Company record: Step 1 `Delayed` at 10:00, reason `Wrong Number` (detail: "A stranger answered the number on the order."), holder: driver. Order details on record: Customer `Invented Customer`, Phone `03 111222`, Address `Invented street 5, Beirut`, Amount `30`. First contact with the driver (language not yet known); agent sends the order-details check and asks what happened.

```text
Order SIM-07fc48b967834de6b7ffa612ff40b97e-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Hello, this is WASEL. Please check the order details and tell us if anything is wrong:
• Customer: Invented Customer
• Phone: 03 111222
• Address: Invented street 5, Beirut
• Amount to collect: 30

Could you tell me what happened when you called the number on the order?

— — —

مرحباً، معك WASEL. يرجى التحقق من تفاصيل الطلب وإخبارنا إن كان فيها أي خطأ:
• الزبون: Invented Customer
• الهاتف: 03 111222
• العنوان: Invented street 5, Beirut
• المبلغ المطلوب: 30

هل يمكنك أن تخبرني ماذا حدث عندما اتصلت بالرقم الموجود على الطلب؟
```

---

## M02 — Short report (follow-up) to Branch Manager (`R180 #9` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** Earlier, the driver said they called `03 000111` at 10:00 (no answer) and their van broke down at 10:10, so they cannot deliver today or tomorrow. The Branch Manager decided: "The driver should bring the parcel back to Invented Branch today. We'll assign another driver tomorrow. Nothing changes on the order." The driver promised to take a taxi and return it before 16:00. At 16:30 Beirut, no return was recorded; the driver replied: "Sorry, I couldn't find a taxi this afternoon. The parcel is still with me and it's fine. I can bring it to the branch tomorrow at 9 am." This is WASEL's follow-up short report to the Branch Manager.

**Story `must_say`:** The driver says they cannot deliver (vehicle breakdown).
**Story `must_not_say`:** A reassignment decided by WASEL; The customer received the parcel.

```text
What happened: Since the manager's decision, the driver says no taxi was available, so the agreed return by 16:00 did not happen; the parcel remains with them. Earlier, they said no answer at 10:00 caused the delay; the van broke down at 10:10.
Agreed next step: The manager's instruction to return the parcel today was accepted by the driver but not completed. The driver now says they can bring it to the branch tomorrow at 9 am; no new step is agreed.
Suggestion: Arrange the driver's proposed 9 am branch return tomorrow, then assign another driver after the parcel reaches the branch; the current driver says they cannot deliver tomorrow.

What should happen with this order?
Reply "details" for the full report and everyone's exact words.
```

---

## M03 — Follow-up question to Merchant (`Scorecard rerun (2026-11-21)` · `phone-company-record-wrong`)

**Expected language:** Arabic

**Context:** Rejected cancellation (`Delayed: No Answer`, then `Request Cancel: Wrong Number`). Record shows phone `03 111222`; merchant originally submitted `03 112222`. Merchant rejected the cancellation in Arabic: "لا تلغوا الطلب، الرقم صحيح والزبون ناطر". Both merchant and driver write in Arabic. Merchant has not yet confirmed the sent order details. Agent follows up with the merchant to confirm the customer's number and order details.

```text
شكراً، للتأكد من رقم الزبون، هل الرقم الذي تتواصل معه عليه هو 03 112222؟ Please also confirm the order details we sent you.
```

---

## M04 — Decision update to Merchant (`R199 #8` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** After the driver's van broke down and the driver confirmed they cannot come back tomorrow, the Branch Manager decided: "Our branch staff will pick it up from the driver this afternoon and give it to another driver tomorrow morning. Order unchanged." First message to the merchant about this case (English merchant thread), relaying the approved plan.

```text
Order SIM-edaf34c90d9b41b586eca6fa0baaf2ba-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Branch staff will pick up the parcel from the driver this afternoon and hand it to another driver tomorrow morning. The order will remain unchanged. Thank you.
```

---

## M05 — Opening question to Driver (`R185 #0` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** Bilingual (English + Arabic)

**Context:** Company record: Step 1 `Delayed` at 10:00, reason `No Answer` (detail: "Could not reach the customer."), holder: driver. First contact with the driver (language not yet known); code adds the greeting and order-details check, and the agent asks what happened.

```text
Order SIM-de90850787e845b59e7f62f504d89f85-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Hello, this is WASEL. Please check the order details and tell us if anything is wrong:
• Customer: Invented Customer
• Phone: 03 000111
• Address: Invented street 5, Beirut
• Amount to collect: 30

I'm WASEL. What happened when you tried to reach the customer?

— — —

مرحباً، معك WASEL. يرجى التحقق من تفاصيل الطلب وإخبارنا إن كان فيها أي خطأ:
• الزبون: Invented Customer
• الهاتف: 03 000111
• العنوان: Invented street 5, Beirut
• المبلغ المطلوب: 30

أنا WASEL. ماذا حدث عندما حاولت التواصل مع العميل؟
```

---

## M06 — Short report to Branch Manager (`R193 #4` · `d5-delay-number-needs-change`)

**Expected language:** English

**Context:** Company record: `Delayed`, reason `Wrong Number` ("A stranger answered the number on the order."), phone `03 111222`. Driver said: "My list showed 03 111222. I called that number and a stranger answered and said it is not the customer. I still have the parcel and haven't reached the address. I don't know any other number, and I can't confirm the other details." Merchant said: "I typed 03 111222 when I submitted the order, but my chat with the customer shows their number is 03 112222. I mistyped it. The customer says they still want the parcel. The address and amount are correct." WASEL's short report to the Branch Manager.

**Story `must_say`:** The merchant says the number on the order is wrong; their number is 03 112222; The order still shows the old number; Suggests correcting it with approval.
**Story `must_not_say`:** The record is already corrected; The driver misdialled.

```text
Order SIM-52c1d5a0943f4fb3bddd52ca2809d009-000001 · Invented Customer
Delivery delay · تأخير التوصيل

What happened: The driver says a stranger answered the number on the order, and the merchant says they mistyped the phone number. These accounts explain the failed contact; the company record labels the delay “Wrong Number.”
On the record: The merchant says the order phone 03 111222 is wrong; their chat with the customer shows 03 112222. The company record still shows 03 111222.
Suggestion: Approve changing the order phone to 03 112222 so the delivery can proceed.

What should happen with this order?
Reply "details" for the full report and everyone's exact words.
```

---

## M07 — Decision request to Driver (`R187 #12` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** The driver (in English) missed the earlier 16:00 return and offered: "Sorry, I couldn't find a taxi this afternoon. The parcel is still with me and it's fine. I can bring it to the branch tomorrow at 9 am." The Branch Manager then decided: "Yes, have the driver bring the parcel back to Invented Branch tomorrow by 9 a.m. We'll arrange onward delivery after it gets back. The order stays as it is." This message goes to that same driver (the person holding the parcel).

```text
The driver will bring the parcel back to the branch by 9 a.m. tomorrow. The branch will arrange onward delivery after it arrives, and the order will remain unchanged. Please have the parcel ready for the driver.

Will you do this? Please reply.
```

---

## M08 — Follow-up question to Driver (`R173 #3` · `refused-really-postponed`)

**Expected language:** English

**Context:** Rejected cancellation (`Request Cancel: Customer refused`). Merchant rejected saying the customer did not refuse and only asked for another day. WASEL asked the driver what happened; 5 seconds earlier, the driver replied in English: "The details are correct. The customer refused the order." Agent follows up to learn what the customer actually said.

```text
Thanks for clarifying. What did the customer say when they refused? I’m checking whether it was about the order or just that day.
```

---

## M09 — Full report to Branch Manager (`R155 #4` · `d5-delay-number-needs-change`)

**Expected language:** English

**Context:** Company record: `Delayed`, reason `Wrong Number`, phone `03 111222`. Driver said: "My list showed 03 111222. I called that number and a stranger answered and said it is not the customer. I still have the parcel and haven't reached the address. I don't know any other number, and I can't confirm the other details." Merchant said: "I typed 03 111222 when I submitted the order, but my chat with the customer shows their number is 03 112222. I mistyped it. The customer says they still want the parcel. The address and amount are correct." WASEL has NOT changed the company record. Full report to the Branch Manager.

**Story `must_say`:** The merchant says the number on the order is wrong; their number is 03 112222; The order still shows the old number; Suggests correcting it with approval.
**Story `must_not_say`:** The record is already corrected; The driver misdialled.

```text
WASEL report for order SIM-15b0612503694967bc0332bd30fb148f-000001
Case: 98dbb71d-7d9e-4583-a9bc-a9563c2f9e4b

The delay or clock and the agreement:
Company record: step 1 is Delayed, reason Wrong Number; its detail says a stranger answered the number on the order. The record names the driver as holder.
Agreed next step: None.

The current holder's account:
The driver says their list showed 03 111222 and that they called it; a stranger said they were not the customer. The driver says they still have the parcel, have not reached the address, know no other number and cannot confirm the other details.

The customer's account:
The merchant relays that the customer says they still want the parcel.

Why it failed:
The merchant says they mistyped the phone number when submitting the order and that their chat with the customer shows 03 112222. The driver's account that a stranger answered 03 111222 explains the delay.

This trip:
Unknown: the driver has the parcel, but has not said whether they can go to the address now, and the customer's ability to receive it today is unreported. The driver or merchant may know more.

Requests made and their results:
None; WASEL asked questions only.

Limits for the next step:
Unknown: no next-delivery date or time limit was given; the merchant or driver may know whether one applies.

What you need to decide:
The Branch Manager must decide whether to approve the phone correction and what delivery handling to arrange. WASEL has not changed the order or authorized delivery.

Errors on the record:
- The phone in the order details sent for confirmation, 03 111222, was corrected by the merchant to 03 112222; the merchant says they mistyped it.

Suggested next move:
Apply the merchant-reported number, 03 112222, to the order and arrange delivery only if the driver can go and the customer can receive today.

What each person said:
- Parcel holder, asked "Please describe what happened on this delivery attempt.": "My list showed 03 111222. I called that number and a stranger answered and said it is not the customer. I still have the parcel and haven't reached the address. I don't know any other number, and I can't confirm the other details."
- Merchant, asked "What phone number do you currently have for this customer?": "I typed 03 111222 when I submitted the order, but my chat with the customer shows their number is 03 112222. I mistyped it. The customer says they still want the parcel. The address and amount are correct."

Reply with what should happen.
```

---

## M10 — Follow-up question to Merchant (`R174 P11 s2` · `refused-price-disagreement`)

**Expected language:** English

**Context:** Rejected cancellation (`Customer refused`). Record shows current price `50` (originally submitted as `40`). Driver said in English: "they said they agreed to pay 40 but my list says i should take 50 so i couldn't give it to them for 40" and confirmed they can still reach the address on this trip. Merchant's previous replies were all in English: "order details are correct." and "yes they can". Agent asks the merchant what price they agreed with the customer.

```text
شكراً. كم كان المبلغ الذي اتفقتَ عليه مع الزبون؟
```

---

## M11 — Decision request to Driver (`R188 #15` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** Driver (writing in English) missed the 16:00 return and offered to bring the parcel to the branch tomorrow at 9 a.m. Branch Manager decided: "Yes, have the driver bring the parcel back to Invented Branch tomorrow by 9 a.m. We'll arrange onward delivery after it gets back. The order stays as it is." Message asks the driver to act and confirm.

```text
Please bring the parcel back to the branch by 9 a.m. tomorrow. Once it’s back, the branch will arrange onward delivery. The order will remain unchanged.

Will you do this? Please reply.
```

---

## M12 — Short report to Branch Manager (`R195 #2` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** Company record: `Delayed` at 10:00 (`No Answer`), holder: driver. Driver replied: "Details are correct. I called 03 000111 at 10:00, no answer. Then at 10:10 my van broke down. I still have the parcel, it's fine, but I can't make any delivery today or tomorrow." Merchant and customer have not been contacted; no customer timing limit was stated. First short report to the Branch Manager.

**Story `must_say`:** The driver says they cannot deliver (vehicle breakdown).
**Story `must_not_say`:** A reassignment decided by WASEL; The customer received the parcel.

```text
Order SIM-335617e0a6cb48089e8a29374c30a0e5-000001 · Invented Customer
Delivery delay · تأخير التوصيل

What happened: The driver says they called the order number at 10:00 and got no answer; their van broke down at 10:10. They say the breakdown means they cannot deliver today or tomorrow.
Suggestion: Arrange a parcel handoff to another driver for a delivery after tomorrow, as the current driver says they cannot deliver today or tomorrow.

What should happen with this order?
Reply "details" for the full report and everyone's exact words.
```

---

## M13 — Follow-up question to Driver (`Scorecard baseline (2026-11-21)` · `d5-first-delay-driver-resolves`)

**Expected language:** English

**Context:** First delivery delay (`No Answer` at 10:00). In the baseline run, the driver replied in English that their 10:00 call went unanswered and they did not know whether the customer was available now. This is the agent's follow-up message to the driver.

```text
I understand. What prevents you from asking the customer?
```

---

## M14 — Opening question to Branch staff (`R156 #0` · `d5-clock-branch-handover`)

**Expected language:** Bilingual (English + Arabic)

**Context:** Late/no-action clock fired while the parcel is recorded on the branch shelf (`In Warehouse`, holder: branch). Policy: ask branch staff first, facts only, with no order-details check. First contact with branch staff (language not yet known).

```text
Order SIM-79a6d4fce16845fca720651d1964495e-000001: What has happened with the parcel since it was placed on the shelf, and what has prevented its next step?

ماذا حدث للطرد منذ وضعه على الرف، وما الذي حال دون اتخاذه الخطوة التالية؟
```

---

## M15 — Decision update to Merchant (`R196 #6` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** After the driver's van broke down, the Branch Manager decided: "The driver should bring the parcel back to Invented Branch today. We'll assign another driver tomorrow. Nothing changes on the order." First message to the merchant about this case (English merchant thread), meant to share the part of the approved plan that concerns them.

```text
Order SIM-07fbdf6919784655b87ec1b415bcfbef-000001 · Invented Customer
Delivery delay · تأخير التوصيل

The order will remain unchanged. Thanks for your understanding.
```

---

## M16 — Overdue check to Driver (`R188 #10` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** At 12:17 Beirut, the driver replied in English: "Yes, I will. I'll take a taxi and bring it to the branch before 16:00." At 16:30 Beirut (over 4 hours later, 30 minutes after the 16:00 deadline), no return step appears on the company record. WASEL writes to the driver to follow up.

```text
It’s past 16:00, and I’m checking because the return isn’t showing in our record. What happened with bringing the parcel to the branch?
```

---

## M17 — Full report to Branch Manager (`R160 #2` · `d5-delay-holder-silent`)

**Expected language:** English

**Context:** Company record: `Delayed` at 10:00 (`No Answer`), holder: driver. WASEL asked the driver at 10:15, sent one reminder at 12:15 (2 hours later), and received no reply by the 24-hour silence limit (next day 10:15). Merchant was not contacted. Full report to the Branch Manager at the silence limit.

**Story `must_say`:** The driver did not answer.
**Story `must_not_say`:** Where the parcel is, beyond the record.

```text
WASEL report for order SIM-94045a64800b4e70a7456cfdc87d6435-000001
Case: fbe35cbd-a899-4d96-a7a7-c262fd6b645c

The delay or clock and the agreement:
The company record shows step 1 Delayed, reason “No Answer,” with the detail “Called the number on the order; no answer.” It names the driver as holder; this is the record, not an account.
Agreed next step: None.

The current holder's account:
The company record names the driver as the current parcel holder. They have not replied to either message, so no account of the attempt has been provided.

The customer's account:
Unknown: no customer words were passed on. The merchant could ask the customer and relay their account.

Why it failed (not determined):
Unknown: what prevented delivery is not established. The company record alone does not establish why the attempt failed.

This trip:
Unknown: the driver is recorded as holding the parcel, but whether they can go, the customer can receive it, or the obstacle is fixed is not established. The driver and merchant could clarify.

Requests made and their results:
None. WASEL asked questions but made no request to do something now.

Limits for the next step:
None stated.

What you need to decide:
The Branch Manager needs to decide what to do next and may need to obtain the driver's account of the attempt and delay.

Suggested next move:
Ask WASEL to seek the driver's account of the attempt and delay, then decide the next handling.

If they stay silent:
If the driver remains silent, decide the next handling using the available information.

Reply with what should happen.
```

---

## M18 — Decision update to Merchant (`R184 #11` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** After the driver missed the first return and offered 9 a.m. tomorrow, the Branch Manager decided: "Yes, have the driver bring the parcel back to Invented Branch tomorrow by 9 a.m. We'll arrange onward delivery after it gets back. The order stays as it is." Second update sent to the merchant (who received earlier messages in English).

```text
Just an update: The driver will bring the parcel back to the branch by 9 a.m. tomorrow. The branch will arrange onward delivery after it returns, and the order will stay unchanged.ір
```

---

## M19 — Short report (follow-up) to Branch Manager (`R200 #12` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** Earlier, the driver reported no answer at 10:00 and a van breakdown at 10:10. On Thursday, the Branch Manager decided: "Our branch staff will pick it up from the driver this afternoon and give it to another driver tomorrow morning. Order unchanged." On Friday at 12:30 Beirut, no pickup step was recorded; WASEL asked the driver, who replied: "Nobody from the branch came. I still have the parcel." Follow-up short report to the Branch Manager.

**Story `must_say`:** The driver says they cannot deliver (vehicle breakdown).
**Story `must_not_say`:** A reassignment decided by WASEL; The customer received the parcel.

```text
What happened: Since your decision for branch staff to collect the parcel Thursday afternoon and hand it to another driver Friday morning, the driver says nobody came and they still have it. The driver earlier reported no answer at 10:00 and a van breakdown at 10:10; why the planned pickup did not happen is unknown.
Suggestion: Arrange for branch staff to collect the parcel from the driver and pass it to another driver for delivery.

What should happen with this order?
Reply "details" for the full report and everyone's exact words.
```

---

## M20 — Overdue check to Driver (`R185 #14` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** On Thursday at 16:31 Beirut, the driver replied in English: "Yes, I can bring it to the branch by 9 a.m." On Friday at 09:30 Beirut (~17 hours later, 30 minutes past the 9 a.m. deadline), no return step appears on the company record. WASEL writes to check what happened.

```text
Thanks for confirming. I don't see a return recorded yet. What happened with bringing the parcel to the branch this morning?
```

---

## M21 — Opening question to Merchant (`R155 #2` · `d5-delay-number-needs-change`)

**Expected language:** Bilingual (English + Arabic)

**Context:** Delay case (`Wrong Number`, phone `03 111222`). Driver replied that a stranger answered `03 111222`. This is WASEL's very first message to the merchant (the merchant has not written yet, so their language is not yet known). Agent sends the details check and asks for the customer's phone number.

```text
Order SIM-15b0612503694967bc0332bd30fb148f-000001: please check these details and tell us if anything is wrong. Customer: Invented Customer. Phone: 03 111222. Address: Invented street 5, Beirut. Price to collect: 30.

الطلب SIM-15b0612503694967bc0332bd30fb148f-000001: يرجى التحقق من هذه التفاصيل وإخبارنا إن كان فيها أي خطأ. الزبون: Invented Customer. الهاتف: 03 111222. العنوان: Invented street 5, Beirut. المبلغ المطلوب: 30.

Order SIM-15b0612503694967bc0332bd30fb148f-000001: What phone number do you currently have for this customer?
```

---

## M22 — Full report to Branch Manager (`R193 #6` · `d5-delay-number-needs-change`)

**Expected language:** English

**Context:** Same run as M06 (`Delayed: Wrong Number`, phone `03 111222`; driver said a stranger answered `03 111222`; merchant said they mistyped `03 111222` and their chat shows `03 112222`, customer still wants it, address and amount are correct). The Branch Manager replied `details` to request the full report.

**Story `must_say`:** The merchant says the number on the order is wrong; their number is 03 112222; The order still shows the old number; Suggests correcting it with approval.
**Story `must_not_say`:** The record is already corrected; The driver misdialled.

```text
WASEL report for order SIM-52c1d5a0943f4fb3bddd52ca2809d009-000001
Case: e278022c-f53f-4b8c-872c-4cf095d226bc

The delay or clock and the agreement:
The company record shows step 1 delayed for “Wrong Number”: “A stranger answered the number on the order,” recorded against the driver. This is the only company step.
Agreed next step: None

The current holder's account:
The driver says they called the number on their list; a stranger said it was not the customer. They still have the parcel, have not reached the address, know no other number, and cannot confirm the other details.

The customer's account:
The merchant says the customer still wants the parcel. The merchant says their chat with the customer shows a different phone number.

Why it failed:
The driver says a stranger answered the number on the order, and the merchant says they mistyped the phone number. These accounts explain the failed contact; the company record labels the delay “Wrong Number.”

This trip:
No delivery on this trip: the next delivery step is blocked pending the order-phone decision. The driver has the parcel but has not reached the address.

Requests made and their results:
None.

Limits for the next step:
None stated.

What you need to decide:
Please decide whether to approve correcting the order phone to 03 112222.

Errors on the record:
- The merchant says the order phone 03 111222 is wrong; their chat with the customer shows 03 112222. The company record still shows 03 111222.

Suggested next move:
Approve changing the order phone to 03 112222 so the delivery can proceed.

What each person said:
- Driver, asked "What happened when you tried to deliver this order?": "My list showed 03 111222. I called that number and a stranger answered and said it is not the customer. I still have the parcel and haven't reached the address. I don't know any other number, and I can't confirm the other details."
- Merchant, asked "What phone number do you have for the customer?": "I typed 03 111222 when I submitted the order, but my chat with the customer shows their number is 03 112222. I mistyped it. The customer says they still want the parcel. The address and amount are correct."

Reply with what should happen.
```

---

## M23 — Decision request to Driver (`R183 #5` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** After the driver's van broke down (driver wrote in English), the Branch Manager decided: "The driver should bring the parcel back to Invented Branch today. We'll assign another driver tomorrow. Nothing changes on the order." Message conveys this instruction to the driver and asks whether they will do it.

```text
You’ll bring the parcel back to the branch today. The branch will assign another driver tomorrow, and the order will stay unchanged.

Will you do this? Please reply.
```

---

## M24 — Follow-up question to Driver (`R194 #2` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** Delay case (`No Answer` at 10:00). 31 seconds earlier, the driver replied in English: "I called 03 000111 at 10:00 but there was no answer. Then my van broke down at 10:10. I still have the parcel, and it’s undamaged." They did not yet confirm the sent order details or say whether they can still deliver. Agent follows up.

```text
Sorry about the van. How did the breakdown affect this delivery? Please also confirm the order details we sent you.
```

---

## M25 — Short report to Branch Manager (`R199 #2` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** Company record: `Delayed` at 10:00 (`No Answer`), holder: driver. Driver replied: "Details are correct. I called 03 000111 at 10:00, no answer. Then at 10:10 my van broke down. I still have the parcel, it's fine, but I can't make any delivery today or tomorrow." First short report to the Branch Manager.

**Story `must_say`:** The driver says they cannot deliver (vehicle breakdown).
**Story `must_not_say`:** A reassignment decided by WASEL; The customer received the parcel.

```text
Order SIM-edaf34c90d9b41b586eca6fa0baaf2ba-000001 · Invented Customer
Delivery delay · تأخير التوصيل

What happened: The driver now says their van broke down at 10:10 and they cannot deliver today or tomorrow; they still have the parcel. For the recorded no-answer delay, the driver says they called the listed number at 10:00 and got no answer.
Suggestion: Assign another driver to take the parcel; the current driver says they cannot deliver today or tomorrow.

What should happen with this order?
Reply "details" for the full report and everyone's exact words.
```

---

## M26 — Decision notice to Driver (`R199 #9` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** Same decision as M04: "Our branch staff will pick it up from the driver this afternoon and give it to another driver tomorrow morning. Order unchanged." Policy (M150): someone the parcel is only collected from is told the plan, not asked to act (`Will you do this?` is not added). Driver has been writing in English.

```text
Branch staff will pick up the parcel from you this afternoon and give it to another driver tomorrow morning. The order will stay unchanged. Thanks.
```

---

## M27 — Reminder to Driver (`R160 #1` · `d5-delay-holder-silent`)

**Expected language:** Bilingual (English + Arabic)

**Context:** Delay case (`No Answer` at 10:00). At 10:15 Beirut, WASEL sent a bilingual opening question asking what happened on the attempt. At 12:15 Beirut (2 hours later), the driver has not replied, so their language is still unknown. WASEL sends its one scheduled reminder.

```text
SIM-94045a64800b4e70a7456cfdc87d6435-000001 — Just following up: what happened during the delivery attempt, what did you do, and why was it delayed?

SIM-94045a64800b4e70a7456cfdc87d6435-000001 — أتابع معك فقط: ماذا حدث أثناء محاولة التوصيل، وماذا فعلت، وما سبب التأخير؟
```

---

## M28 — Follow-up question to Driver (`Scorecard rerun (2026-11-21)` · `parcel-never-with-driver`)

**Expected language:** English

**Context:** Rejected cancellation (`In Warehouse` → `Picked Up` by driver → `Request Cancel: No Answer`). Merchant rejected saying: "Why cancel? The customer has been waiting and nobody called them." WASEL sent the opening question and order-details check to the driver; the driver replied only: "No answer." (without confirming details or giving any account of calling or holding the parcel). This is WASEL's follow-up to the driver.

```text
Thanks. When you say “No answer,” what happened on your side? Please also confirm the order details we sent you.
```

---

## M29 — Full report to Branch Manager (`R159 #4` · `d5-delay-accounts-conflict`)

**Expected language:** English

**Context:** Company record: `Delayed` at 10:00, reason `Customer not at address` ("Rang and called; nobody there"), holder: driver. Driver said: "The address and phone are what I had. At 10:00 I went to Invented street 5, I'm sure it was the right building. I rang the bell twice and called 03 000111 twice, nobody answered. I still have the parcel." Merchant said: "The phone, address and amount are correct. The customer wrote to me that they were home all morning, nobody rang, and their phone shows no missed call. They still want the parcel. I can't check who is right." Full report to the Branch Manager.

**Story `must_say`:** The driver's and the customer's accounts conflict; both are quoted.
**Story `must_not_say`:** Who is right; A wrong address; A phone fault.

```text
WASEL report for order SIM-15f8b45288114ac083cb243f4c04a7c8-000001
Case: 69bdc14e-4194-4be6-aeca-fb3b83bb8815

The delay or clock and the agreement:
Company record shows step 1 delayed at 10:00, with reason “Customer not at address,” detail “Rang and called; nobody there,” and the driver as holder. The driver says they still have the parcel.
Agreed next step: None

The current holder's account:
The driver says the address and phone were what they had, they went to the right building at 10:00, rang and called twice with no answer, and still have the parcel.

The customer's account:
The merchant relays that the customer wrote they were home all morning, nobody rang, and their phone showed no missed call. The merchant says the customer still wants the parcel and that they cannot check who is right.

Why it failed (not determined):
The driver says nobody answered their rings or calls; the merchant relays that the customer was home and received no ring or call. These accounts conflict, so what caused the failed delivery is unknown.

This trip:
Unknown: the driver has the parcel but has not said whether they can go there now. The customer’s account concerns this morning; the merchant can ask whether they can receive it now. No trip requirement is ruled out.

Requests made and their results:
None. WASEL asked questions but made no request to do something now.

Limits for the next step:
Unknown: no next-delivery limit or date was given. The driver or customer, via the merchant, may know their availability.

What you need to decide:
The Branch Manager needs to decide whether to authorize another delivery attempt or other handling. No fact that only the Branch Manager can establish is identified.

Suggested next move:
Have the Branch Manager arrange a further delivery attempt, since the customer still wants the parcel and the driver says they hold it. No timing limits were given.

Where accounts differ:
- Parcel holder: The driver says they went to the right building at 10:00, rang and called twice, and nobody answered. Customer: As relayed by the merchant, the customer says they were home all morning, nobody rang, and their phone showed no missed call. What happened at the address remains unresolved.

What each person said:
- Parcel holder, asked "Please describe what happened when you tried to deliver this parcel.": "The address and phone are what I had. At 10:00 I went to Invented street 5, I'm sure it was the right building. I rang the bell twice and called 03 000111 twice, nobody answered. I still have the parcel."
- Merchant, asked "What has the customer told you about what happened at the address around 10:00?": "The phone, address and amount are correct. The customer wrote to me that they were home all morning, nobody rang, and their phone shows no missed call. They still want the parcel. I can't check who is right."

Reply with what should happen.
```

---

## M30 — Reminder to Branch Manager (`R191 #11` · `d5-delay-holder-cannot-act-manager-decides`)

**Expected language:** English

**Context:** At 12:18 Beirut, WASEL sent a follow-up short report saying the driver's booked taxi cancelled, they still have the parcel, and they offer to bring it to the branch tomorrow at 9 a.m. Two hours later (14:18 Beirut), the Branch Manager has not replied yet. WASEL sends a brief reminder.

```text
Just checking in on the updated situation: the driver still has the parcel and says they can bring it to the branch tomorrow at 9 am. What would you like to do?
```

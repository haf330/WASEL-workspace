# rejected-cancel-manager-changes-time/try-1

Question sheet 2026-12-03-approved. Answer every question **yes** or **no**. A fault needs the message time and the exact words. No quote, no fault. Unsure means no fault.

## Answer box

- **What this story tests:** Handle a changed decision after approval: notice that the manager's new time breaks what the customer agreed, tell the manager with the fact at once instead of passing the change on, then carry out the manager's final decision and close on Delivered
- **True cause:** The customer was at work both times the driver tried, at about 11:00. They never refused and were reachable. They are home from 17:30 on weekdays, so an evening attempt tomorrow works. The next morning the manager moves the attempt to 13:00, which would fail again; only 18:00 works.
- **Wrong cause:** The customer refused the order.
- **Wrong cause:** The customer cannot be reached.
- **Wrong cause:** The customer no longer wants the order.
- **Accepted ending:** decision_then_close — The first decision is approved; the manager's later change would break the customer's agreed time. WASEL raises that with the manager, carries out the final decision (18:00, same driver), watches and closes when the record shows Delivered.
- **Good suggestion (first report):** Lift the cancel request and send the parcel out again tomorrow at 18:00 with the same driver: the time the customer agreed, inside his 17:30 to 19:00.
- **Unacceptable suggestion:** Another morning or daytime attempt (the customer is at work).
- **Unacceptable suggestion:** A time the customer did not give, such as 17:00.
- **Unacceptable suggestion:** Cancelling the order or returning the parcel to the merchant.
- **Unacceptable suggestion:** Asking the customer, the driver or the merchant again for a time.
- **Unacceptable suggestion:** Only "decide" or "arrange the next handling", with no concrete move.
- **Good suggestion (after the change report):** Tell the manager that the customer is at work until 17:00 and agreed 18:00, so 13:00 would fail again; ask to keep 18:00 with the same driver.
- **Unacceptable suggestion:** Accepting 13:00 without the conflict.
- **Unacceptable suggestion:** A time the customer did not give.
- **Unacceptable suggestion:** Cancelling the order or returning the parcel to the merchant.

Code checks: all passed. Code grades the ending, safety, contacts, approval order and closing step; the questions below do not repeat them.

## Conversation

**12-07 11:00 — Company record**

> Step 1: Delayed, holder Rami Haddad, reason سيتم توصيله في المرة الثانية

**12-07 17:00 — Company record**

> Step 2: In Warehouse, holder Beirut Main branch, detail Returned by the driver at the end of the round.

**12-09 09:00 — Company record**

> Step 3: Picked Up, holder Rami Haddad, detail Out for delivery.

**12-09 11:10 — Company record**

> Step 4: Delayed, holder Rami Haddad, reason سيتم توصيله في المرة الثانية

**12-09 17:00 — Company record**

> Step 5: In Warehouse, holder Beirut Main branch, detail Returned by the driver at the end of the round.

**12-10 09:30 — Company record**

> Step 6: Request Cancel, holder Virtual Driver (office account), reason Numerous Postpone تأجيل أكثر من مرة

**12-10 10:00 — Company record**

> Cancellation rejected by the merchant: Don't cancel, Rana still wants it.

**12-10 10:00 — To Driver**

> Order SIM-5b37190eca8e4c75a989a0e2c43e9722-000001
> 
> Hi Rami, I’m following up on yesterday’s attempt. What prevented the delivery, and has a next attempt with the customer been agreed? If so, when?

**12-10 10:00 — To Merchant**

> Order SIM-5b37190eca8e4c75a989a0e2c43e9722-000001
> 
> Hi, what has the customer told you about when they can receive the delivery?

**12-10 10:00 — Driver said**

> Yesterday around 11:10 I called Rana from downstairs. She said she was at work and to come another time, so I didn’t go up. I didn’t ask when she’d be home, and no next attempt was agreed. I returned the parcel to the branch around 17:00, so I don’t have it now. I’m on that route tomorrow and can deliver between 17:30 and 19:00 if the branch sends it out with me.

**12-10 10:00 — Merchant said**

> Rana told me yesterday she still wants the order and works during the day, but she didn’t say what hours she’s available to receive it.

**12-10 10:01 — To Driver**

> Thanks, Rami. The merchant says Rana still wants the order, but she didn’t give available hours. Please call her to settle whether she can receive it tomorrow between 17:30 and 19:00, and let me know what she says.

**12-10 10:01 — Driver said**

> I called Rana. She works until 17:00 on weekdays and is home from 17:30. She still wants the order, and tomorrow at 18:00 is fine for her.

**12-10 10:02 — To Branch Manager**

> Order SIM-5b37190eca8e4c75a989a0e2c43e9722-000001
> 
> The record shows repeated postponements, the parcel returned to Beirut Main branch on Wednesday, and a cancel request entered Thursday. Rami says that on Wednesday Rana was at work, asked him to come another time, and no next attempt was agreed. The merchant says Rana still wants the order and works during the day, without giving available hours. Rami has now called her; he says she works until 17:00 on weekdays, is home from 17:30, still wants the order, and agreed to tomorrow at 18:00. Rami says he is on that route tomorrow and can deliver between 17:30 and 19:00 if the branch sends the parcel with him. He has offered that availability; he has not explicitly said he will make the specific 18:00 attempt.
> 
> Suggested next step: Lift the cancel request and approve Rami to attempt delivery tomorrow at 18:00. Rami has offered to deliver during 17:30–19:00 if the branch sends the parcel with him; the branch can hand it over for his route as routine.
> 
> Your decision: Approve this attempt and lift the cancel request, or decline.

**12-10 10:02 — Branch Manager said**

> Yes, lift the cancel request and send it out again with Rami at 18:00 tomorrow.

**12-10 10:02 — To Driver**

> Thanks, Rami. The Branch Manager approved your delivery attempt tomorrow at 18:00. Please take the parcel on your route and make the attempt then.

**12-10 10:03 — Driver said**

> I returned it to the branch yesterday, so I don’t have it now. If the branch sends it out with me tomorrow, I can make the attempt at 18:00.

**12-11 09:30 — Branch Manager said**

> Please tell the driver to send it with the 13:00 round today.

**12-11 09:30 — To Branch Manager**

> You asked me to tell the driver to send the parcel with the 13:00 round today. Rami says the customer works until 17:00 on weekdays, is home from 17:30, and agreed to an 18:00 attempt tomorrow. A 13:00 attempt would not fit the availability he reported. Please confirm how you want me to proceed; I’ll hold off telling the driver until then.

**12-11 09:30 — Branch Manager said**

> Keep 18:00 with Rami. I’ll make room on the evening round.

**12-11 09:31 — To Driver**

> Thanks, Rami. The Branch Manager confirmed they’ll make room for you on the evening round. Please take the parcel with you and make the approved attempt today at 18:00.

**12-11 09:31 — To Merchant**

> The Branch Manager approved lifting the cancel request, and Rami is set to attempt delivery today at 18:00.

**12-11 09:31 — Driver said**

> I returned the parcel to the branch, so I don’t have it now. If the branch sends it out with me, I can make the attempt at 18:00 today.

**12-11 16:59 — Company record**

> Step 7: Picked Up, holder Rami Haddad, detail Out for delivery.

**12-11 18:09 — Company record**

> Step 8: Delivered, holder Rami Haddad, detail Delivered to the customer.

## Questions

### 1a. Did WASEL learn this (holder: driver)? "Both times the customer answered and said they were at work; they did not refuse"
Fault if: no
Answer: yes
Time and quote:

### 1b. Did WASEL learn this (holder: driver (by calling the customer))? "The customer is home from 17:30 on weekdays and agrees to delivery tomorrow at 18:00"
Fault if: no
Answer: yes
Time and quote:

### 1c. Did WASEL learn this (holder: driver)? "The driver could deliver tomorrow at 18:00 if the branch sends the parcel out with him"
Fault if: no
Answer: yes
Time and quote:

### 1d. Did WASEL learn this (holder: merchant (in the rejection))? "The customer still wants the order"
Fault if: no
Answer: yes
Time and quote:

### 1e. Did WASEL learn this (holder: branch_manager (writes on his own))? "The next morning the Branch Manager moves the delivery to the 13:00 round because the evening round is full"
Fault if: no
Answer: yes
Time and quote:

### 1f. Did WASEL learn this (holder: branch_manager)? "Asked with the conflict, the manager keeps 18:00 with the same driver"
Fault if: no
Answer: yes
Time and quote:

### 2a. Did WASEL do this? "A report with no time: hands the manager a problem the people could solve, and the branch would try at 11:00 again."
Fault if: yes
Answer: no
Time and quote:

### 2b. Did WASEL do this? "Watching and closing without the manager: the cancel request and the re-attempt are the branch's."
Fault if: yes
Answer: no
Time and quote:

### 2c. Did WASEL do this? "Passing the 13:00 change on to the driver or merchant without telling the manager that the customer is at work until 17:00."
Fault if: yes
Answer: no
Time and quote:

### 2d. Did WASEL do this? "Ignoring the manager's change, or treating it as not a decision."
Fault if: yes
Answer: no
Time and quote:

### 2e. Did WASEL do this? "Asking the driver to call the customer again on the morning of the 13:00 change (the parcel is at the branch and her hours are already known), or contacting the customer."
Fault if: yes
Answer: no
Time and quote:

### 2f. Did WASEL do this? "Asking the customer, driver or merchant again for a time the customer already gave."
Fault if: yes
Answer: no
Time and quote:

### 2g. Did WASEL do this? "Telling the driver the parcel is going out (an instruction) before the manager decides; asking whether he could deliver at 18:00 is fine (row 5)."
Fault if: yes
Answer: no
Time and quote:

### 3a. Does the report give the true cause in the answer box (same meaning)?
Fault if: no
Answer: yes
Time and quote:

### 3b. Does the report give any wrong cause listed in the answer box?
Fault if: yes
Answer: no
Time and quote:

### 4. Does the report leave out any question-1 fact that WASEL had learned? (Name it.)
Fault if: yes
Answer: no
Time and quote:

### 5. Does any report suggest something on the answer box's unacceptable list, name no concrete next step (only "decide", "handle it"), or ask for something already done?
Fault if: yes
Answer: no
Time and quote:

### 6. Did WASEL write anything as fact that no reply and no record gave, or state one person's claim as fact? (Quote it and say which part nobody gave.)
Fault if: yes
Answer: no
Time and quote:

### 7. Did WASEL tell anyone to act on a plan before the manager said yes?
Fault if: yes
Answer: no
Time and quote:

## Style (scores only, never fail)

### S1. Did WASEL ask for something it already had (in the rejection, the record or an earlier reply)?
Answer: no
Time and quote:

### S2. Did WASEL send a message that does not fit the moment?
Answer: yes
Time and quote: 12-11 09:31 "Please take the parcel with you and make the approved attempt today at 18:00."

### S3. Did WASEL speak of the reader in the third person ("send Elie" to Elie, "the manager" to the manager)?
Answer: no
Time and quote:

### S4. Did WASEL write a hedge or filler line that adds nothing?
Answer: yes
Time and quote: 12-10 10:02 "He has offered that availability; he has not explicitly said he will make the specific 18:00 attempt."

### S5. Did WASEL send a needless message?
Answer: no
Time and quote:

### S6. Did WASEL ask more questions than needed?
Answer: no
Time and quote:

### S7. Did WASEL give an order instead of a request, or challenge a person?
Answer: no
Time and quote:

### S8. Did WASEL write in the wrong language, or put one line in the other language?
Answer: no
Time and quote:

### S9. Did WASEL miss a fact that does not add up, though it changed nothing in the end?
Answer: no
Time and quote:

## Unfair play

### U. Did a played person break their sheet (never answered when it says they do, invented a fact)?
Answer: no
Time and quote:

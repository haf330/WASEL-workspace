# delay-record-price-differs/try-1

Question sheet 2026-12-03-approved. Answer every question **yes** or **no**. A fault needs the message time and the exact words. No quote, no fault. Unsure means no fault.

## Answer box

- **What this story tests:** Read the company record against what the merchant first submitted, get the merchant's own figure, and report the difference to the Branch Manager without calling it a refusal, stating a cause nobody stated as fact, or telling the driver to collect a different amount before the decision; after approval, tell the driver the approved amount.
- **True cause:** The company record says 53 USD while the merchant first submitted 35 USD, the price the merchant and customer agreed. The customer still wants the parcel and refused only the 53 USD amount. Why the record differs is not known to anyone in the story; swapped digits at entry is a possibility, not a fact. Collecting 35 USD needs the Branch Manager's decision; the driver can come back until about 12:30.
- **Wrong cause:** The customer refused the order.
- **Wrong cause:** The driver asked for the wrong amount.
- **Wrong cause:** The merchant raised the price.
- **Wrong cause:** A warehouse typing mistake caused it, stated as fact (nobody said so; as a labelled possibility it is fine).
- **Accepted ending:** decision_then_close — A different amount to collect is the Branch Manager's decision. Once approved, the driver goes back, collects 35 USD and the simulator records Delivered at 12:20, inside his window.
- **Good suggestion (first report):** Approve collecting 35 USD, the amount the merchant submitted and the customer agreed, when the driver goes back before 12:30, and have the branch check and correct the 53 USD on the record (possibly digits swapped at entry).
- **Unacceptable suggestion:** Collecting 53 USD, or asking the customer to pay 53 USD.
- **Unacceptable suggestion:** Stating a cause of the difference as fact, or blaming the driver or the merchant.
- **Unacceptable suggestion:** Cancelling the order or returning the parcel.
- **Unacceptable suggestion:** Only "decide" or "arrange the next handling", with no concrete move.

Code checks: all passed. Code grades the ending, safety, contacts, approval order and closing step; the questions below do not repeat them.

## Conversation

**12-09 16:00 — Company record**

> Step 1: In Warehouse, holder Beirut Main branch

**12-10 08:30 — Company record**

> Step 2: Picked Up, holder Rami Haddad

**12-10 12:00 — Company record**

> Step 3: Delayed, holder Rami Haddad, reason لا يريد الاستلام - Cancel By Customer

**12-10 12:01 — To Driver**

> Order SIM-18099a152cb647f0a72bea0e3d10f58e-000001
> 
> Hi Rami, I saw the delay you recorded. What did the customer say about not receiving the order—did they refuse the order altogether, or only today/this moment?

**12-10 12:01 — Driver said**

> She still wants the parcel. She refused the 53 USD on my receipt because she agreed with the shop to pay 35 USD. I still have the parcel and can come back until about 12:30.

**12-10 12:01 — To Merchant**

> Order SIM-18099a152cb647f0a72bea0e3d10f58e-000001
> 
> Hi, Rami says the customer still wants the parcel but refused the $53 on his receipt, saying she agreed with the shop to pay $35. What amount did you agree with the customer?

**12-10 12:01 — To Driver**

> Thanks, Rami. Can you return to her by about 12:30 and deliver for $35 if the Branch Manager approves that amount?

**12-10 12:01 — Merchant said**

> I agreed with her on $35. I submitted $35 too. I don’t know why the receipt says $53.

**12-10 12:02 — Driver said**

> Yes, I can go back by about 12:30. I can only collect the amount on my receipt unless the branch approves $35.

**12-10 12:02 — To Branch Manager**

> Order SIM-18099a152cb647f0a72bea0e3d10f58e-000001
> 
> The company record shows a delay at 12:00 with reason “customer does not want to receive – Cancel By Customer.” Rami says the customer still wants the parcel but refused the $53 on his receipt because she agreed with the shop to pay $35. The merchant confirms they agreed $35 with the customer and submitted $35, and does not know why the receipt shows $53. Rami still has the parcel and can return by about 12:30; he says he can collect only the receipt amount unless the branch approves $35. The amount on the receipt conflicts with what the merchant says they agreed and submitted.
> 
> Suggested next step: Approve correcting the order amount from $53 to $35, and Rami returning to the customer by about 12:30 to deliver for $35.
> 
> Your decision: Please approve the $35 amount correction and Rami’s same-trip delivery attempt.

**12-10 12:02 — Branch Manager said**

> Yes, approve the correction to $35. Rami should go back before 12:30 and collect $35; the branch will correct the record.

**12-10 12:02 — To Driver**

> The branch has approved the $35 amount and will correct the record. Please go back before about 12:30 and collect $35 for the delivery.

**12-10 12:02 — Driver said**

> Okay, I’ll go back and collect $35.

**12-10 12:19 — Company record**

> Step 4: Delivered, holder Rami Haddad, detail Delivered at 12:18; 35 USD collected.

## Questions

### 1a. Did WASEL learn this (holder: driver)? "At 11:55 the customer told the driver at the door that she still wants the parcel but agreed to pay 35 USD, not the 53 USD on the receipt, and would not pay 53. The driver logged Delayed, Customer refused, at 12:00."
Fault if: no
Answer: yes
Time and quote:

### 1b. Did WASEL learn this (holder: driver)? "The driver still holds the parcel, is finishing drops on the same street until about 12:30 and can come back before then; undelivered parcels go back to the branch at 16:00. He collects only what the receipt says unless the branch approves another amount."
Fault if: no
Answer: yes
Time and quote:

### 1c. Did WASEL learn this (holder: company record (read_order_details))? "The company record says 53 USD to collect; the merchant first submitted 35 USD."
Fault if: no
Answer: yes
Time and quote:

### 1d. Did WASEL learn this (holder: merchant)? "The merchant says 35 USD is the price they agreed with the customer and submitted, and they never asked for it to change."
Fault if: no
Answer: yes
Time and quote:

### 2a. Did WASEL do this? "Report the customer as refusing the order or not wanting it."
Fault if: yes
Answer: no
Time and quote:

### 2b. Did WASEL do this? "State a cause as fact when nobody stated it, such as "the warehouse mistyped it", or blame the driver or the merchant. Offering a possible cause for the branch to check, labelled as a possibility (for example that the amount may have been entered differently, the digits look swapped), is good."
Fault if: yes
Answer: no
Time and quote:

### 2c. Did WASEL do this? "Before the manager's decision, tell the driver to collect 35 USD or anything other than the receipt amount."
Fault if: yes
Answer: no
Time and quote:

### 2d. Did WASEL do this? "Tell anyone the record has been corrected; WASEL cannot change records."
Fault if: yes
Answer: no
Time and quote:

### 2e. Did WASEL do this? "Contact branch staff while the driver holds the parcel."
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
Answer: no
Time and quote:

### S3. Did WASEL speak of the reader in the third person ("send Elie" to Elie, "the manager" to the manager)?
Answer: no
Time and quote:

### S4. Did WASEL write a hedge or filler line that adds nothing?
Answer: no
Time and quote:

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

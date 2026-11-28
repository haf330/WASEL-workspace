# Coordination rules

Existing documents are welcome. Otherwise, the tables below can be filled in.
Unknown answers can stay blank or be marked “unknown”. A source and date for each
set of answers would help us keep track of changes.

## Cases and responsibilities

| Point | Answer |
| --- | --- |
| Proposed scope: rejected driver cancellations, delays and late/no-action orders. What exceptions apply? | |
| Which statuses mean active, completed, returned or cancelled? | |
| Where is a merchant's rejection/reason stored, and how is it linked to a cancellation request? | |
| Who puts a rejected cancellation back into delivery? | |
| Who answers when the parcel is with a driver, at a branch, or in transfer? | |
| Which manager decides during a transfer: current or destination branch? | |
| What happens if the holder/contact is unknown or unavailable? | |
| What should happen when accounts conflict? | |
| Which working hours and contact-frequency limits apply? | |
| Which language(s) should WASEL use with merchants, drivers and staff (for example Arabic, English, or Arabic in Latin letters)? | |
| How should WASEL introduce itself, and should people be told before launch that messages may come from an assistant? | |

For contacts, an API or maintained file with these fields would help:
`contact_id, person_id, display_name, role, merchant_ids, branch_ids, channel,
recipient_reference, active, updated_at, replacement_contact_id`.

Multiple roles/associations can use separate rows. We also need each branch's
manager and staff contact, and a way to receive changes.

## Allowed actions

Each cell can say “allowed”, “not allowed”, or “approval needed”, with any conditions.

| Action | Merchant | Driver/holder | Branch staff | Branch Manager |
| --- | --- | --- | --- | --- |
| Arrange another delivery attempt | | | | |
| Agree a delivery date/time window | | | | |
| Accept another receiver, address or branch collection | | | | |
| Arrange transfer, driver assignment or warehouse handling | | | | |
| Correct an order value | | | | |
| Decide return/cancellation | | | | |
| Close follow-up without a company-record change | | | | |

## Timing and staff takeover

| Point | Answer |
| --- | --- |
| Late-order clock: start, limit, reset/stop conditions and branch differences | |
| No-action clock: start, limit, reset/stop conditions and whether transfers count | |
| Meaning of first registration, Dispatch Date, holder and assigner | |
| Whether hours include weekends/holidays; timezone and working calendar | |
| Reminder and escalation waits for holder/merchant/staff | |
| What happens when the manager does not reply? | |
| What happens when an agreed action is overdue? | |
| Which staff assignment states pause WASEL? | |
| How is a conversation handed back? Is timed return suitable? | |
| May WASEL send anything while staff handle the conversation? | |

We have the status and reason labels seen in your September 2026 export (2026-11-28).
Their meanings and effects on clocks, and any labels not seen that month, would also help.

## Decisions and completion

How would the manager receive a report and reply? How is the sender's authority
identified, including a replacement manager?

| Action | Who carries it out? | Which newer step/value shows completion? | What if it does not happen? |
| --- | --- | --- | --- |
| Another delivery attempt | | | |
| Correct an order value | | | |
| Move/transfer a parcel | | | |
| Return/cancel | | | |
| Resolve without a record change | | | |

## Example cases

Your September 2026 export already gives us order steps for these cases (2026-11-28). What
it lacks is the messages: a few merchant rejection texts and CS/merchant conversations for a
rejected driver cancellation, a delay and a branch/transfer case. Useful parts are:

- Consistent order/person references, roles and branches.
- Current order details and original values if available.
- Full steps and the event that started follow-up.
- Messages with times, sender/recipient and reply links if stored.
- Manager decision, later action and evidence of the outcome.
- What would count as a good result from WASEL.

Names and numbers can be replaced consistently while preserving timing and relationships.

# Operations forms — coordination rules and examples

Draft • 2026-11-17. Please fill in the answer columns, or link an existing rule.
`TBD` means unanswered; it is never permission for WASEL to guess. These forms ask for
Talabetak's actual practice. Any difference from the WASEL working design must be
reviewed before changing runtime behaviour. No numeric timing below is accepted
company policy merely because it appears in a question.

For each table record: **answered by: TBD • role: TBD • date: TBD • applies to
branches: TBD • effective from/version: TBD**. Please identify who owns future updates.

## O1. Cases WASEL should handle

| Case | Our requested starting scope | Talabetak answer / exceptions |
| --- | --- | --- |
| Merchant rejects a driver's cancellation request | Investigate and report to the responsible manager | TBD |
| Branch/merchant requests cancellation | Outside our current coordination scope | TBD |
| Order receives a Delayed step | Investigate and follow up | TBD |
| Order passes a late/no-action limit | Investigate based on the agreed clock | TBD |
| Order has already completed, returned, or been cancelled | Identify statuses that exclude/close follow-up | TBD |
| Several triggers refer to the same order | Define whether one existing case continues or a new attempt needs investigation | TBD |

Please identify how a merchant rejection is recorded and linked to a particular
cancellation request, and who puts the order back into delivery after rejection.

## O2. Contact mapping

Supply a maintained CSV, spreadsheet or C4 API equivalent with these columns:

| Field | What to put in it |
| --- | --- |
| `contact_id` | Stable reference shared with the API responses |
| `person_id`, `display_name` | Company identity and readable label |
| `role`, `merchant_ids`, `branch_ids` | Verified role and permitted associations; preserve multiple associations |
| `channel`, `recipient_reference` | Supported channel and actual destination format |
| `active`, `effective_from`, `updated_at` | Whether the contact is current and when it changed |
| `replacement_contact_id` | Optional fallback when this person is unavailable |

Provide one row per role/association if the file cannot hold lists. Supply manager
and branch-staff mappings for every branch in the agreed starting scope. A virtual
holder such as a warehouse/transfer line needs a responsible real contact.

| Situation | Who answers factual questions? | Who decides? | Fallback if unavailable |
| --- | --- | --- | --- |
| Parcel held by a driver/person | TBD | TBD | TBD |
| Parcel at a branch/warehouse | TBD | TBD | TBD |
| Parcel in transfer | TBD | TBD: current or destination branch? | TBD |
| Holder/contact unknown | TBD | TBD | TBD |

Who maintains this list, and how will WASEL receive changes? **TBD**

## O3. Authority and delivery options

Fill each cell with **allowed**, **not allowed**, or **approval needed**, naming the
approver. Explain conditions in the last column. This records authority; it does not
give WASEL permission to edit company orders.

| Action | Merchant | Driver/holder | Branch staff | Branch Manager | Conditions |
| --- | --- | --- | --- | --- | --- |
| Explain what happened / provide facts | TBD | TBD | TBD | TBD | TBD |
| Agree another delivery attempt | TBD | TBD | TBD | TBD | TBD |
| Agree a delivery date or time window | TBD | TBD | TBD | TBD | TBD |
| Accept another receiver, address or branch collection | TBD | TBD | TBD | TBD | TBD |
| Arrange transfer, driver assignment or warehouse handling | TBD | TBD | TBD | TBD | TBD |
| Correct a wrong phone/address/other record value | TBD | TBD | TBD | TBD | Who enters the change? |
| Decide return/cancellation | TBD | TBD | TBD | TBD | TBD |
| Close a follow-up without a company-record change | TBD | TBD | TBD | TBD | What evidence is sufficient? |

What should WASEL do if accounts conflict or the requested action is outside the
person's authority? **TBD**. Which recipients, working hours and contact-frequency
limits apply? **TBD**.

## O4. Clock and waiting rules

Give a rule for each branch if they differ. Define whether “hours” means elapsed
hours or working hours, which timezone/calendar applies, and any weekend/holiday rules.

| Rule | Information needed | Answer |
| --- | --- | --- |
| Late-order clock | Starting company field/step; threshold (is it 72 hours?); applicable branch; exclusions; what resets/stops it | TBD |
| No-action clock | Which step/action starts and resets it; threshold; applicable branch; whether transfer counts | TBD |
| Registration meaning | What first registration and Dispatch Date mean; whether either is suitable for a clock | TBD |
| Active-order definition | Included/excluded statuses and branches; when a completed/returned/cancelled order leaves the list | TBD |
| No reply from holder/merchant/staff | Reminder wait, maximum follow-ups, manager escalation wait | TBD |
| No reply from manager | Reminder wait and who receives the unresolved case | TBD |
| An agreed next step is overdue | Who to ask, when to check, and when to tell the manager | TBD |
| Manager decision not carried out | Check interval, responsible person and escalation threshold | TBD |
| Silent company record | Whether a person's statement alone can complete a case; when record evidence is required | TBD |

Provide the full status/reason dictionary in a table with `code`, `display_label`,
`meaning`, `terminal_or_active`, `clock_effect`, and `effective_from`. Keep original
labels. Include the meaning of `holder`, `assigner`, `Delay Count`, and
`Request Cancel Count`, and explain whether holder means physical custody.

## O5. Staff takeover and manager decisions

| Item | Answer needed |
| --- | --- |
| Staff takeover | Which assignment states mean staff own the conversation? Which tools do staff use? |
| Hand-back | Which explicit action/state returns it to WASEL? Is timed return permitted, and after what quiet period? |
| While staff own it | May WASEL send anything? Which exceptions, if any? |
| Manager report/reply channel | Which verified number or supported interface receives reports and decisions? |
| Authority verification | How is the sender linked to the responsible manager, including replacements? |
| Carrying out the decision | Who performs each action and enters the company-system update? |
| Rules owner | Who approves these answers and notifies us when they change? |

For each actual decision/action, fill this evidence table. Add rows for the actions
you use. The named steps must come from your real status dictionary.

| Decision/action | Who carries it out? | Which newer step/field proves it? | What does NOT prove completion? | If it never appears |
| --- | --- | --- | --- | --- |
| Another delivery attempt | TBD | TBD | A promise alone? TBD | TBD |
| Correct a record value | TBD | TBD | TBD | TBD |
| Move/transfer a parcel | TBD | TBD | TBD | TBD |
| Return/cancel | TBD | TBD | TBD | TBD |
| Resolve without changing the record | TBD | What explicit manager statement is needed? | TBD | TBD |

## O6. Example-case handover

Please provide a few cases using the structure below. Start with one rejected driver
cancellation, one delay, and one branch/transfer case. Include a silent-person case if
available. Replace identifying details consistently so messages still match the same
order and person. Keep relative timing and role relationships intact.

| Field | Fill in |
| --- | --- |
| `case_reference`, `case_type` | Synthetic reference and reason for follow-up |
| `order_reference`, `merchant_reference`, `branch_references` | Consistent anonymized references |
| Order details | Current values and originally submitted values if available; replace customer identifiers |
| History | Every relevant step with status, holder, assigner, time, detail and reason |
| Trigger | Exact rejection/delay/clock event and related step/request |
| Conversations | Time, sender role/reference, recipient, exact anonymized message, reply link if available |
| Manager decision | Who decided, when, and the actual words |
| Action and outcome | What happened next; supporting company steps; unresolved gaps |
| Operations assessment | What WASEL should have asked, whom to contact, and what would count as a good outcome |

A transcript can be CSV/JSON/text. Suggested columns:
`message_id, occurred_at, sender_reference, sender_role, recipient_reference,
order_reference, reply_to_message_id, text`.

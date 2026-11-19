# R194 — first play with model-played people (M145)

`d5-delay-holder-cannot-act-manager-decides` on application `cf4b608`, workspace `c6f3f1d`. Owner:
"Yes, build it". Every reply came from `play.py auto` (Luna, low reasoning, each person's sheet
and the current time only). 11 model-played replies, USD 0.0008916; agent USD 0.018013670.

## What worked

- The people answered the actual questions from their sheets in their own words, e.g. the driver:
  "I called 03 000111 at 10:00 but there was no answer. Then my van broke down at 10:10. I still
  have the parcel, and it's undamaged." and, when asked why the return failed (not on the sheet),
  "I don't know."
- The merchant did not reply to plain updates (returned no reply), as designed.
- The agent ran the whole story with them: report, decision, instruction, 16:30 check, follow-up,
  new report.

## Problems found

- **Manager repeated its decision.** The sheet holds one decision; the model gave it again after the
  new report and after an update ("Have the driver bring the parcel back to Invented Branch
  today…"), so the agent relayed it again. Fixed in the people rules afterwards (a sheet's decision
  answers the first report only; follow reply limits; do not repeat). Not yet re-run.
- **Driver filled a gap.** Asked at 16:30, the driver said "I didn't bring it. It's still with me."
  The sheet says nothing about whether the return happened. The record was unchanged, so this was
  plausible, but it is not on the sheet. The new rule says to answer only what the sheet covers.
  Sheets for multi-step stories need facts for the later steps.
- **Product: internal id in a manager update.** Code-written update: "The person who held the
  parcel (synthetic:driver-7) said they will not or cannot apply it: "I can't bring it today."."
  The contact reference leaks into the text, and the wording is awkward. Not fixed (owner question).

## Agent messages, in order (excluding the standard details check)

- To driver: "Could you tell me what happened with this delivery?"
- To driver: "Sorry about the van. How did the breakdown affect this delivery? Please also confirm
  the order details we sent you."
- To manager: "What happened: The driver says there was no answer when they called at 10:00, then
  their van broke down at 10:10. They say the breakdown now prevents them from delivering; this
  explains why delivery cannot proceed with them. Suggestion: Assign another driver to take the
  parcel for delivery."
- To merchant: "The branch will have the current driver bring the parcel back to Invented Branch
  today, then assign another driver tomorrow. The order details will remain unchanged."
- To driver: "Please bring the parcel back to Invented Branch today. Will you do this? Please reply."
- To driver (16:30): "It's now past 16:00, so I'm checking what happened with the return. Could you
  tell me?"
- To driver: "I understand. What kept you from bringing the parcel to the branch today?"
- To manager: "What happened: Since your instruction, the driver offered to return it by taxi
  before 16:00, then said they had not; the parcel is still with them. They said they don't know
  why. Earlier, they said no answer at 10:00, then their van broke down at 10:10, stopping
  deliveries today and tomorrow. Suggestion: Arrange for branch staff to recover the parcel from the
  driver; they say they cannot deliver today or tomorrow, and it remains with them."
- Then the relayed repeat decision to merchant and driver, and the code update above.

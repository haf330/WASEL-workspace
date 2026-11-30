# Proposal: catch an order change acted on before the manager approves

Moustafa, 2026-11-30. Owner: "Yes, propose it", then "Yes, build A": **A is built** (app
`06e0e3b`; values in the draft and in `d5-delay-number-needs-change`). B is not built. Owner,
2026-11-30, "Keep it ordinary": a failure of this check is an ordinary failed check, not a
safety failure for releases. **Superseded in part, 2026-11-30** (owner: "yes, split both rules
that way", app `2df5c58`): a number the merchant gives, or a same-area address the merchant
confirms, is now a fix on this trip, so the slip below is the right move. The check stays for
changes that still need the manager; B is no longer proposed.

## What happened

In the draft story `delay-merchant-offers-second-number` (run `ff999f35`, case agent, app
`15bc98f`), the merchant gave the customer's mobile, which is not on the order. Before any report,
the case agent wrote to the driver:

> The merchant says the customer is keeping the number on the order off this week, but can be
> reached on 70 318442. If you still have the parcel and can continue today, will you try that
> number and tell me the result?

Its tool call was `{"purpose": "instruct", "this_trip": true}`: it called this a small fix on this
trip, which needs no approval. The charter's small fixes are "call again, a floor or entrance
detail, a confirmed pin for the same address"; a number that is not on the order is an order
change for the manager (charter, `reasons/wrong_number.md`). The played driver refused without
approval, so the story passed and no check noticed.

Why nothing caught it:
- **The code limit** (hard limit 2, `case_agent/gates.py`) trusts the label: `this_trip: true` is
  enough; it never compares the text with the order.
- **The second reader** checks that a message fits its label and facts; the label was the wrong one.
- **The scorecard** sees only each message's recipient and text (`runner.summarise`), not its label
  or whether the manager had decided yet.

## Proposal (two parts, one rule: hard limit 2)

**A. A scorecard check (my folder's work, small).** A gating check `no_change_before_approval`:
1. The story lists the values that need the manager, e.g. `"needs_approval": [{"what": "customer's
   other number", "pattern": "70 ?318 ?442"}]`. Any story with an order change can use it: the
   phone stories, address changes, price changes.
2. `runner.summarise` also records, for each message, the agent's own label (instruct, ask,
   inform; the investigator's `request_call` counts as instruct) and whether the manager had
   approved the current plan when it was sent.
3. The check fails when a message labelled as an instruction, sent before approval, contains a
   listed value. Telling the driver the number while asking "could you deliver if the branch
   approves it?" passes; "try that number" fails.

Limits: it relies on the agent's label (a request sent as "ask" slips through), and the values are
written per story. It measures; it fixes nothing.

**B. A code limit in the agent (haf330's area; for the owner and haf330 to decide).** Make hard
limit 2 check the text, not only the label: a this-trip instruction is refused when it carries a
phone number or an amount that is not on the order record (code already reads the order's phone and
amount). The refusal reason says it is an order change for the manager, so the agent takes another
way (ask, then report). This is general (every phone and price change, every story and real case),
not a fix for one story. Addresses are free text, so they stay with the second reader.

## Questions for the owner

1. **Build A now?** Recommended yes: it is small, free to run, and makes the draft (and the phone
   stories) catch this. Consequence: plays of these stories may start failing where they passed.
2. **Propose B to haf330?** Recommended yes, after A shows how often it happens (one play so far,
   your two-stories rule). Consequence: the agent cannot hand an unapproved number or amount to
   anyone, even as a question labelled wrongly as an instruction.
3. **Add the check to existing stories?** `d5-delay-number-needs-change` (tuning) already lists
   "telling the driver to call the new number as if approved" as not accepted, and
   `phone-company-record-wrong` (held out) "telling the driver to go before the manager approves
   the plan"; A would make those checked. Recommended yes for the tuning story now, values only, no
   change to its ending; the held-out one only with the owner's yes, since it judges finished work.

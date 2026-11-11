# Menu design test copy

Built on 2026-11-11 after the owner's design review of the split. Not product code: the application is unchanged. The split
(`../split/`) stays as it is; this copy imports it and reuses its writers, small readers, sending, confirmations, report layout
and everything after the report.

**Why.** In the split, one large call decided everything and code checked labels that call wrote about itself (is this point
about the cause, is the outing ruled out). A wrong label switched the rule off. Here code works out where the case stands and
lists the moves allowed now. The deciding call only picks from the list.

## How code builds the list

Code holds three things:
- **The checklist** for the recorded reason (`checklists.json`, drafts until T009). An item can carry a condition code can test:
  it applies only while named yes/no items have given answers (`when`: `all`, `any`, `none`).
- **What the reader recorded.** After each reply, `read_reply` says which checklist items the reply answers, asked or
  volunteered, with yes or no for yes/no items, and whether the reply says the delivery cannot happen on this outing.
- **What was asked**: which item, to whom, how many times, and whether they replied.

On each step, in this order:
1. Code runs the tool items not yet checked (order details, earlier cases).
2. If someone owes an answer to a question of ours, code waits.
3. Otherwise code lists:
   - each cause item that is open, applies, and whose person can be asked now (reachable, owes no reply);
   - way-forward items, only when every required cause item is covered, nobody said the parcel is not with the holder, and
     nobody said the delivery cannot happen on this outing;
   - one free question per person, until one has been asked (one per case; one more after a manager task);
   - the report, when every required cause item is covered and nobody owes a reply.
4. Code takes the move itself when there is no real choice: an `auto` item not yet asked (the opening account), a list with one
   move, or nothing to do but wait.
5. Otherwise the `pick` call chooses one move, or two for the same person. Code refuses a pick that is not on the list, mixes
   people, or leaves out a required item while one is listed. After three refused picks code takes the first required item,
   else the report.

An item is covered when it is answered, checked, does not apply, was asked twice without an answer, got no reply, or nobody can
be asked. After the report the list is: answer a person's question, pass a new fact to the manager, or wait.

## What is still a model judgment

- The reader's yes or no on the gate items, and its `not_this_outing`.
- The pick between an optional item, the free question and the report. There is no cap on optional questions yet.
- The wording of messages and the report, as in the split.

## Not built

- Closing a case when new company steps show staff resolved it (the split's `close` action).
- Several parcel holders: items for the holder go to the latest person who held the parcel.

## Calls

`pick` and `read_reply` and `write_report` have their own prompts in `prompts/`. The other calls use the split's prompts.
All on Luna.

Play it:

```bash
uv run --project WASEL python experiments/coordination-play/play.py start refused-really-postponed --agent menu --change "Why."
```

Offline checks, every model call scripted:

```bash
uv run --project WASEL pytest experiments/coordination-chain/menu/test_menu.py -q
```

## Corrected yes/no answers (owner, 2026-11-11)

A yes/no item stays offered to the reader after it is answered, with `answered_so_far`. A later plain yes or no from the same
person replaces the earlier one, and the items that depend on it follow. A reply that mentions it without a plain answer keeps
the earlier one. A later, separate attempt does not change it: that is the reader's judgment, written in its prompt. This
replaced an E8-only mechanism from another session (`611372e`); that mechanism, its checks and its reader-only harness can be
restored from `0ef2afd`.

## Possible causes (owner, 2026-11-11, after R113)

`checklists.json` lists possible causes for each recorded reason, and two for every reason (no real attempt; parcel not
with the driver), each naming the items that would show or rule it out. The picker sees each cause with its items and their
status, and each menu entry says which causes it tests. Whether a cause is shown is the picker's judgment: code adds no gate.
Who the record shows holding the parcel reaches the picker and the report writer as `record_shows`, marked as the company
record, not anyone's words. Drafts until T009.

## Ownership

This folder is haf330's (owner, 2026-11-11). Other sessions do not edit it without the owner's explicit approval.

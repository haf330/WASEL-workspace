# Menu design test copy

Built on 2026-11-11 after the owner's design review of the split. Not product code: the application is unchanged. The split
(`../split/`) stays as it is; this copy imports it and reuses its writers, small readers, sending, confirmations, report layout
and everything after the report.

**Why.** In the split, one large call decided everything and code checked labels that call wrote about itself (is this point
about the cause, is the outing ruled out). A wrong label switched the rule off. Here code works out where the case stands and
lists the moves allowed now. The deciding call only picks from the list.

## How it works now (owner, 2026-11-11): the agent thinks and chooses, code validates

1. Code runs the tool items (order details, earlier cases), sends the details to confirm, and asks the parcel holder for
   their account (item E0, marked `auto`). While someone owes an answer to our question, code waits.
2. Each reply is read by `read_reply`: what was said, and which checklist items it answers. A same-trip item is shown to
   the reader only once it was asked; a person's own "not on this trip" counts only in reply to a same-trip question, the
   customer's words passed on count at once. A later plain yes or no corrects an earlier one.
3. The choosing call (`pick`) writes `thinking` first, with no length limit, then chooses from the **whole checklist**:
   every item with its status, answer, the possible causes it tests, when it applies, and whether it can be asked now (with
   `not_now` saying why not), plus a question of its own (once per case) and the report.
4. Code validates against what code itself holds, never against labels the model writes about itself, and refuses with
   the reason:
   - an item already answered, asked twice, without reply, or whose condition is false;
   - a tool item (code checks those);
   - a person who owes a reply or was just messaged;
   - a same-trip item or the report while a required item is open; a same-trip item once the parcel is not with the
     holder or the trip is ruled out;
   - the report while someone owes a reply; two moves to different people; a second free question.
   After three refusals code takes the first askable required item, else the report, else waits. When only one move is
   possible, code takes it without a model call.
5. The writer words the chosen items; code sends and waits. The report writer writes the report.

The model's freedom: which item fits, in what order, the free question, and when the cause is clear enough to report.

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

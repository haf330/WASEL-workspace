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
2. Each reply is read once, as a whole, by `read_reply` (owner, 2026-11-12): what the person means, in one or two
   sentences; for each question we asked them, answered or not, with yes or no for a yes/no question; any other yes/no
   checklist question the reply settles with a plain yes or no (never a same-trip question, which is known only by
   asking); whether they take back something they said; a question they ask us. Code keeps each reply word for word:
   "what each person said" in the report shows their real words. A later plain yes or no corrects an earlier one.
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
   After three refusals the wake stops and the case is flagged for staff; code never chooses a question for the agent
   (owner, 2026-11-12). When only one move is possible, code takes it without a model call.
5. The writer words the chosen items; code sends and waits. The report writer writes the report.

The model's freedom: which item fits, in what order, the free question, and when the cause is clear enough to report.

## The customer's side and the agent's wording (owner, 2026-11-12)

C1, what the customer says happened, is required unless earlier words already give it: the reader may record it from a
merchant or driver reply without our asking, and code has the reader read the merchant's rejection note once at the
start for the checklist questions it settles (the note is not repeated in what each person said). The choosing call
writes the words of each chosen question for the case (`words`; `example_words` shows the file's wording); code still
checks the chosen id and that the words ask one thing.

## This trip (owner, 2026-11-12)

A delivery on the trip the parcel is on needs all four: the parcel with the driver (E4; the record counts as true unless
the driver says otherwise), the driver able to go there (F1, asked of him), the customer able to receive it (F5, asked
of the merchant, or recorded when the driver passes on the customer's words plainly), and what stopped it fixed or
fixable now (F6, asked of the merchant, or recorded from the driver). The company's allowance waits for T009. Each
same-trip item applies only while none of the others is no; when the customer cannot receive it, only another receiver
or place (F3) is left to ask about; one try now (F4) needs F1 and F5 yes. The agent and the report writer see
`this_trip`: each condition and whether a delivery on this trip is possible, ruled out or still open. Same-trip items
stay optional and come after the required cause items.

## Owner direction on waiting (2026-11-12)

While anyone owes an answer to our question, code waits and asks nobody else. This is tentative, "just till we get the
model reasoning correctly about the cases"; the aim is to leave room for back-and-forth between the agent and the people
in the loop. The rule that two questions in one step go to the same person stays too, to be revisited with it
(owner, 2026-11-12).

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

Superseded on 2026-11-12 by the simpler reader (step 2 above).

## Possible causes (owner, 2026-11-11, after R113)

`checklists.json` lists possible causes for each recorded reason, and two for every reason (no real attempt; parcel not
with the driver), each naming the items that would show or rule it out. The picker sees each cause with its items and their
status, and each menu entry says which causes it tests. Whether a cause is shown is the picker's judgment: code adds no gate.
Who the record shows holding the parcel reaches the picker and the report writer as `record_shows`, marked as the company
record, not anyone's words. Drafts until T009.

## Ownership

This folder is haf330's (owner, 2026-11-11). Other sessions do not edit it without the owner's explicit approval.

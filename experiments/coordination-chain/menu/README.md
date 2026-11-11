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

## Explicit E8 corrections — offline increment, 2026-11-11

E8 stays available to the reader after being answered. Its optional `said_index`
links the gate to a particular statement in that reply. A known answer changes
only through an explicit correction of its current active entry, in the same
thread/role/holder step, linked to the holder's own new yes/no statement. This also
updates N2/E3/E4 applicability under the existing draft conditions. Facts and asked
history remain in the existing trace; other gates retain their existing behavior.

See [literal traces, verification and limits](e8_correction_review_2026-11-11.md).
Old unlinked answers remain readable, with conservative replacement protection;
known-to-unknown withdrawal and switching to later attempts remain unresolved.
Live reader behavior is unverified; supplied outputs establish mechanics only.
Run both menu test modules with:

```bash
uv run --project WASEL pytest experiments/coordination-chain/menu -q
```

Use redesign application source/settings (`47c47d7`), as required by the imported
split; application main `3660ed6` lacks that branch's tools/settings. This increment
adopts no D1 or company policy and changes no product completion count.

## Reader-only validation — attempted, access denied, 2026-11-11

Seven fixed invented English cases and their prewritten answer key are in
[reader_cases.json](reader_cases.json). [reader_probe.py](reader_probe.py) calls only
`read_reply`, then inspects the existing projection without a coordinator or store.
Structural checks leave manual semantic review pending. An explicit `--live` flag
is required; outputs/ledger use a fresh directory under ignored workspace scratch.
A pass permits at most 21 attempts and USD 0.50 conservative reservations; it stops
on provider/schema/budget failure and makes no automatic second pass.

[Evidence and remaining work](reader_review_2026-11-11.md): L1 returned
`provider_access_denied`, with no completion; L2–L7 are unattempted. One request
reserved USD 0.0089437; actual charge is unknown. Live semantic validation remains
incomplete. No prompt, reducer, provider or credential change was made.

Offline checks (no credentials or model calls):

```bash
uv run --project WASEL pytest experiments/coordination-chain/menu -q
```

For an explicitly authorized fresh live pass, use the existing provider settings
and credentials, with application imports/settings from the exact redesign ref
(`47c47d7`), then run:

```bash
python experiments/coordination-chain/menu/reader_probe.py --live --settings /path/to/redesign/examples/coordination-decision.toml --credentials WASEL/.env --output scratch/reader-pass-new
```

Set `PYTHONPATH` to that redesign export's `src` or use its checkout/environment;
application main `3660ed6` lacks the required imports/settings. The configured
shared usage/diagnostics paths are not opened by this probe: it uses its own capped
ledger. Existing configured model/pricing/terms are recorded, with no fallback.
Access to the same endpoint must be restored before retrying; this command is not
an automatic startup, play or broad benchmark.

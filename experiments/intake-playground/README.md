# Intake playground

A local browser page for typing invented merchant messages and watching WASEL's real
intake loop work: the model proposes order details, application code checks them,
and the page shows the conversation beside the accepted fields, checks, review
summary and traces. It is a workspace experiment, not WhatsApp and not production.
The intake logic is imported from the application in `../../WASEL/`.

Dated notes from earlier previews (old ports, models, budgets and evidence) are in
[HISTORY.md](HISTORY.md). Product intent and screen layout: [PRODUCT.md](PRODUCT.md),
[DESIGN.md](DESIGN.md).

**Newer test chat (2026-11-17, P8):** the application's single service now serves its own
test chat (`python -m wasel_runtime --settings FILE serve --test-chat`, page `/test-chat`).
It drives the real service; see `WASEL/docs/service.md`. This playground and its pages stay
unchanged until the connected acceptance run (P9) passes, then they are retired (H1).

## Start

From the workspace root, with the application's environment (`uv sync` in `WASEL/`):

```bash
uv run --project WASEL python experiments/intake-playground/server.py --live --init-usage-ledger --port 8800
```

Use `--init-usage-ledger` once to create the unlimited application reservation ledger.
Omit it on later starts; it refuses to overwrite an existing file. `--usage-ledger PATH`
selects another ledger (default `WASEL/data/intake-usage.sqlite3`). Existing reported
cost history stays in `scratch/intake-playground/usage.sqlite3`; no history is reset.

Open http://127.0.0.1:8800/. Any free port works; a running server keeps its own
code and sessions, so start a new port after code changes instead of reusing an old
process. Ctrl+C stops it and loses ordinary in-memory conversations; front-door order drafts
can reopen after restart when the same topic-memory directory is used.

The key `OPENROUTER_API_KEY` comes from the environment or the ignored `WASEL/.env`
(`--credentials-file PATH` for another ignored file). It never reaches the browser
or exports. Without `--live` the page loads but no model calls are made, and there is
no scripted fallback conversation.

## Options

| Option | Effect |
| --- | --- |
| `--live` | Allow paid model calls; requires an initialized unlimited intake ledger. |
| `--usage-ledger PATH`, `--init-usage-ledger` | Select the application reservation ledger, or explicitly create it once. |
| `--routing-settings WASEL/examples/routing-intake.toml` | Use the real geographic resolver (Luna plus Google Places, Lebanon only) on the ignored private routing reference. Needs `--live`. Separate geographic usage ledger. |
| `--synthetic-submission` | After the merchant confirms, create the order in the local company simulator. Never a real company or recipient. |
| `--intake-only --background-directory scratch/intake-playground/<name>` | Confirm without geographic questions; a background worker resolves geography and submits later. Needs `--synthetic-submission`. |
| `--model`, `--provider`, `--backup-model`, `--backup-provider` | Replace the default `openai/gpt-6-luna` on `azure` (main and backup). Price and data-policy checks still apply. |
| `--front-door-directory PATH` | Keep the same topic database across restarts. |
| `--upgrade-front-door` | Explicitly upgrade that topic database to schema 17. |
| `--port` | Loopback port (default 8766). |

`--synthetic-submission` with `--live` also enables **Request pickup** (below).

Review-only (no submission) is the default. A typical full local run:

```bash
uv run --project WASEL python experiments/intake-playground/server.py --live --intake-only --synthetic-submission --background-directory scratch/intake-playground/background-orders --routing-settings WASEL/examples/routing-intake.toml --port 8800
```

## Using it

1. Type as the merchant in Arabic, English or Arabizi, invented data only. Enter
   sends; Shift+Enter adds a line.
2. Inspect the accepted fields, evidence, missing or conflicting details, checks
   and, once ready, the full summary. Confirm naturally or give corrections.
3. **Export conversation** downloads the case for review. **Show current state**
   rereads the session without new calls. **New conversation** starts over.

Code checks sources, field types and transition gates. It cannot prove that the
model understood a correction or asked the right question; read the replies.

## Pickup request (Stage 3)

With `--live --synthetic-submission`, **Request pickup** (beside New conversation)
stands in for the company menu choice; typed text never starts pickup. The chat
switches to the pickup conversation: WASEL lists the orders the simulated company
reports awaiting pickup and the invented pickup address, the model reads each reply,
and code sends one notice to the invented branch manager only after the merchant
confirms. **Back to order chat** returns to intake. Without those options the button
is disabled and its tooltip says why.

The **Pickup request (simulated)** panel shows the request state, merchant notes, the
exact notice delivered and each turn's model action and reported cost. **Add website
order** and **Mark collected** change only the simulated company. Each new request
lists every order still awaiting pickup, even ones in an earlier request; that is
playground behaviour, not the real rule (open). Pickup uses
`WASEL/examples/pickup-luna.toml` and its own ledger `WASEL/data/pickup-usage.sqlite3`
(run its `budget-init` once; see `WASEL/docs/pickup-coordination.md`), separate from intake usage. Unconfirmed pickup conversations live only in server memory.

## Limits and data

- Invented data only. Real customer data needs answers that are still open (T001).
- Ordinary conversations live in server memory. Front-door order drafts persist in
  its topic-memory directory. Explicit exports and synthetic submission files are
  saved separately under ignored `scratch/`.
- Intake spending is recorded in ignored `scratch/intake-playground/usage.sqlite3`
  with reported cost and token counts. Each new intake call also reserves US$0.06 in
  `WASEL/data/intake-usage.sqlite3` (or `--usage-ledger`). No spending limit applies.
  Reservations are cumulative bounds, not billed totals. Old call history stays as recorded;
  it is not retroactively reserved. Geographic calls keep their separate ledger.
- Per merchant turn: at most six intake model calls and,
  separately, twelve geographic model calls. 2,400 output tokens and 48 KB of
  request context per call; messages up to 6,000 bytes; 80 visible entries.
- The server listens on loopback only with a same-origin token check. It is not an
  authentication or hosting solution.

## Checks

Offline, no model calls:

```bash
uv run --project WASEL python -m pytest experiments/intake-playground -q --basetemp=scratch/pytest-playground
uv run --project WASEL python experiments/intake-playground/verify.py
```

Paid live probes (`--live` required; each script's docstring says what it covers):
`live_probe.py`, `live_semantic_probe.py`, `live_background_probe.py`,
`live_intake_repair_probe.py`, `live_price_evidence_probe.py`,
`live_contextual_probe.py`, `live_address_probe.py`,
`live_address_dialogue_probe.py`, `live_search_handoff_probe.py`. Keep their output
in ignored `scratch/`.

## Front door page (CR-4a), 2026-11-16

`--bursts` turns on message-burst handling (MB1): text waits 7 s of quiet (30 s longest) and
a burst is one turn; the page refreshes every 2 s and `/api/fd/settle` handles held messages
now. `live_burst_probe.py` is the real-model check (each run needs the owner's go-ahead); the
2026-11-16 result is in `burst_live_2026-11-16.md`.

With `--background-directory`, the background worker reports each order result through this
front door (OL1): labelled, with a next step, and one follow-up after an unknown result from
the simulator lookup. Existing front-door directories need `--upgrade-front-door` (schema 18).

`/front-door` (same server, same options) is one merchant chat routed by the application's
`FrontDoor`: company menu buttons (New order, Request pickup), labelled messages, tap buttons and
a "reply to this" link. **New order** runs the application's real intake turn
(`wasel_runtime.intake_turn`, CR-4b step 2) and **Request pickup** its real pickup conversation (live only with `--live`; pickup also needs
`--synthetic-submission`). **Coordination is simulated**: "Coordination asks (simulated)" injects
an invented question through the merchant outbox, and replies are only recorded. The clock
buttons move the front door's clock and run the draft timings. Order drafts store the real
`SingleOrderConversation.save()` state and restore it after restart (CR-4b step 1); use the
same `--front-door-directory` to reopen them. Topic memory goes to
`--front-door-directory` (default a new folder under `scratch/front-door-playground/`).
The application's `OrderTask` checkpoints unfinished orders after every turn, so active
orders as well as saved drafts survive a restart. `FrontDoorRuntime` runs the CR7 draft
rules at startup and every 60 seconds, serialized with incoming messages; clock buttons
still run them immediately. The timer stops on a failure; `timer_error` in the state shows
the error type. The server stops its timer on shutdown.

For an existing front-door database, start once with `--upgrade-front-door` and the same
`--front-door-directory`. The upgrade preserves saved drafts from the old single-account
playground format; an old unsaved in-memory order cannot be recovered. Existing synthetic
background application databases also require their own explicit upgrade before reopening:

```python
from pathlib import Path
from wasel_core.memory.database import SQLiteDatabase

SQLiteDatabase.upgrade(
    Path("scratch/intake-playground/background-orders/application.sqlite3"),
    dataset="synthetic",
)
```

CR-4a was live-checked before the move. The post-move intake-only replay passed (2 calls,
USD 0.000603715); exact messages are in [the replay record](cr4b_replay_2026-11-15.md).
Step 3's final live check (CR14) ran through real process restarts, confirmation and one
simulated submission, plus draft reopen and automatic reminder/deletion: 9 model calls,
USD 0.004708780. [Exact messages and findings](cr4b_final_live_2026-11-15.md) include an
expiry-date mismatch corrected offline and one reply exposing internal routing (still open).
`live_runtime_replay.py` is the opt-in runner; every new paid run needs its own CR12 go-ahead.
Its output must stay under ignored `scratch/`; it does not use Google or a real company/channel.


CR15 (2026-11-16) protects the fresh-summary confirmation follow-up in application code.
Other natural replies have a clearer instruction to keep company routing status private;
useful destination questions stay enabled. Six application regressions pass. The owner
kept this change offline; no new model calls were made. `live_reply_boundary_probe.py`
prepares a three-message check of a ready summary, a broad address and no more detail;
its `--live` option requires a later go-ahead and output stays under `scratch/`.

Confirmed synthetic orders now retain their accepted changes, source messages, summaries and
approval evidence in the application history store before handoff. Draft cleanup is unchanged.
Trusted local inspection: `SQLiteOrderHistory(database).timeline(review_key)`; the independent
application localhost viewer now supports confirmed-order inspection (CH2).
See `WASEL/docs/order-history.md`. Real-data retention remains unapproved.

CP1 connects this front-door/background composition to the history viewer across fresh
processes, with accepted and lost-reply/reconciliation scenarios. The reusable
[offline checkpoint](../acceptance-checkpoint/README.md) uses fixed interpretations, supplied
unresolved geography and the simulator. It loads no credentials and makes no paid calls.
The collection-only profile deliberately disables semantic review; this checkpoint does not
establish reasoning quality or real company/channel compatibility.

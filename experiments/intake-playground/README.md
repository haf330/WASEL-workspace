# Intake playground

A local browser page for typing invented merchant messages and watching WASEL's real
intake loop work: the model proposes order details, application code checks them,
and the page shows the conversation beside the accepted fields, checks, review
summary and traces. It is a workspace experiment, not WhatsApp and not production.
The intake logic is imported from the application in `../../WASEL/`.

Dated notes from earlier previews (old ports, models, budgets and evidence) are in
[HISTORY.md](HISTORY.md). Product intent and screen layout: [PRODUCT.md](PRODUCT.md),
[DESIGN.md](DESIGN.md).

## Start

From the workspace root, with the application's environment (`uv sync` in `WASEL/`):

```bash
uv run --project WASEL python experiments/intake-playground/server.py --live --port 8800
```

Open http://127.0.0.1:8800/. Any free port works; a running server keeps its own
code and sessions, so start a new port after code changes instead of reusing an old
process. Ctrl+C stops it and loses its in-memory conversations.

The key `OPENROUTER_API_KEY` comes from the environment or the ignored `WASEL/.env`
(`--credentials-file PATH` for another ignored file). It never reaches the browser
or exports. Without `--live` the page loads but no model calls are made, and there is
no scripted fallback conversation.

## Options

| Option | Effect |
| --- | --- |
| `--live` | Allow paid model calls (intake usage ledger). |
| `--routing-settings WASEL/examples/routing-intake.toml` | Use the real geographic resolver (Luna plus Google Places, Lebanon only) on the ignored private routing reference. Needs `--live`. Separate geographic usage ledger. |
| `--synthetic-submission` | After the merchant confirms, create the order in the local company simulator. Never a real company or recipient. |
| `--intake-only --background-directory scratch/intake-playground/<name>` | Confirm without geographic questions; a background worker resolves geography and submits later. Needs `--synthetic-submission`. |
| `--model`, `--provider`, `--backup-model`, `--backup-provider` | Replace the default `openai/gpt-6-luna` on `azure` (main and backup). Price and data-policy checks still apply. |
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
(run its `budget-init` once; see `WASEL/docs/pickup-coordination.md`), not the intake
allowance. Unconfirmed pickup conversations live only in server memory.

## Limits and data

- Invented data only. Real customer data needs answers that are still open (T001).
- Conversations live in server memory; nothing is saved except explicit exports
  and, with submission, the per-process SQLite files under ignored
  `scratch/intake-playground/`.
- Intake spending is recorded in ignored `scratch/intake-playground/usage.sqlite3`
  (US$2 intake allowance; keep this file). Geographic calls use the geographic
  ledger from the routing settings, which has no spending limit but records every
  call.
- Per merchant turn: at most six intake model calls (US$0.36 headroom required) and,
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

`/front-door` (same server, same options) is one merchant chat routed by the application's
`FrontDoor`: company menu buttons (New order, Request pickup), labelled messages, tap buttons and
a "reply to this" link. **New order** runs this playground's real intake turn and **Request
pickup** its real pickup conversation (live only with `--live`; pickup also needs
`--synthetic-submission`). **Coordination is simulated**: "Coordination asks (simulated)" injects
an invented question through the merchant outbox, and replies are only recorded. The clock
buttons move the front door's clock and run the draft timings. Drafts point at the in-memory
intake session, so they are lost when the server stops. Topic memory goes to
`--front-door-directory` (default a new folder under `scratch/front-door-playground/`).
Offline checks: `test_front_door_host.py` (6, stand-in turns).

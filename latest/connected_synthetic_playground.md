# Connected synthetic playground submission

## Connected synthetic playground submission — 2026-10-30

The existing playground now has an explicit `--synthetic-submission` opt-in.
Review-only remains the default, and existing running previews/sessions are untouched.
In this mode `OrderReviewer(SQLiteOrderReviews(...))` and
`OrderSubmitter(SQLiteSubmissions(...), PreparedSimulatorCreation(...))` share one
fresh isolated synthetic schema-v5 application database per server process. The
existing `SimulatedCompany` runs in process with its own existing simulator database;
no company/WhatsApp network client is composed. Complete checked reviews and submission
evidence persist; incomplete intake, messages and transcripts remain transient.
Generated databases remain ignored under `scratch/intake-playground/submissions/`.

Trusted current-summary confirmation automatically invokes the existing coordinator
once. The visible chat projects the exact English/Arabic `submission_reply`, including
official synthetic company numbers, rejection reasons, definitive failure, unknown/
unfinished outcomes and unconfirmed persistence. No final model reply is requested
after submission starts. Intake edits and test rechecking are closed by the existing
submission gate; use New conversation for another order. Failed sends or later display
failures never invalidate saved confirmation or confer resend authority. The manual
Show current state control reads this process's available evidence without creation,
send, lookup, polling, reconciliation or restart replay. Recording send status is
separate from company outcome and is not actual delivery evidence.

Verification is offline scripted host wiring, not new language/geographic accuracy
or company/channel delivery proof. Full application: 1,388 tests, Ruff lint/format,
11 README examples. Playground: 23 new submission cases plus 29 existing host cases,
54 existing fixture checks, Ruff lint/format; browser inspected bilingual output and
closed controls. No paid model/Google call, prompt/provider/budget/retry-policy change,
schema/table/migration, service/port/dependency, queue/worker/recovery framework,
amendment workflow or production code change. Prior live contextual-intake failures,
T001/T007 and unrelated paused work remain open. See
[startup, scope and evidence](connected_synthetic_playground.md).

## Current synthetic submission mode — 2026-10-30

Review-only is still the default. To connect merchant confirmation to the local
synthetic company, run from the workspace root in PowerShell:

```powershell
$env:PYTHONUTF8 = "1"
.\WASEL\.venv\Scripts\python.exe experiments/intake-playground/server.py --live --synthetic-submission --port 8780
```

Open http://127.0.0.1:8780/. Use the existing application environment and credentials;
`--live` retains existing paid language calls and budgets when **you** send messages.
This increment was verified without paid model/Google calls. Add your existing
`--routing-settings WASEL/examples/routing-intake.toml` only when you intend to use
the separately configured geographic calls. No routing settings are needed for
supplied geographic checks. To inspect the UI without model calls, omit `--live`;
there is no scripted conversational fallback in the normal startup command.

The banner says **SYNTHETIC SUBMISSION · local simulator only**. Enter invented
details, explicitly finish entry, review the exact full summary, and confirm it
naturally. Current trusted confirmation triggers creation automatically; no submit
button or extra merchant command is needed. Chat shows the actual code-owned outcome:
an official `SIM-…` company number on acceptance, company reasons on rejection,
honest definitive noncreation failure, or verification-needed unknown/unfinished
state. Observed numbers remain visible if saving is unconfirmed, with an explicit
warning. Code does not ask the model to write another submission claim.

The outcome panel separates company evidence from recording-message send status.
A failed/uncertain recording send does not negate company acceptance. After submission
starts, editing and rechecking are disabled and the server gate also refuses them.
Use **New conversation** for another order. **Show current state** manually reads
the same in-memory session and its available submission evidence; it makes no company
call or resend. Use it after a browser response/display failure. There is no automatic
retry, polling, reconciliation or restart replay. A server restart/refresh does not
resume this conversation. Old server processes and their sessions are preserved;
choose a free port instead of restarting an old preview.

The existing SQLite lifecycle creates a fresh isolated application schema-v5 database
per server process under ignored `scratch/intake-playground/submissions/<random>/`,
shared by review and submission stores. The company simulator has its own database
there. Complete checked reviews/confirmation/creation evidence persist; incomplete
intake and transcripts do not. Existing review-only mode remains transient. Explicit
Export conversation includes visible outcome evidence; generated exports stay private
and ignored. The simulator and recording messaging adapter are in process: **no real
company or WhatsApp recipient can be contacted by submission**.

Offline verification (PowerShell, UTF-8):

```powershell
$env:PYTHONUTF8 = "1"
.\WASEL\.venv\Scripts\python.exe -m pytest experiments/intake-playground/test_semantic_host.py experiments/intake-playground/test_submission_host.py -q --basetemp=scratch/pytest-playground
.\WASEL\.venv\Scripts\python.exe experiments/intake-playground/verify.py
```

23 new host integration cases use invented merchant messages and scripted interpretation
through the actual host, intake/check/review, SQLite, coordinator and simulator.
They cover exact official numbers, English/Arabic outcomes, stale/semantic/blocking/
correction holds, repeated handling without duplicates even with simulator duplicate
protection disabled, unknown outcomes, failed recording sends, display failure,
unfinished execution, uncertain claims/saving, unreadable evidence, isolated lifecycle
and unchanged review-only mode. These prove host wiring, not live language accuracy.
The existing 29 host tests and 54 fixture checks also pass. The full application has
1,388 offline passing tests; Ruff and eleven README examples pass. Existing failed
live contextual-intake acceptance and T001/T007 remain unresolved.

Earlier sections below retain their dated evidence and describe review-only mode
unless explicitly noted. This section supersedes their blanket no-company-creation
claims only for the opt-in local synthetic mode.


## Ownership and publication

Owner explicitly requested existing main in both repositories; no branch/worktree
was created. Clean older baselines were fast-forwarded after fetching both intended
origins to application `5e126b30750963ff805734102b2f661346288c5f` and workspace
`3cd46cf`; published intention/reservation `448d535` preceded implementation.
Newer contextual/search work and its failed live-acceptance evidence are preserved.
No overlapping active implementation remains in the latest handoff; unrelated
paused geography/source-price work and old previews are untouched.

Production README and optional-submitter product guides were reviewed. Their core
runtime/setup is unchanged, so no application documentation or empty application
commit is needed. Host composition, evidence projection, UI, tests and these records
belong solely in the workspace. Dashboard merchant-outcome evidence is updated;
scope/count stays 30/62, with broader recovery, language and real integration white.

## Failure review

`SingleOrderConversation.apply` already deliberately keeps submit/report outside its
intake-invalidation block. The old host `applied` flag was set only after apply
returned, so a thrown outcome send could incorrectly call `fail_turn`. The host now
also checks `submission_started` and handles post-start failures without invalidating
checks/confirmation. Retained `submission_outcome` takes precedence over storage,
preserving observed acceptance when persistence is unconfirmed. When no outcome
returned, a read of this process's attempted claim may show saved unfinished evidence;
unreadable/no evidence stays verification-needed, never asserted noncreation.

The manual state view and explicit export project the formatter text; neither invokes
the coordinator/report again. Browser response failure may leave stale client state,
but another merchant POST hits the existing closed gate before any model or company
call. Refresh starts a different session, not a resume. Existing in-process report
attempt deduplication remains unchanged; real channel delivery/restart handling is
not implemented. No new live language or delivery guarantee is claimed.

## Verification notes

Windows UTF-8 was used throughout. Initial sandbox test attempts hung in Windows
asyncio's internal socketpair creation and were stopped. The same offline tests ran
with permitted loopback access. Early new fixture failures concerned overly broad
price evidence and a scripted repair reference after summary invalidation; those
test fixtures were corrected without changing grounding or confirmation policy.
No dependency installation, paid model/Google call or ledger reset occurred.

## Final evidence and size

Final combined host suite: 52 passed (29 existing + 23 new), including an actual
loopback HTTP 500 after successful submission followed by manual state/export and
refused repeated input. Full application: 1,388 passed in 143.87 seconds, Ruff
lint/format (142 files), eleven README Python examples pass. Playground Ruff checks
all 17 Python files; 54 existing fixture assertions pass. Browser inspection used
separate fresh scripted loopback servers for English and Arabic; zero paid calls.
It verified actual visible official numbers, disabled input/recheck and stable manual
evidence viewing. No live language/delivery or broad responsive/accessibility claim.

Git physical-line counts: production 0; playground runtime/UI +163/-17 (146 net),
new host tests +348; documentation/dashboard excluded from code counts. No new
application modules or runtime dependency. All generated databases/reports/screenshots
are under ignored scratch. No raw owner transcript was saved or committed.

# Local single-order conversation host

## Explicit parcel classification — 2026-10-31

Exact weight is optional in both profiles. Preserve valid supplied kilograms; repair
invalid supplied values. `parcel_service` holds normal, bulky_heavy or explicit unknown,
with source evidence. Where needed ask “Is the parcel bulky or heavy?” / “هل الطرد كبير
الحجم أو ثقيل؟”. Never derive category from 1X, fragility, price, merchant identity or
kilograms; never invent kilograms. Sole assignments cover both categories; unknown
dual-service areas retain locality but no eligible service/route, for existing
nonblocking operations review. Intake-only mode still performs geography after approval.
Category changes require current checks and a new exact summary/confirmation. The
simulator receives category and nullable weight verbatim. Review-only stays the default;
trusted current approval still starts automatic synthetic submission when enabled.

Use a fresh process for these code changes and preserve old sessions. Old weight-only
records/callers remain readable, but the former 10 kg selector is ignored and fresh
dual-service contexts remain unresolved until classified. Size codes, production
criteria and API representation remain unverified company questions. Changed prompts/
tools have **pending real-model acceptance**; no paid/model/Google calls ran for this
increment. Offline tests establish transitions/guards, not multilingual accuracy.

Candidate comparison explanations and Google findings appear in the live resolver
trace. Explicit exports retain candidate assessments, explanations and source
references but omit Google finding summaries.


In intake-only mode, a newly displayed order summary gets a fixed confirmation
request in the selected response language. The host does not claim the order is saved
before confirmation. Other replies remain model-generated.


## Broad price evidence repair — 2026-10-30

Use a fresh process for updated host code. The intake prompt requests the exact
price phrase, and the existing one-correction host feedback explains how to narrow
a whole-message price citation or interpret a yes to the preceding price question.
No source/amount/currency guards, model provider or budget changed. See
`latest/price_evidence_repair.md` for focused replay evidence and remaining gaps.

## Intake confirmation and price repair — 2026-10-30

A fresh preview on port 8782 loads the updated application code. Natural “perfect”
after the displayed summary is explicitly taught as confirmation; the existing
exact-summary and correction gates remain. Currency-bearing price proposals are
normalized only with source/currency checks. One focused real-model synthetic
probe passed initial Hotel Dieu-style extraction, 20$ and “perfect”. Two repeated
malformed actions can still fail visibly. Older processes retain loaded Python code
but read collection instructions from disk on each turn; preserve their sessions.
See `latest/intake_retrieval_discussion.md` for retrieval limitations and evidence.

## Corrected background inspection — 2026-10-30

Use port 8781 for a fresh corrected preview; older 8780 sessions keep their loaded
code. The host reads durable company execution and completed recording-send phase
for inspection. A current geographic evaluation can still be unresolved. Recording
acceptance is not real delivery. See `latest/background_inspection_repair.md` for
exact storage/check timing and limits. No status view reexecutes work.

## Confirmed-order background preview — 2026-10-30

From the workspace root, use a new port and an explicit ignored synthetic directory:

```bash
uv run --project WASEL python experiments/intake-playground/server.py --live --intake-only --synthetic-submission --background-directory scratch/intake-playground/background-orders --routing-settings WASEL/examples/routing-intake.toml --port 8780
```

Confirmation returns a WASEL-save acknowledgment without geographic work. A worker
processes saved jobs and records the later synthetic company outcome. The browser checks saved-job status for up to three minutes and displays the
available later outcome; manual Show current state remains available. Restart with the same directory to resume
pending jobs; older previews/sessions are not changed. Incomplete conversations
remain transient. Company and messaging are simulated. The worker blocks unexpected
failures for investigation; uncertain notifications and company creation never
silently resend. Detailed limits: `WASEL/docs/confirmed-background-orders.md`.
The live fixture probe is explicit paid execution using original ledgers:
`python experiments/intake-playground/live_background_probe.py --live --routing`.
It reports assertions/fields without exporting raw conversations. No new allowance.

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

## Search-before-clarification repair — 2026-10-30

Use `--live --routing-settings WASEL/examples/routing-intake.toml --port 8779`.
The older 8778 session stays on its loaded code.

The export showed three proposal-only turns and zero lookups. A host backstop now
hands unresolved source clues to a required `lookup_address` action before the
final proposal. It uses the existing three planning/six model-start ceilings;
exhausted planning fails visibly. The model still forms the query from original
sources and writes the reply. Country/source/selection/completion gates remain.
Locating-context fingerprints avoid repeated forced lookups for unchanged clues,
including empty/unavailable evidence attempts; unrelated fields and repeated source
IDs alone do not trigger another search. Explicit cancellation skips this work.

`live_search_handoff_probe.py --live --export PATH` seeds only the captured accepted
address and retained uncertain locality, then runs the original third merchant
excerpt. This isolates the missed-search transition, not initial extraction or a
full order. `--captured-decision` replays the observed initial no-search proposal;
all subsequent model/evidence calls are real. Its host call counter includes that
one replayed planning step. Neither mode supplies identity/contact/price/weight.
The owner explicitly approved these exact excerpts for Luna/Azure via OpenRouter
and resulting place-only Google queries after automatic review requested narrower
approval. Keep synthetic console output in ignored scratch. No new allowance.

See `latest/search_before_clarification_increment.md` for final evidence and limits.
The earlier seven-turn failures below remain unresolved; a search-only pass is not
a full conversation pass.


## Current contextual host — 2026-10-30

Start with `--live --routing-settings WASEL/examples/routing-intake.toml --port 8778`.
Older processes keep their loaded behavior and sessions. Luna chooses read-only
Google evidence and source-evidenced changes, then writes the natural reply. Code
checks sources/values, prior presentations, completion and exact summary approval.
The active host no longer injects the partial assessor or fixed collection replies.
The optional core submitter is omitted. See `WASEL/docs/address-assessment.md` and
`latest/contextual_intake_increment.md` for actual passing/failed evidence and limits.

`live_contextual_probe.py --live --export PATH [--with-order-fixture]` reuses an
owner-declared synthetic export. It extracts the address discussion without owner
identity/contact fields and never seeds the address. Optional fixture mode locally
validates existing synthetic non-address fields before completion/approval checks;
it does not establish numeric extraction. All turn failures are reported. External
fixture processing requires authorization; original ledgers and limits apply.
Probe output can contain synthetic replies: keep it in ignored scratch, not shared
records/routine diagnostics. The owner approved the current fixture processing.

Audit wire encoding factors repeated structures into lossless references without
dropping sources/history. A round-trip test checks exact reconstruction and marker
collision handling. Replies receive full visible conversation and actual state,
excluding duplicate planning/derived-check payloads. The 48 KB ceiling still fails
visibly. The latest seven-turn replay fails initial retention, question/selection
semantics and completion/approval context size; no full live pass is claimed. Earlier dated checkpoints below describe prior host versions.


## Bounded grounding compatibility — 2026-10-30

The application now refuses unsupported price/fragility attribution and clipped
negation using its existing field holds. See `WASEL/docs/intake-grounding.md` for
the finite vocabulary and address-carried instruction behavior. Structured seed
proposals cite their actual complete JSON source; positive price corrections cite
their own fixture values. Offline verification asserts foreign-source holds and
subsequent repair. **14 scripted host tests and 54 fixture assertions pass** with
external sockets/DNS blocked; host lint/format passes. No live probe, new model
call, budget change, host retry change or restarted owner session is included.

## Current repaired address-dialogue preview — 2026-10-29

Use `--live --routing-settings WASEL/examples/routing-intake.toml --port 8776`.
The previous 8774 conversation is preserved; 8775 is an intermediate repair preview.
Generic adequacy evidence and place questions no longer edit the address. The
proposal separately marks source-evidenced address statements and current place
questions/inability to identify a candidate. Replies quote current provider
information/map links and ask for a different clue instead of repeating the same
candidate confirmation. A question does not grant completion or sufficiency.

`live_address_dialogue_probe.py --live --export PATH` runs a focused paid
regression under the existing ledgers. It seeds only the already-captured original
address, excludes the identity-bearing first order message, and reuses the owner's
existing address discussion. It saves no transcript. This isolates dialogue from
initial extraction; an earlier unseeded probe failed because the model omitted
the abbreviated address. No whole-conversation extraction-accuracy claim is made.
See `latest/address_dialogue_repair.md` for results and limits.

## Current address-collection preview — 2026-10-29

Use `--live --routing-settings WASEL/examples/routing-intake.toml --port 8774`.
This fresh process preserves older conversations. Partial address assessment now
runs independently of order completion, using Luna/Google and the original
geographic ledger. The inspector shows it separately from final route resolution.
Code constructs collection/update acknowledgements from actual saved changes and
asks targeted place or natural completion questions. Pure review replies retain
the existing model path. Full checks/summary still require explicit completion.

Original address and source-evidenced uncertain clarification observations remain;
structured evidence is reduced to address fields. Model excerpt selection and
candidate reasoning can still fail. 1078 app tests, 14 host tests, 51 fixture
assertions and the bounded real replay establish wiring, not broad accuracy.
See `latest/address_collection_increment.md` for observed failures and limits.

The paid `live_address_probe.py --live --export PATH` replays only the attached
owner-declared synthetic export, requires actual early evidence lookup and saves
no transcript. `--expect-address-fragment TEXT --expect-partial` adds assertions.
It uses the original ledgers and requires permission for external processing of
the supplied payload. Never publish the export or use real customer details.

## Active all-Luna preview — 2026-10-29

Run `--live --routing-settings WASEL/examples/routing-intake.toml --port 8773`. Defaults now select GPT-6 Luna/Azure for intake, natural replies and semantic review; routing settings select the same model/provider for geographic reasoning. Existing bounded backup remains on Luna/Azure; Gemini is not an active fallback. Google geographic evidence remains available separately. Historical comparisons and older running previews below retain their earlier configurations. Original ledgers, six-start limit, 48 KB context guard and company simulation are unchanged. Live migration evidence and limitations are in the latest team handoff. Missing-weight completion passed within five starts; a longer correction replay hit the retained 48 KB context guard. Use the final preview at http://127.0.0.1:8773/.

## Luna intake preview — 2026-10-29

Use port 8771 with `--live --model openai/gpt-6-luna --provider azure --routing-settings WASEL/examples/routing-intake.toml`. The proposal phase explicitly uses reasoning effort none for Luna function calling. Existing default model, geographic model and fallback policy are unchanged. The exact owner-message replay correctly asks for a valid phone and more destination detail; this is one live example, not general accuracy acceptance. Twelve host tests and 51 fixture assertions pass. Original budgets and older preview sessions are preserved.

## Routing-enabled preview — 2026-10-29

From the workspace root:

```bash
uv run --project WASEL python experiments/intake-playground/server.py --live --routing-settings WASEL/examples/routing-intake.toml --port 8770
```

Open http://127.0.0.1:8770/. Earlier sessions at 8766–8769 remain intact.
This mode uses the actual geographic resolver with the ignored curated reference;
company checks remain simulated. Exact weight is optional. A sole assignment covers
both categories; dual assignments use explicit normal/bulky_heavy classification.
Unknown retains locality but no eligible assignment. The former 10 kg test rule is
superseded and is not company production policy. Both recognized provider keys load from the ignored credential file.
Missing reference/approval/credentials stop routing startup; no silent fallback.

The partial local name/article/spelling shortlist can miss applicable areas,
especially map-only/landmark-only or unfamiliar transliterations. No match stays
unresolved. Category/weight/address edits invalidate old checking/approval. The inspector
shows current geographic results, safe diagnostics and returned Google source
links. Rechecking can make paid geographic calls. Six model HTTP starts per
merchant turn now includes geography/retries/audit/repair/backup/reply, with the
last slot reserved for the reply. The original separate ledgers remain US$2 for
intake and US$10 for geography. Use invented customer inputs only.

Verification: 1,050 app tests, 11 host tests, 51 assertions, lint/format, eleven
README examples, source/wheel builds and installed-wheel loader/prompt checks.
Historical live probes under the superseded weight policy verified normal/heavy
routing and the missing-weight question → structured answer → automatic checking/review path.
Two initial probe assertions were corrected; product routes were correct. See
`latest/geographic_intake_integration.md` for exact evidence and limits. This does
not establish broad language/geographic accuracy or production data authority.

Explicit **paid** reproduction, only under the original allowance:

```bash
uv run --project WASEL python experiments/intake-playground/live_routing_probe.py --live
```

The probe uses preserved dev-01/dev-19 addresses and existing invented structured
fixtures/owner wording. The revised probe is pending live acceptance and writes no
transcript. `--classification-only` (legacy alias `--weight-only`) or
`--remaining-only` can select unfinished checks without repeating completed ones.
Latest checkpoints: intake US$0.639898700 reserved / US$1.360101300 remains;
geography US$5.41946733 reserved / US$4.58053267 remains. Later owner activity can
change these. No budget reset or new allowance occurred.

Earlier sections below retain dated evidence. Their supplied-only descriptions
apply to mode without `--routing-settings` and earlier previews.

The application now owns the intake state/proposal/runtime instructions and
`SingleOrderConversation` coordinator. This workspace host supplies the real
OpenRouter tool loop, invented account defaults, supplied geography/company results,
recording messaging and local chat UI. It does not create a company order.

Checking runs automatically after readiness. The full summary appears in chat and
in the review panel. Approve naturally or give corrections; no required keyword
or button. Code correlates approval to the current pre-turn summary and checks.
`Recheck supplied scenario` is an optional test control, not the normal progression.
The host keeps all partial inputs/reviews/transcripts in memory; T001 remains open.

Earlier integrated preview: port 8768. Old previews on 8766/8767 retain their old
in-memory sessions and Python implementations. Do not reload them expecting the
new workflow or assume sessions migrate between processes.

A local workspace experiment for typing invented merchant messages and inspecting the real-model intake loop. This is not the production intake implementation or a live WhatsApp integration. The application intake implementation is imported by this host.

## Run

From the workspace root, use the application's existing Python 3.12+ development environment (Pydantic, phonenumbers and httpx from its lockfile):

```bash
uv run --project WASEL python experiments/intake-playground/server.py --live --port 8769
```

Open the port selected in your startup command. The updated semantic-review preview uses **http://127.0.0.1:8769**; older owner sessions are preserved at 8766/8767/8768. `--port` selects another loopback port. The already-approved selected endpoint is `google/gemini-3.7-flash` through `google-vertex/global`, with returned provider label `Google`. The server loads only `OPENROUTER_API_KEY` from the environment or the ignored `WASEL/.env`; use `--credentials-file /absolute/path/to/ignored/file` if needed. Keys never reach the browser or exports. Without `--live`, the UI and explicit model-disabled errors work, but there is no fake conversational fallback.

No new installation or frontend build is needed. Do not change the paused geography setup to run this experiment. Stop the terminal process with Ctrl+C when finished; all transcript state is then lost.

## Try combinations

1. Acknowledge invented data only. Type as the merchant in Arabic, English or Arabizi. No sample conversation is generated or prefilled.
2. Enter sends; Shift+Enter inserts a newline. The model proposes changes through the one tool, code validates them, the applicable semantic review/repair path runs, and a final model call writes a natural reply from the result.
3. Inspect accepted details, missing/invalid/conflicting fields, evidence references, completion, actual proposals/results and the complete draft/check request when ready.
4. Once ready, application checking runs automatically using invented local geography/company results. Review the full summary and approve naturally or request corrections. Merchant approval stays local; no company order, geographic/company network call or operations delivery occurs. The optional **Recheck supplied scenario** control tests a changed supplied company result.
5. Add review notes and **Export conversation** to download a case. Notes are not sent to the model. Export origin is `owner_interactive_session`; this is an observation, not an independently verified expected answer or acceptance result.
6. **New conversation** clears the current in-memory session and its UI notes. It does not reset spend. Refresh starts a fresh session; prior server sessions remain only in memory until the process stops. Keep a case only by explicit export.

The code can check source membership, field types and transition gates. It cannot prove that the model understood a correction, noticed every conflict, asked the right question or judged address detail correctly. Contextual address adequacy and explicit-no-more-detail interpretation remain model judgments. The `address_challenged` flag records a returned reply opportunity while detail was needed, not proof that its wording was a good question. Inspect the actual reply before treating a case as a reference.

## Data and spending limits

Invented data only. T001 and permission to process or retain real customer details remain unresolved. Messages, state, replies and traces are in process memory, with no browser localStorage or server transcript files. Explicit exports contain all of these and the instruction version. Budget metadata alone persists in ignored `scratch/intake-playground/usage.sqlite3`; it contains model/provider, attempt state, token counts where available and costs, not conversation content. Do not commit this file or exports.

The separate intake allowance is **US$2**. In supplied-only mode the geographic ledger is never read or changed. Metadata/prices are checked before live startup and refreshed after an hour; exact selected-route prices may not exceed US$0.75/million input and US$3.75/million output. The request enforces ZDR, no data collection and the exact configured provider; only the explicit semantic-review technical backup is allowed, with no automatic provider rerouting. See [routing documentation](https://openrouter.ai/docs/guides/routing/provider-selection), [tool-calling documentation](https://openrouter.ai/docs/guides/features/tool-calling) and [endpoint metadata](https://openrouter.ai/api/v1/models/google/gemini-3.7-flash/endpoints).

At most six model requests per merchant turn (normally three when reviewing), a configured 35-second HTTP timeout, 2,400 output tokens and 48,000 serialized request bytes per call. A merchant message is at most 6,000 UTF-8 bytes; the conversation is capped at 80 visible entries. Context is rejected rather than silently truncated. One intake repair/re-review and one shared technical-failure reviewer backup are allowed. There is no automatic intake/reply retry. Portable versus strict output schemas and token/reasoning parameters follow verified endpoint capabilities.

Before each request, reserve US$0.06. Require US$0.36 headroom for the six-call ceiling before starting a turn. Known provider-reported costs replace their reservation; unknown/failed requests keep the full reservation. Restart reconciles only recorded known costs; it does not reset the campaign. Local ceilings/reservations are conservative accounting, not a guarantee about the external invoice. If a request fails after the tool applied changes, those changes remain visible; a failed interpretation prevents an older ready state from being used. Do not assume a failed turn had no effects. HTTP requests are loopback-bound and same-origin/token checked; the harness is not an authentication or hosting solution.

## Verification and limits

```bash
uv run --project WASEL python experiments/intake-playground/verify.py
uv run --project WASEL ruff check --config experiments/intake-playground/pyproject.toml experiments/intake-playground
uv run --project WASEL ruff format --check --config experiments/intake-playground/pyproject.toml experiments/intake-playground
```

51 offline assertions pass using existing structured application fixtures. They cover partial updates, invalid-correction holds, evidence scope, protected metadata, exact decimals, defaults, completion/cancellation, stale-message gating, stable request snapshots, supplied-check composition and budget exhaustion/restart/settlement. These are contract checks, not newly generated merchant conversations or NLP accuracy evidence. Seven local HTTP/UI-contract checks also passed for page/config loading, token/origin protection, empty export and the readiness gate, without model calls.

Live wiring smoke check on 2026-10-28 used only the owner's already supplied city-only text `Beirut`. Two initial requests returned HTTP 400; simplifying the exported function schema and omitting the optional reasoning setting allowed the next proposal/reply pair to complete. A final browser probe after state/cost guard refinements also passed. Both preserved `Beirut`, reported `needs_detail` and asked for a more specific address. Six requests total: two failed requests with unknown cost and four returned requests reporting US$0.00629325. Cost after known-cost reconciliation: US$0.12629325 committed/reserved, US$1.87370675 remaining. These numbers are a checkpoint; the running UI is authoritative for later owner testing. These are two wiring probes on the same input, not held-out extraction accuracy, multiturn consistency or general acceptance. The final no-change/unclear-intent hold refinement has offline regression coverage after these probes; no broader live rerun is claimed.

Visual verification is limited to the narrow Codex browser viewport. The responsive desktop layout is present but desktop visual QA is not claimed. No production registration, deployment, live company fact or geographic acceptance is established. Application source is now integrated on the paired intake task branch; shared-main status is in the workspace handoff.

Acknowledgement regression: unchanged proposals preserve revision, draft timestamp, accepted field provenance and exact request fingerprint. Repeated values stay in the trace without replacing accepted sources. Mixed corrections and workflow changes still advance state. The fingerprint assertion failed before the fix and passes now. No new model calls were needed for this deterministic state correction. A running process must be restarted or a new port used to load changed Python source; the previous in-memory run is not migrated automatically.

## Connected integration verification — 2026-10-28

25 application integration tests and 318 affected application tests pass (one
geographic-executor composition test deliberately deselected); 51 existing host
assertions, Ruff checks and browser-script syntax pass. No geographic evaluation
was run. The merged offline span-grounding experiment separately passes 366 tests
with its documented scratch basetemp; this does not establish model accuracy.

Three real-model proposal/reply probes use only the owner's existing `proceed`,
`perfect`, and `Beirut` wording. Approval and acknowledgement use an existing
invented structured order seeded directly into review, not a model-extracted full
conversation. All three pass, six successful calls, US$0.02953950 reported new cost.
The acknowledgement was interpreted as repeated approval and preserved revision,
request, summary and original confirmation evidence. No transcript was written.
Budget after probes: US$0.17628900 committed/reserved of US$2; US$1.82371100 remains,
22 total requests, two historical unknown-cost requests retain US$0.12. This is a
checkpoint; the UI shows later spending. No geographic budget was read or used.

Reproduce those **paid** wiring probes only with existing authorization/budget:

```bash
uv run --project WASEL python experiments/intake-playground/live_probe.py --live
```

Broader Arabic/English/Arabizi accuracy, mixed-language corrections and real-channel
approval provenance remain unverified. The portable selected-model tool schema
uses text values; nullable optional-field deletion is not yet exposed through that
schema even though direct typed state proposals support null. No company rules or
permission guarantees are inferred from supplied results. The new UI's connected
review panel and defaults were checked in the browser accessibility tree; no new
visual-layout or screen-reader-quality claim is made.

Current application target `446180d` additionally rejects integral float-valued
proposal arguments before coercion; three regressions failed before the fix and
pass afterward. No new paid call or prompt change. The plan reconciliation in
latest/single_order_intake_plan_reconciliation.md records broader source-value,
correction/reference/negation and extraction-binding gaps. Independent review is
pending; local wiring success is not general intake acceptance.

Known readiness findings: the independent review's existing negative controls
were rerun against `446180d`. A price `999` citing `18.4500` and a clipped-negation
`fragile=true` proposal both still reach ready (two unsafe controls, expected
probe exit 1). This demonstrates missing validation, not observed LLM error rates.
This raw-Intake checkpoint predates the configured semantic reviewer below; an expanding code-language rulebook was not accepted.
Use this host only for invented-data exploration, not intake acceptance.

## Semantic reviewer loop

The host now injects the application-owned read-only semantic audit before summary
or confirmation. It reviews completed intake and every later reply after a summary
exists. Findings return to intake for one repair/re-review or merchant clarification.
Technical failure permits one shared backup attempt; exhausted review failure may
continue normally when no finding remains. Review mechanics stay internal to the
merchant flow, with reports/model identities in the operator inspection/export.
Local credential/budget/full-context guards stop processing. Supplied/simulated
service labels remain visible. No live geography/company/channel or creation call.

Current provisional routes: Gemini primary, `openai/gpt-6-luna` / `azure` backup.
`--model`, `--provider`, `--backup-model`, `--backup-provider` configure replacements;
route capability/ZDR/price checks still apply. Model choice is experimental.
Requests use supported output-token parameters and model reasoning requirements.
Six calls maximum, normally three when reviewing; output 2,400 tokens and configured
HTTP timeout 35 seconds each. One backup is shared across review/re-review. Require
US$0.36 reservation headroom in the existing US$2 ledger; no reset/additional funds.
Earlier two-call/no-fallback descriptions above are historical and superseded for
the semantic host; no automatic intake/reply retry is introduced.

Offline checks:

```bash
python experiments/intake-playground/verify.py
python -m pytest experiments/intake-playground/test_semantic_host.py -q
```

Explicit paid controls (existing authorization and remaining intake budget required):

```bash
python experiments/intake-playground/live_semantic_probe.py --live
python experiments/intake-playground/live_semantic_probe.py --live --backup
python experiments/intake-playground/live_probe.py --live
python experiments/intake-playground/live_probe.py --live --backup-path
```

The last command scripts a primary-review outage but calls the actual selected
backup and main agent. It is not evidence of a real provider outage. Other paid
audit probes use preserved c06/r06 controls; they are not a generated conversation
dataset or a broad model comparison. No transcript files are written by probes.
Cohere failed three bounded audit attempts and was replaced by owner-selected
GPT-6 Luna/Azure, which passed all three reviewer controls. Failed unknown-cost
calls retain their full reservations. T001 and broader language acceptance remain
open; do not use real merchant/customer data.

## Background resolver trace — synthetic mode

With the intake-only background profile, open **Geographic result → Background
resolver trace** after confirming an invented order. The trace is tied to that order
and shows the model's actual actions, candidates, lookup outcomes and final result.
Validated Google summaries appear with their Google Maps source links in the active
session; the explicit export retains lookup metadata and source references but not
the finding summaries. Empty responses show their shape and failure reason. Traces
live only in server memory and are unavailable after restart or for older sessions.
They do not reveal private model reasoning or verify company mappings.

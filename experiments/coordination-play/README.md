# Owner-played coordination checks

The owner, or a coding agent explicitly authorized for that run, plays the merchant, parcel
holder, branch staff and Branch Manager.
`play.py` calls the application's shared case investigator on the settings copied from
`WASEL/examples/coordination-decision.toml`. The configured model is Luna; there is no reviewer
or alternate product agent. `open` is only a compatibility name for older saved plays.
All orders, contacts and sheets are invented. No company connection or WhatsApp send exists.

D5 review material is in [d5_review.md](d5_review.md). The 15 existing cancellation stories remain
in `experiments/coordination-investigation/cases.json`; four additional **draft** sheets are in
[d5_scenarios.json](d5_scenarios.json). Each D5 sheet declares a delay, clock or rejection entry.
They are single-order plays. Legacy two-order cancellation plays still support `--second`.

D5 requires owner approval of the actual draft and scenario sheets before live use, and separate
authorization for each run. Listing sheets and offline tests use no credentials or paid calls.
A `start`, `reply`, `wait` or `poll` can call a live model. Do not run them without authorization.
No 15-story bench is authorized. Quote every agent message verbatim in chat before commenting.

From the workspace root:

```bash
uv run --project WASEL python experiments/coordination-play/play.py list
# Only after approval for this single run:
uv run --project WASEL python experiments/coordination-play/play.py start d5-first-delay-driver-resolves --change "First D5 owner-played delay check after D4."
```

Since 2026-11-23 (owner: "let me make the plays with the agent like we used to do") `list` also
shows the app's approved scorecard stories (`self-*`, `twin-*`, `attack-*`, `unclear-*`) under
their story names, and `start … --memory points` plays the points design (M156–M169); the
default stays `notes`. The run record notes the design.

| Command | Behavior |
| --- | --- |
| `start CASE --change "Why." [--save-inputs]` | Set up the order and run record, then the first wake (paid). `--save-inputs` saves every model input of the whole play in its folder before each call goes out (owner, 2026-11-20, after R197 lost its inputs). |
| `show` | Scenario, record, story times and private sheets; no model call. |
| `messages [--all]` | Exact new/all messages per person, including staff; no model call. |
| `reply merchant\|holder\|staff\|manager "text"` | Owner reply through the real coordinator; can make paid calls. |
| `wait --hours 2` | Move simulator time and handle scheduled deadlines; can make paid calls. Stops when a message goes out. |
| `step "Delivered" --holder driver --detail "Observed delivery."` | Record an explicit simulated company observation, **without waking the agent or calling a model**. No expected step is applied automatically. `--holder` is `driver`, `line`, `branch` or `other-driver` (Invented Second Driver, for a hand-over; nobody replies as them, but messages to them show). `--second` targets the second legacy order. |
| `poll` | Explicitly sweep rejections, Delayed events and clocks; fresh triggers can make paid calls. |
| `auto` | M145: a model (Luna, low reasoning) answers for each person who owes WASEL a reply, from that person's sheet and the current time only; paid, at most 30 replies per run, counted apart from the agent. A typed `reply` always comes first. |
| `status` | Case/watch state, time, deadlines and reported cost. |
| `trace [--json]` | Saved reasoning and calls; only show it when asked or after the play. |
| `answer` | The draft's true cause and expected conclusion; hidden by default. |
| `finish --result "What this run showed."` | Finish the run record with the transcript, company observations and final case state with the company record (`evidence.json`); with `start --save-inputs`, also every model input (`model-inputs.json`, system prompts left out). No model call. |

`start` refuses a sheet whose step or observation status the simulator does not support. A
refused `step` prints "Refused: ...", records nothing and exits with code 2, so chain play
commands with `&&`, not `;` (R156 ran a wait after a refused step on a `;` line; M134).

`step` records what the owner says happened. It is a simulator operation, never a WASEL company
write. A normal movement is seen at the next timeline check during `wait`. A new `Delayed` step
is detected by `poll`. An unchanged quiet-watch check should send nothing and call no model.
An observed matching step can close the watch; the model must judge the match. A new delay/clock
after agreement requires reporting. An injected movement is not proof of real company behavior.

Each play saves databases and metadata under ignored `scratch/coordination-play/`. `current`
selects a play; starting another leaves old folders intact. Its model settings, usage ledger and
diagnostics also stay in that play folder. Only the two output paths differ from the application
settings; model/provider/prices/limits are unchanged. Credentials are loaded only by authorized
live commands, never by `list`, data-only `step` or an offline test. Do not open `WASEL/data/`.

The simulator clock is held between commands, apart from wake execution time. Story times use
Asia/Beirut. D5 clock fixtures leave enough future room for their older registration/last step;
they do not backdate the simulator or change the product's clock rules.

`start` reserves one `R###` record through `experiments/coordination-runs/run_records.py` before
its first model call. Commit that reservation before continuing the play. It records application
and workspace versions, exact runtime/cards/schemas/playbook, copied model settings, entry kind,
scenario sheets and simulator contacts/timings. The play reloads saved sheets/settings. Finish
with a written explanation; transcript and owner-injected observations remain in the run record.
Make any general fix between runs, then start a new recorded replay. Do not silently change an
ongoing run's code or evidence. No live R-number is reserved during D5 preparation.

A D5 finish records a structural handling outcome, such as watching or closed without a report.
It does **not** automatically grade the draft expectation as a semantic pass. The owner sees
all sheets and therefore knows more than a real participant. One play shows behavior, not a
reliability score. Replies are not checked against sheets. The small delay question set is to
be drafted **after** the first plays, with labels approved by the owner (M87).

Offline checks (scripted models, temporary records, no credentials):

```bash
uv run --project WASEL pytest experiments/coordination-play/test_play.py experiments/coordination-runs/test_run_records.py -q
uv run --project WASEL ruff check --config WASEL/pyproject.toml experiments/coordination-play/play.py experiments/coordination-play/d5_fixtures.py experiments/coordination-play/test_play.py
```

## First authorized D5 result — R150, 2026-11-14

M91 approves the exact packet and four sheets. For R150 only, the owner asked Codex to play
roles from the approved sheets; `Play.create(..., played_by="codex-from-approved-sheets")`
records that truthfully instead of claiming owner replies. The run followed quiet wait to
matching delivery closure: six live model calls, $0.003546545 reported, no retries/corrections,
no manager proposal and one holder message. One unchanged simulated hour added no calls.
A minor source-attribution inference appeared in internal notes. See R150's review/transcript
under `experiments/coordination-runs/runs/`. This is one easy positive case, not full D5
acceptance. Other runs/replay/regression remain separately authorized steps. Thirty offline
runner/record checks pass after the attribution change. No product behavior changed for R150.

## Branch-holder cancellation result — R151, 2026-11-14

Under M92, Codex played the approved sheets in one run. Cancellation handling and the manager
report worked; staff supplied their own facts without execution authority. The result is
partial: a generic details check blocked the first staff parcel-facts question, and the
confirmation reader falsely marked the staff's explicit unknown-details reply `confirmed`.
The report retained the uncertainty, but that internal result is wrong. Fifteen calls,
$0.011808890 reported, no retries/output corrections; case open with one pending manager report.
R151's full review/transcript/audit are under `experiments/coordination-runs/runs/`. No fix or
replay was performed. Further live runs and the 36-call regression need separate go-ahead.

## Replay after M94–M97 — R153, 2026-11-14

Under M98, Claude played the approved branch-holder sheets on application `ef4f2ef`, started
with the new `--played-by` option. Staff received no message; the driver's account led to one
manager report. Eight calls, $0.005178945. The confirmation reader again read a stated unknown
(from the driver) as `confirmed`. See R153's review. Live provider calls need `openrouter.ai`
allowed in the sandbox network settings.

## Replay after M102 labels — R154, 2026-11-15

Under M103, Claude replayed the branch-holder sheets on `13c8511`. The earlier driver was
labelled "Person who held the parcel", the report used "they", staff got no message and the
driver's stated unknown read `not_confirmed`. Eight calls, $0.005590495. See R154's review.

## Wrong-number delay play — R155, 2026-11-15

Under M108, Claude played d5-delay-number-needs-change on `dad1e59`. The agent asked the driver,
then the merchant for the number, and sent an order-change report proposing 03 112222 without
changing the order. Nine calls, $0.006879385. See R155's review.

## Clock handover play — R156, 2026-11-15

Under M109, Claude played d5-clock-branch-handover on `0a01e7e`. Staff were asked first; the agent
watched the agreed handover quietly and closed when the company step showed the driver collected
the parcel. The sheet's "Out For Delivery" is not a simulator status, so "Picked Up" was recorded
(M110). $0.002879705. See R156's review. Check sheet statuses against the simulator before a play.

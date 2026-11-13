# Coordination reasoning-path audit — 2026-11-13

Status: audit and proposals only. No runtime/prompt changes or rollback. No model
calls, live replies, new plays, bench or subagents. R127 stays open. Workspace base
`265a862`, application `stage4-agent-redesign` at `22e8229`. Published intention
`11830fa` preceded inspection. This complements the
[saved-play diagnosis](saved_play_diagnosis_2026-11-13.md).

## Finding

The active system does not give the investigator one consistent account of its
task, roles, evidence and progress. It repeatedly asks the same model to reconstruct
those relationships from raw text, its own previous interpretations, inherited
guidance and new capability labels. Some of that input is contradictory or loses
meaning. Several mechanical defects can also turn a reasonable intended step into
a refusal, an unnecessary step or a premature report.

This supports a system-level explanation for the observed reasoning pattern. It
does not establish the isolated contribution of each item or prove that the model
can perform the cleaned-up task reliably. A code audit cannot find every possible
semantic failure. No percentage of failures explained is claimed.

Evidence labels below:

- **Observed:** present in saved play output as well as the inspected path.
- **Probe:** exercised existing pure functions offline, without a model or live play.
- **Static:** directly visible code/instruction behavior; operational failure not
  demonstrated here.
- **Hypothesis:** plausible effect on model reasoning; not a measured causal effect.

## Active path and audit boundary

1. `coordination-play/play.py:110` selects `live_open_coordinator`.
2. `open/open_design.py:597` creates Luna calls with named schemas and inherited
   split prompts, plus the reply router. Open does not use the production decider,
   menu picker, ordinary split reply reader, or a semantic reviewer.
3. Application `CaseCoordinator` stores/routes replies, cancels reply deadlines,
   obtains current order history and invokes the agent under a lock.
4. Inherited `SplitAgent._loop` saves raw claims, loads current details, reads
   confirmations, and selects investigating/report/decision handling. Open's
   `_read_replies` deliberately does nothing.
5. Open builds a context through inherited `_case_file`, adds its playbook, notes,
   ledger, cached tools, gates and previous thinking, then calls its decider.
6. Evidence questions and later questions go through open's `_ask` and split's
   sender; translation is only for unknown language. Tells, manager clarifications,
   closings and reminders still use split's general message writer.
7. Open's report writer supplies fields; the application saves/sends the proposal.
   Split reads the manager decision, sends notices and handles follow-through.
8. Play/run-recording code stores versions and coarse result summaries. Offline
   tests mostly supply scripted model outputs.

Inspected the active implementations, prompts, role/checklist JSON, inherited tools,
message storage/sending, routing validation, model request/settings, lifecycle and
test/run-record seams. Historical split/menu/chain/reviewer behavior was consulted
to distinguish inherited behavior from inactive alternatives. The unintegrated
facts experiment was not edited or treated as active. Unrelated product workflows,
private/company data and credentials are outside this audit.

## A. Task and role guidance

### A1 — Contradictory role knowledge and powers [Static; high priority]

`split/split.py:579` puts `ROLES` into the case file; open leaves it there.
`split/roles.json` says the manager cannot know facts beyond WASEL's report and that
the customer can be reached only through the merchant. Open's decider explicitly
says the manager may know more and that the driver can relay the customer's words.
The role file also advertises that the merchant can agree a price change and the
driver can try something now when asked. These broader powers sit beside open's
much narrower permission to request only a corrected-number call.

The price-change line does not itself authorize WASEL to negotiate. Nevertheless,
it offers the model an apparently useful path that the task contract restricts.
This is a plausible contributor to R126, not proven causation. The contradictory
manager-knowledge line is a direct inconsistency. General writer/decision calls
also receive this role file. It is unchanged at `72f34e5`.

### A2 — The old goal pulls toward delivery or immediate referral [Observed/Hypothesis]

At `72f34e5`, `open/prompts/decide.md` leads with resolving on this trip, otherwise
reporting. It also says WASEL only finds out and reports and does not decide or
arrange. R125 treats a negative trip answer as enough to report; R126 pursues a
price agreement to enable delivery. Current gates replace the goal with a sequence
and an authority exit; R127 then takes that exit before useful inquiry. These are
observations consistent with competing task goals, not a controlled prompt effect.

### A3 — Coverage, first contact and stopping rules compete [Static/Hypothesis]

`open/prompts/decide.md:46` requires an initial account from each person, even though
the opening rejection can already provide useful customer evidence. The report list
encourages covering accounts, cause, trip and limits. The same prompt says to avoid
unnecessary questions and report unknowns after useful clarification. There is no
consistent decision criterion joining these instructions. R121's unnecessary visit
and R125's missing inability reason show opposite outcomes of that judgment gap.

### A4 — An uncertainty word does not distinguish different knowledge states [Observed/Static]

Unknown can mean not asked, no reply yet, a partial answer, a person's uncertainty,
unavailable information, or a disputed claim. The gate's `handling.kind = unknown`
collapses these into manager referral. The notes/ledger carry some distinctions,
but they are not bound to that gate decision. R127 demonstrates the shortcut.

## B. Playbook and model context

### B1 — Conditions refer to IDs removed from the playbook [Probe; high priority]

`open_design.py:185–196` retains `menu.when_text` output such as `only when E8 is
yes`, but drops each item's ID. An offline call to the actual helper found references
to E4/E5/E6/E8/F1/F5/F6 with no item IDs in `worth_finding_out`. The condition on
parcel possession reads `one of E5 is no, E8 is no; not when E5 is yes or E8 is yes`.
The model is not given the key needed to interpret those references reliably.

### B2 — The compacting step removes causal links and useful scope [Static]

The same helper keeps cause names but discards their `tested_by` links. It strips
`also_from`, `settled_unasked` and explanatory notes, so the customer account entry
still says through the merchant while losing its explicit driver-relay metadata.
It keeps all reason/general/way-forward items, without applying their conditions.
Open also keeps conditions for alternative receivers/places, despite its stronger
rule to stop trip questions when either side rules out the trip. Guidance says
help, not script, but presents a mixed list without the original relationships.

### B3 — Absence of a visit or call is offered as a cause [Static/Hypothesis]

`menu/checklists.json:7` lists `No real attempt was made: the driver did not go or
did not call`. Not visiting after failed contact is not necessarily a separate
failure. Calling and visiting are not mandatory parallel acts in the accepted
task. This wording can draw attention back to the visit slot even after the causal
sequence is explained. R118/R121/R123 show low-value visit questions; influence of
this specific line is unmeasured.

### B4 — Prior generated text is repeatedly promoted into working context [Static/Hypothesis]

`open_design.py:294–300` uses only the latest step's complete note list, and
`:339` returns the last thinking. Notes are fully regenerated, not merged into a
stable set with explicit supersession. Empty/missing notes can drop an important
point. A wrong interpretation can also persist through repetition. All raw messages
remain available, so this is not total memory loss; it shifts reconciliation back
to the model at every step.

### B5 — Refused actions still supply the next step's notes and thinking [Static]

`open_design.py:439–440` records `open_step` before executing the action. Notes and
ledger readers consume these events regardless of action success. Generated plans
can remain in working context after the associated action was refused. This does
not itself assert that the action happened, but requires the model to reconcile
its proposed state with separate `not_done` feedback correctly.

### B6 — Context repeats interpretations without an explicit authority order [Static/Hypothesis]

The same event can appear as a raw message, confirmation result, note, ledger state,
gate summary/quote, prior evidence and previous thinking. They can disagree. Their
origin is often visible, but no deterministic reconciliation exists. Adding more
representations is therefore not automatically stronger evidence handling.

### B7 — Ledger and note references do not prove the claimed reading [Static]

`_bad_refs` checks existence only; it permits outgoing-message references and empty
refs. It does not check that `known` implies `addressed`, that the question received
a reply, or that the quoted message supplies the answer. `_ledger` lets the latest
model reading overwrite earlier readings. Its returned reading omits the supporting
refs. This is a record of model judgment, not established fact.

### B8 — Some actor/question context is discarded [Static]

Open removes `questions_to_you` from inherited context and has no replacement
question-extraction stage, leaving questions to WASEL only in raw messages. Its
ledger view drops `holder_step`/thread identity; note refs display role but not
holder identity. With multiple holders, several different people are all described
as parcel_holder/driver. Raw messages retain actor references, so these are weaker
context cues, not complete removal of identity.

### B9 — Latest record entries are labelled as the opening cancellation account [Static]

`split._case_file():567–572` builds `from_whoever_asked_to_cancel` from the latest
company step's reason/detail, not the step that triggered the case. `_reason()`
also always selects the latest step's reason for the playbook. After a staff update,
these may no longer describe the rejected cancellation. The full step history is
present, but the convenient labels can point at another event and recategorize the
investigation. This is an event-scope hazard, not an observed R127 cause.

### B10 — Numeric source references can shift after a held reply is attached [Static]

Open enumerates `case_messages` to assign message numbers. Storage sorts those
messages by original message sequence. `resolve_hold` can later attach an older held
reply after newer messages have already appeared in the case. That can insert a
message before existing numbered messages, changing their numbers. Earlier notes,
ledger refs and gate quotes retain integers rather than stable message IDs. Range
validation can still pass while a number now names a different message. This is a
multi-case/late-attachment hazard, not evidence that R127's numbers shifted.
Sources: `memory/coordination.py:642–659`, `open_design.py:280–300,348–355`.

## C. Interpretation and confirmation

### C1 — Confirmation extraction is overbroad [Observed; high priority]

`split/prompts/read_confirmation.md` treats giving a different value as a correction.
It does not distinguish the person's correction from a quoted customer's claim or
historical value. The schema has no source span or claim-owner field. R127 reads
the driver's relay of $40 as his correction, despite his explicit confirmation.
The decider sees this as structured confirmation alongside the original message.

### C2 — The reader is not given the actual sent-details snapshot [Static]

`split.py:1151–1160` reads current company details and labels them `details_sent`.
The confirmation event stores a thread, not the confirmed values/version. If details
change after sending, the reader can compare an old reply with new values.

### C3 — Confirmation settlement persists across value changes [Static]

`split.py:507–516,1111–1115,1147–1170` treats any prior confirmed/corrected result
as settled for that thread in the case. It does not bind that status to a record
version and stops reading later corrections in this reader. Raw later messages
still reach the decider; the structured confirmation can nevertheless stay stale.

### C4 — Raw claims preserve words, but do not retire superseded claims [Static]

Application `tools.py:873` saves inbound messages in full; report input includes all
raw claims. Open bypasses the ordinary reply reader and supplies raw messages, not
an explicit claim-supersession map. The decider/report writer must rediscover which
parts were relayed or corrected. The inherited facts helper is computed transiently
but its output is removed from the open context; it is not a second active reader. R122 re-confirmation and
R127 attribution show the relevant failure family; exact words alone do not solve it.

## D. Gates and progress

### D1 — Not-yet-investigated handling can open referral [Observed/Probe]

`investigation_gates.py:130–145` maps unknown handling directly to manager. There
is no input for an attempted inquiry, its result, or why inquiry is unnecessary.
R127's intention to ask handling is followed by a record that opens referral.

### D2 — Ready does not establish overlapping feasibility [Probe]

The same function considers driver_trip yes and customer_today yes sufficient for
ready. It has no time-overlap or parcel-possession condition. Quotes/summaries may
contain limits, but code does not evaluate their consistency. This is a code-label
overstatement, not permission for arbitrary delivery: only a corrected-number call
is exposed in ready, otherwise reporting. The earlier owner-approved contract also
used two yes answers, so this is a design limitation to discuss, not a covert fix.

### D3 — Corrected contact is downstream of receipt availability [Static]

`questions():179` offers the corrected-number call only in ready. Thus it can demand
driver and customer receipt availability before making the call that might establish
contact. This can add work or create a dependency loop. It is the current accepted
restriction; changing it requires an explicit decision about the exception.

### D4 — Self-labelled evidence questions evade later text restrictions [Probe]

`check_question():199` accepts any question tagged evidence without examining its
text. It cannot tell a fact question from a disguised availability question or price
proposal. R127's opening receiving-limits question shows blurred purposes, though
receiving limits can themselves be evidence. A schema-valid purpose is not proof.

### D5 — Valid sources need not support the interpretation [Static]

`validate_sources` checks source role, exact substring and current-driver tag for
availability. The same message can fill account/customer/obstacle fields even if
it does not actually supply all three. No relation connects the declared handling
to the obstacle, correction or current limits. These remain semantic judgments.

### D6 — Current-driver tagging actually selects the latest person holder [Static]

`_gate_inputs():350` uses `_contact(parcel_holder,None)`. Application
`CompanyOrderHistory.holder_contact(None)` explicitly returns the latest person who
held the parcel, who may no longer hold it or be a delivery driver. If custody is
now with a branch/virtual holder, the gate can tag that historical person current.

### D7 — Multiple-holder selection conflicts with the gate [Probe; high priority]

Application `CaseTools._require_clear_holder` requires a holder_step when several
people held the parcel. Gate `check_question():205` rejects any holder_step on later
questions, even one selecting the current driver. Calling both existing functions
offline confirmed the two refusals. There is no compatible later driver question
through this path for that history shape. No paid play was needed to expose it.

### D8 — Evidence work can repeat without progress [Observed/Static]

`_record_gate_evidence` accepts an identical record repeatedly. `_act` treats reused
tool checks as successful work too. These reset the consecutive-refusal counter.
R127 recorded evidence three times after each of two replies. Eight steps per wake
and the total model limits eventually stop work, but there is no no-change check.

### D9 — Any new reply invalidates the whole evidence record [Static/Hypothesis]

The gate hash binds every inbound message, current values, company steps, checks and
date. Even a detail confirmation requires recopying the full record and a long hash
before later capability use. Previous evidence is preserved, but unnecessary rebuilds
can add bookkeeping and opportunities to lose previously useful interpretations.

### D10 — Stale-cache handling gives conflicting signals [Static]

`_gate_inputs():360` removes a cached details check from gate eligibility if current
values disagree. `_open_file` still displays that old check in tool_results. A new
check action without refresh_reason reuses it (`_act():461`). The result says done,
while the gate remains unsatisfied. The model must infer the need for refresh from
separate clues. Cached order_steps can similarly coexist with fresher automatic
history. Reuse solves duplicate reads but needs coherent freshness semantics.

### D11 — Missing required payloads and schema repair consume investigation budget [Static]

OpenStep exposes nullable payloads for every action without a validator requiring
the selected payload. Each is checked later in `_act`; malformed references and
IDs also consume decider attempts. OpenCalls repairs JSON/schema errors, not bad
reasoning. Strict output makes nullable properties required at the API layer, adding
form work. Eight action steps/24 model attempts include this bookkeeping. The
observed stalls are not proof that raising limits would improve reasoning.

## E. Questions, delivery and reports

### E1 — One short string is not one useful question [Observed/Static]

Open enforces 160 characters, not one meaning or a useful consequence. Fixed details,
confirmation reminders, obstacle quotes and translation are added after that check.
The actual human message can be long and contain multiple demands. The first account
rule plus independent parallel questions can still gather information prematurely.

### E2 — Sending failure can be recorded as a question asked [Static]

`split._send_text` returns the outbound result, but `_send` ignores its state and
returns no problems; open `_ask` then writes open_asked. A failed/unknown send can
therefore appear as a completed ask, without a reply deadline. Code preserves the
outbound send_state, but the agent's ledger/progress cues can disagree with it.
At-most-once sending is intentional; the mismatch is claiming an ask succeeded.

### E3 — Confirmation can contact every historical holder [Static]

On wait/report, `_send_confirmations` traverses `_holder_steps`, not just people with
a useful missing answer. First messages bundle fixed order confirmation with the
question. This adds burden and can impose waiting unrelated to a useful inquiry.
The inherited ask-everyone guard also counts wake-prefixed confirmation sends as
questions, so do not describe it as enforcing substantive first-hand accounts.

### E4 — Report waiting tracks receipt, not unresolved meaning [Static]

Any inbound reply cancels deadlines and clears the thread's awaiting state, including
a question back or confirmation-only answer. `_ledger.replied` is any later same-thread
message, not an exact question/reply link. It is intentionally separate from known,
but reporting's mechanical wait does not establish meaningful completion. Conversely,
an irrelevant unanswered confirmation can hold a report until the deadline. This is
a policy control, not a test of investigation sufficiency.

### E5 — Rewriting still exists outside ordinary investigation asks [Observed/Static]

Open sends ask.question directly, which removes R114's ordinary-question writer seam.
Tells, reminders, manager clarification and closings still use split's write_message.
The writer receives a brief and that person's whole thread, not the full case.
It must reconcile role rules and may add confirmation or answer a question itself.
Open investigation questions also lack the writer's explicit latest-message-language
instruction; only unknown-language questions receive the translator.

### E6 — Report generation is another independent semantic decision [Observed/Static]

The writer gets raw messages, notes, confirmations, gates and ledger, then generates
cause, record errors, suggestion and decision-needed fields anew. No required source
refs tie each field to its support, and no check compares its suggestion with the
decider's intended next move. `problem_clear` is self-reported. Required nonempty
fields guarantee coverage, not truthful or useful content. R127 shows attribution
drift and a suggested next move focused on receiving limits rather than handling.

### E7 — Report size limits can distort content [Observed/Static]

OpenReport limits each requests/results field to 400 characters, cause to 500, and
so forth. R127's requests/results field is exactly 400 characters and ends mid-word
with a U+FEFF character. That demonstrates malformed content at a limit; it does not
prove the provider truncated it. The application transmits it without sentence
integrity checking. Report cause is also sliced to 400 for the stored theory, and
the stored what_happened is sliced separately, creating multiple summaries.

### E8 — Gate stage can be confused with knowledge [Static/Hypothesis]

The report prompt says to write feasibility was not assessed if it was not opened.
A capability being closed is not proof that no volunteered fact already rules out
the trip. The writer has to separate known limits from permission to ask more.
The same issue affects not-yet-asked handling versus genuinely unavailable handling.

### E9 — Some report provenance is reconstructed by timing [Static]

`_said_lines():272` attaches an incoming message to the latest earlier open question
on its thread, not an explicit reply linkage. Delayed/volunteered replies can be shown
under a question they did not answer. Raw text remains exact, but the pairing is an
inference presented without qualification.

## F. Manager handling and lifecycle

### F1 — Interpretation narrows before follow-through [Static]

`_after_report` supplies the report and manager reply to a separate reader. It maps
task to a declined proposal plus manager_task. The reader can infer what_happens and
who_must_act. If its quote is absent/not found, code falls back to the entire reply;
exact membership then does not validate the approve/change interpretation.
`_follow_through` sees decision words and the reply, not the specific sent instruction.
These are further points where an ambiguous reply can become a firm state.

### F2 — Manager-task reopening does not reconcile with investigation gates [Static]

After a manager task, split re-enters investigating. Open's gates still derive from
the old evidence plus invalidation; the gate schema has no manager task/authorization
field. A follow-up task can work as an evidence question (R125 before gates), but a
later-purpose task can remain blocked. The manager instruction is available in raw
context; whether it justifies a new action is not explicitly represented.

### F3 — Closure does not prove operational resolution [Static]

Split may close after deciding nobody must act, or after commitments receive replies.
Application close-by-manager checks role and exact quote, not whether the words
actually authorize closure. Close-by-company-step requires a newer step, not a
resolved status. The model must judge resolution. More specifically, `_follow_through`
closes when replies were handled and no AWAITING commitment remains. WILL_NOT is
also no longer AWAITING: the tool first flags/tells the manager of refusal, but the
caller can then close using the earlier manager message. That control flow does not
require all commitments to be WILL_APPLY or a fresh manager decision. This is a
static lifecycle defect, not an observed resolution in R127.

### F4 — Reminders and changed records have separate paths [Static]

The split coordinator's reminder writer sees a whole person thread and role limits,
not a case-specific gated question brief. Company `_require_unchanged` compares step
sequence before sending, not details-only edits. Automatic history reads, detail
loads, cached checks, confirmation versions and reminder context do not share one
freshness boundary. No saved failure is attributed solely to this here.

## G. Evaluation, versions and operating limits

### G1 — Scripted tests cannot establish question-selection ability [Static]

Open test models return queued JSON, generic `Scripted thinking` and `why=Because`;
confirmation defaults to confirmed. Gate helpers reuse the first driver message for
several evidence meanings. This is useful for mechanics but cannot discover bad
semantic choices. A test asserting a prompt sentence exists does not test its use.
The 167 passing offline checks never established that the task is solved.

### G2 — The play score misclassifies an undetermined open report [Probe]

`play.py:627` detects unknown cause with the substring `Could not determine the
cause`. Open renders `Why it failed (not determined)` instead. Offline execution
of the actual renderer with problem_clear false confirms the detector misses it.
Even corrected, matching a conclusion type would not measure correct cause, useful
questions, attribution or decision quality.

### G3 — Version labels obscure which part changed [Static]

RunRecord's prompt fingerprint covers production prompt files, not open prompts.
Play mixes experimental prompts/checklists into test_values, so a prompt change
changes the test-play label instead. Role JSON and executable gate code are not in
that value; source commits/dirty-file lists supply partial provenance. Dirty file
names do not preserve their content, and a resumed play reconstructs the current
factory rather than enforcing its start version. This helps explain why earlier
same-prompt comparisons were overstated. No edits during a play remains essential.

### G4 — Human burden and discovery tuning are poorly summarized [Observed/Static]

The saved plays reveal bundles, repeats, useful dates, missed dependencies and owner
volunteered explanations. A reported cause or closed case can hide these costs.
Invented sheets and changing owner replies are valuable discovery evidence, not a
representative or controlled reliability sample. New play-by-play patches therefore
cannot establish improvement across unseen situations.

### G5 — Model and resource limits remain unresolved factors [Static/Hypothesis]

All named calls use Luna medium, including confirmation, decision reading, report,
writer and translator. Provider fallback changes provider, not model capability.
Open sends a fresh system-plus-JSON request for each step, replaying selected memory,
not a persistent model conversation. Schema repair concerns shape, not reasoning.
There is no deliberate pause for a semantic consistency check. Input size overflow
raises a failure rather than silently clipping; output allocation is 16,000 tokens.
Thus neither hidden context clipping nor a tiny output limit is established as the
cause of the reviewed errors. More effort, a stronger model or a reviewer remains
untested as a remedy in this audit.

### G6 — Incoming text and routed excerpts have explicit limits [Static]

Application receive stores only the first 2,000 characters. Multi-case routing checks
exact substrings, correct case IDs and named orders, but not whether an excerpt has
lost a negation, qualification or shared condition elsewhere in the message. Case
storage shows only assigned excerpts and masks other order numbers. These are real
boundaries to understanding; not explanations for short single-order R120/R126 replies.

## What is inactive or not shown to be a cause

- The production long agent/decision prompts and reviewer are imported in places,
  but they are not the open investigating prompt or an active reviewer.
- Ordinary split/menu reply extraction, menu selection/ordering and split
  `_rules_broken` are not open's investigating action path. Their historical defects
  should not be attributed to current open just because the files are imported.
- The split general writer is bypassed for open asks, but remains active for tells,
  manager follow-up notices and reminders. Translation remains a semantic boundary.
- Role/checklist text is active, not merely imported dead material. Offline probes
  and the context-construction code establish that distinction.
- Single-case routing bypasses the routing model. Multi-order span hazards do not
  explain the reviewed single-order failures.
- Failed providers explain failed wakes, not the successful model calls that choose
  irrelevant questions. No actual customer/warehouse integration is claimed.
- The facts prototype is unintegrated; adding it has not been shown to solve
  interpretation, question selection or stopping.

## Offline checks performed

Executed existing functions extracted with Python AST, without importing live
factories or loading credentials. Checked playbook references, phase transitions,
evidence-question bypass, renderer/scorer mismatch, and the incompatible holder
selection checks. Read R127's synthetic trace SQLite in read-only mode to measure
the malformed report field. Historical Git comparisons confirm roles.json and menu
checklists are unchanged at `72f34e5`. Other static findings were checked at their
named call sites. No broad tests or model evaluation were run; no runtime behavior
was changed. Source paths/line anchors are for the audited checkout.

## Proposed order for discussion, not implementation approval

1. Reconcile task/role meanings and preserve intelligible context first. This includes
   inherited roles, playbook conditions and what a confirmation actually confirms.
2. Correct misleading progress/state mechanics: holder selection, send outcomes,
   confirmation versions, cache freshness and no-progress recording.
3. Reconsider semantic investigation gates separately from permissions. Explicitly
   discuss unknowns, feasibility overlap and the corrected-number exception rather
   than treating code labels as proof of sufficient investigation.
4. Use the existing saved decision points to judge whether the candidate chooses
   a useful next step and states its actual consequence. A later model/reviewer
   comparison needs separate authorization and a frozen candidate.

Do not turn this inventory into dozens of new prompt rules. Several entries are
different symptoms of inconsistent meanings and untrusted generated state. Fixing
mechanical defects alone will not establish sound reasoning. Returning to `72f34e5`
would remove new gates but retain the inherited role/context/confirmation/report
and evaluation issues, as well as the demonstrated R125/R126 weaknesses.

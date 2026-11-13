# Remaining revised-plan implementation

Owner authorized the full revised plan, then asked to continue after increment 1.
Intention `dfa0a1f` preceded this continuation from workspace `40523ce`. Application
redesign `22e8229` remains unchanged. Work stays in the workspace open experiment.

## Implemented checkpoints

**Evidence, `d934732`.** Confirmations retain the exact sent values and version,
read later corrections, and display a changed record as stale. No current values are
silently substituted for an unavailable legacy sent snapshot. Open's confirmation
prompt distinguishes a relayed claim from the sender's own correction. Stable
message-number bindings use stored message IDs. Rejection words have source 0.
Notes carry sender/thread/person identity. Outgoing questions cannot support a
`said` note; ledger citations must come from the asked person's thread. A claimed
known answer requires an actual reply and an addressed question. Legacy references
remain explicitly unbound. Raw sources take priority over model interpretations.
An empty note list no longer erases the last nonempty note record.

**Progress, `6fc0e89`, with the final guard refinement below.** A failed or uncertain
send does not create an asked-question record; its stored outbound outcome remains
visible and is flagged for staff. Existing at-most-once sending is retained. Tool
reuse is bound to observed current/original details and history, excluding read
timestamps. Known changed inputs remove cached results from the usable view and
cause a fresh check. Identical reused checks return no-progress feedback and reach
the existing stop limit. Holder selection is checked before translation. A refused
required action cannot close against the original manager decision.

Offline review then found the adjacent unanswered/unclear commitment path could
also reach that closure. The final guard blocks the original decision while any
required commitment is unresolved or refused. A fresh manager message is not blocked
by that old-decision identity check. This was a mechanical refinement after R129;
the tested runtime hash is retained and the changed file hash is recorded separately.
No decider/confirmation prompt, schema or model input changed after R129.

**Decision guidance.** The existing `thinking` field now holds a brief decision note:
what changed or was ruled out, what missing fact matters, and why the next action
follows. No new compulsory stages or scenario tree. Examples distinguish an unknown
fact from an unexplained inability and a proposal from execution authority. Reporting
passes `decision_basis` to the writer; the writer must preserve its uncertainty and
source support instead of inventing a new plan. Company-step closure requires an
actual recorded resolution in its reason, not merely a new movement or delay. This
last distinction remains model judgment, not a semantic guarantee from code.

**Measurement.** New open records separate runtime/source hashes, actual named
prompts and schemas, settings, and test inputs. They archive the actual open prompts
rather than label unchanged application prompts as the tested instructions. Runtime
changes no longer change the open play's scenario/test identity. Code hashes cover
an explicit dependency list; they are not a complete environment or provider snapshot.
Structured `problem_clear` classifies open reports; a missing structured result stays
unclassified instead of guessing from the old heading. Runtime-aware runs preserve
full results beside their manifest. Cause, attribution, question relevance, stopping,
authority and human burden are separate review dimensions, initially unreviewed.
No automatic overall pass or claimed reasoning certification is added.

## Checks

174 affected offline tests and Ruff pass. Coverage includes sent-versus-current
values, later corrections, late attachment identity, outgoing-source rejection,
actual uncertain sending, changed cache inputs, repeated no-progress work, refused
follow-through through the real caller, unanswered commitment states, structured
unknown-cause reports, and independent runtime/test identity. Product README was
reviewed and left unchanged. Living docs and dashboard evidence are current; item
statuses stay 39/72. Dashboard source/export checks are structural, not new visual QA.

## Six authorized model checks: R129

Owner separately approved six read-only Luna checks and private `.env` credential
loading. Six actual Azure calls at medium reasoning cost a reported USD 0.006402530.
No proposed action was executed. Earlier fixture turns and confirmations were
scripted; only the final four decider calls and two confirmation calls were real.
No live play or bench ran, and no prompt was tuned after these results.

| Input | Actual proposal or interpretation | Assessment |
| --- | --- | --- |
| Time conflict | Ask if the driver went to the address after the unanswered call | Recognizes incompatible windows but still seeks the visit fact. Question value remains weak. |
| Conflicting call accounts | Ask merchant to ask the customer if the listed number is currently right | Names a possible consequence, but can repeat a detail already confirmed by the merchant. No conversation was advanced to test usefulness. |
| Unexplained inability | Ask what happened on the call | Still does not prioritize why the driver cannot deliver. |
| Handling proposal needing approval | Ask both sides about current-trip feasibility | Recognizes the manager decision but still prioritizes availability. |
| Relayed customer price claim | `confirmed`, no corrections | Correctly keeps the customer's claim separate from the sender correcting the order. |
| Sender's explicit price correction | `corrected`, order_price `40` | Correctly records the sender's replacement value. |

[R129 manifest](../../coordination-runs/runs/R129-open-instructions-read-only/manifest.json)
and [full results](../../coordination-runs/runs/R129-open-instructions-read-only/results.json)
preserve inputs, runtime identity, proposals, model events and separate assessments.
Source 0 is now available and used. These use the same four conversation cases as
R128, but the assembled context also changed. This is not an isolated prompt test,
held-out evaluation, end-to-end result or estimate of reliable performance.

The planned code, instruction and measurement changes are implemented. Reliable
coordination judgment is not achieved. Remaining uncertainty is substantive: the
model can state a relevant constraint while still choosing a weak next question.
Further prompt patches, model comparisons or live plays need a new, bounded test
decision; none was silently added here. All historical plays and failures remain.

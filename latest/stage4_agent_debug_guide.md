# Stage 4 agent: how it operates, for debugging

For the owner, 2026-11-03. Describes the code as it stands in the uncommitted `WASEL/` working tree, based on application
`48749e7`. Invented data only. Read `WASEL/src/wasel_core/coordination/` for the final word.

## Where everything is

| What | File |
|---|---|
| Events, wakes, deadlines, retries | `WASEL/src/wasel_core/coordination/agent.py` (`CaseCoordinator`) |
| The step loop | same file (`ToolLoopAgent._loop`) |
| Tools, what the model sees, every rule | `WASEL/src/wasel_core/coordination/tools.py` (`CaseTools`) |
| The system prompt | `agent_instructions.md` + `cause_hints.md`, same folder, joined into one |
| Saved records | `WASEL/src/wasel_core/memory/coordination.py` (`SQLiteCoordinationStore`) |
| Model and limits | `WASEL/examples/coordination-luna.toml` |
| Silence timings, managers | `WASEL/examples/simulator.toml` |
| Test runs and prompt versions | `experiments/coordination-runs/log.md`, `prompts/` |

## The two loops

**Outer loop: events.** Nothing runs between events. An event starts a wake, one at a time.

| Event | What happens first | Wake reason |
|---|---|---|
| Merchant rejects a cancellation | Case opens; their reply is saved as claim 1 | `case_opened` |
| A person replies | Saved, attached to their case; their pending deadlines cancelled | `reply_from_merchant`, `reply_from_parcel_holder`, `reply_from_branch_manager` |
| 24 hours of silence, no proposal pending | Order re-read | `no_answer` |
| A deadline finds a new company step | Order re-read | `order_changed` |
| A failed wake's retry | After 15 minutes | The same reason |

**Deadlines with no model call:** the 2-hour reminder repeats the last question. Follow-through silence at 24 hours tells the
manager and flags. Manager silence at 24 hours flags. The timeline check repeats daily after a decision.

**Inner loop: one wake.** `tools.py` builds the observation once. Then, up to 18 times: the model returns one JSON action,
code checks and runs it, and the result or error is added to the conversation. Each wake starts a fresh conversation, so
saved records are the agent's only memory.

**How a wake ends**

| Outcome | Cause | Then |
|---|---|---|
| `waiting` | `wait` accepted | Sleeps until the next event |
| `closed` | `close_case` accepted | Done |
| `flagged` | No Branch Manager for the branch | A person must look |
| `stalled` | 18 steps used | Case flagged `agent_stalled` |
| `failed` | Provider failure, timeout, unreadable order | Retry after 15 minutes; flagged `wake_failed` after 3 failures |

Limits per wake: 300 seconds, 45 per model call, 24 model attempts, 2 corrections for unreadable output, 2 retries.

## What the model sees at the start of each wake

`now`, `wake.reason`, `case` (order, trigger, opened at, flag, current order and `new_steps_since_last_wake`), `people`
(contactable, language known, waiting for reply, questions left, and everyone who held the parcel by step),
`not_yet_answered_by`, `messages` (numbered), `claims` (numbered), `evidence` (numbered), `your_latest_thinking`,
`working_theory`, `follow_through`, `latest_proposal`.

It never sees contact details; it names roles. Message numbers count every message in the case, in and out.

## Every tool and what code enforces

"Once" means code refuses the first try in that wake and lets the agent decide on the second. These are nudges. The others
are hard rules.

| Tool | Code enforces |
|---|---|
| `read_case`, `read_order` | Read only |
| `read_order_details` | This order only; saved as evidence |
| `read_earlier_cases` | Read only |
| `compare_phones` | Each value must come from the record or someone's words. Code decides same, near, different or unreadable. Saved as evidence |
| `update_theory` | At most 6 causes. Supported or ruled out must cite real `claim:N`, `evidence:N` or `step:N`. It cannot tell whether the citation really supports the cause |
| `message_person` | See below |
| `save_claim` | Exact words from an inbound message; attributed by code |
| `propose_to_manager` | See below |
| `record_decision` | Only the manager's own message, after the proposal, with exact words |
| `tell_decision` | Only after approve or change, to merchant or holder, once each. Must say if it asks them to act; code adds "Will you do this?" |
| `record_follow_through` | Exact words from someone asked to act. No goes to the manager and flags |
| `close_case` | Needs a newer company step, or the manager's exact words |
| `wait` | See below |

**`message_person` refuses when:**
- Thinking fields are missing (`established`, `cause_tests`, `does_not_fit`).
- `what_answer_changes` is empty.
- It is the 24-hour silence wake and no decision exists: propose instead.
- Fewer than 2 causes are saved, before a decision.
- Once: it is to the manager and no proposal exists yet.
- Several people held the parcel and `holder_step` is missing, or that person has no contact.
- One message per person per wake.
- They have not replied since the last question.
- 3 questions to this person, until the manager decides; after that no limit.
- The text lacks this order number, names another order, copies the manager, or repeats an exact earlier message.
- It shows the company's phone number to someone who has not given a number.
- Their language is unknown and there is no Arabic version.
- The company order changed during the wake.

**`propose_to_manager` refuses when:**
- Thinking fields, `what_happened` or `proposed_solution` are missing.
- A proposal is pending, or the manager decided and there is no new evidence.
- No theory is saved, or no real claim is cited.
- Someone's reply is still awaited, except on the 24-hour silence wake.
- Once: the conclusion check, asking for the best explanation and saying proof is not needed.

**`wait` refuses when:**
- Once on the first wake: the merchant or someone who held the parcel has not been asked.
- Once: the manager just replied to a pending proposal.
- Once: someone asked to act has replied.
- Once: nobody has been asked to act on an approved decision.
- The merchant was not told an approved decision.
- Nothing would wake the case.

## Rules that are only instructions

Code cannot check these, so the model can break them: the chain-of-events walk, one idea per cause, whether "supported" is
honest, turning `does_not_fit` into action, the sharing rules beyond the checks above, wording, no accusing, the language
choice, and who should really act on a decision.

## What a proposal contains

Code writes the text: conclusion (supported causes as "Most likely cause", or "Could not determine the cause"), proposed
solution, what happened, ruled out, still open, what was checked, every company step, who said what, conflicts, unknowns. The
agent supplies the pieces. The manager replies approve, change or decline; WASEL changes nothing itself.

## Debugging a case

- `store.case_trace(merchant, case_id)`: every wake, thought, tool call, result, model call and cost, in order.
- `store.case_messages`, `case_claims`, `case_evidence`, `case_causes`, `case_proposals`, `case_commitments`, `case_deadlines`.
- `WASEL/logs/coordination-diagnostics.jsonl`: one line per wake.
- `scratch/coordination-investigation/<run>/results.json`: `messages` and `trace` for each case, from runs since the transcript run.

## Known gaps

- **Manual testing:** no tool yet lets the owner play the people. The existing probes use models or fixed scripts.
- **Not tested live:** the two latest fixes (no proposal while replies are awaited, the manager question nudge) pass offline
  tests only. They were not run with a real model.
- **Not rerun:** the full regression set has not run on any change since application `48749e7`.
- **Not committed:** all of this is in the application working tree. `prompt-v6` is the last saved copy; the next live run
  will record a new version.
- **Not built:** delay triggers, M39–M42, M44, real integrations.
- **Unreviewed:** the cause hints (M49) are a draft, not company knowledge.

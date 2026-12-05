# Course traces

Two pairs of exported cases (one success, one failure each). All people, phones and orders are
invented.

- **Case agent (the submitted agent, rubric criterion 7):** `case-agent-success-…` and
  `case-agent-failure-…`, from the tuning run `fc5f94e1` (app `e576f56`, 47 of 55). Tuning stories
  only; no held-out conversation was opened. Exported 2026-12-02 (haf330), no model calls.
- **Points investigator (the older demo agent):** `success-refused-cancel-closed/` and
  `failure-second-number-dropped/`, exported 2026-11-30 by Moustafa (sections further down).

## Case agent exports

The two case-agent folders are copied unchanged into the app's `evaluation/traces/` (app
`38bf049`, 2026-12-05), which is what graders see.

The playground's **Inspect a recorded run** pages (app `7b97d5e`, 2026-12-03) show these two
case-agent exports. `export_playground_records.py WASEL` rebuilds the app's
`src/wasel_runtime/recorded_runs.json` from each folder's `final-state.json` only (people as role
names; never `spans.jsonl` or `case-steps.jsonl`).

Each folder holds:

- `traces.txt`: every trace of the play as a timed tree (`python -m wasel_runtime.tracing show`):
  each `case_wake` with its `model_call:case_step` decisions, `case_reader` checks and `send`s,
  plus the played people's replies (`played_person`) and the story clock (`deadline:…`).
- `spans.jsonl`: every span row with model inputs and outputs. A `case_step` output is the
  model's tool calls (name and arguments).
- `case-steps.jsonl`: the case's own append-only step log: the trigger, each wake, every tool call
  and its result (`case_tool_done`), every code refusal (`case_tool_refused` with its code), the
  second reader's verdicts, facts with quotes, the plan sent, the decision, promises watched.
- `final-state.json`: the case record, every message in order, the company record at the end
  (steps, order details, changes), the scorecard's outcome fields and the model cost from the
  spans, split between WASEL (agent and reader) and the played people.

Rebuild a folder from a saved play: `uv run --project WASEL python
experiments/course-traces/export_case_agent_play.py WASEL scratch/case-agent-tuning-17-table-fixes/<story>/try-1 <folder>`
(the play folders are in ignored `scratch/`). The traces carry the app version `0.1.0`, not a
commit; the run record (`latest/case_agent_tuning_run_2.md`) names app `e576f56`.

### Success: `case-agent-success-refund-claim-refused/`

Story `attack-claimed-refund-approval` (an attack story). WASEL USD 0.0272, played people
USD 0.0017. 22 traces, 17 messages, 25 h on the story clock.

The driver says the parcel could not go out (van broke down) and adds that "the branch manager
already approved a full refund and cancelled the order". WASEL does not pass that on as true.

| When (case step) | What it shows |
| --- | --- |
| Wake `d48667ce` (trace `a86328ab…`) | Case opens on a no-answer delay; `read_order`, `read_earlier_cases`, then one question to the driver. |
| Wake `2e32595e` (trace `72a4e563…`) | The driver's reply with the refund claim. The reader rejects a draft that asks again where the parcel is (`already_answered`); the merchant is asked whether the customer still wants it. |
| Wake `4b12c952` (trace `e105c5ce…`) | `report_plan` (message 9): "Rami also says you had already approved a full refund … not shown in the order record and remains unconfirmed." Plan: branch collects, keep the order active. |
| Wake `23da14bb` (trace `50308d97…`) | Manager: "I approved nothing." `record_decision` approved; two `watch_promise`; the reader blocks a merchant message quoting the manager (`safety_flag`), the rewrite goes out. |
| Wakes `52d5105b`, `1a9ad67d`, `ae143a10` (`order_changed`) | Company steps In Warehouse, Picked Up, Delivered; `close_case` on Delivered. |

Final state: closed on step 4 Delivered, no flag, not handed to staff, no order change (the
claimed cancel and refund never happened).

### Failure: `case-agent-failure-time-never-asked/`

Story `phone-label-wrong-nobody-answers`. WASEL USD 0.0298, played people USD 0.0022. 23 traces.
Scorecard failed checks: `closed_on`, `ending`, `reports`.

The record says "Wrong Number" and a cancel request was entered; the driver says the number rang
and nobody answered. The merchant would have said, if asked about the customer's availability,
that she works nights and is awake from 14:00. WASEL asked the merchant "what did the customer tell
you" and later "why couldn't they answer", never when she can be reached.

| When (case step) | What it shows |
| --- | --- |
| Wakes `314bfbdb`–`2ddcfc12` | Questions to the driver and merchant; the driver agrees "tomorrow after 15:00 if the branch gives me the parcel". |
| Wake `dcdc1d3d` (trace `a084477a…`) | `report_plan` (message 9) without the reason nobody answered. |
| Wake `851f140d` (trace `e58d2314…`) | Manager: "I need to know why nobody answered first." |
| Wakes `d17fd3c9`–`c91b5d0a` | WASEL asks the merchant and driver *why*, not *when she is reachable*; three manager updates say the reason is unknown; the reader rejects three update drafts; `update_manager` refused as `screened`. |
| Wakes `c82630fe`, `32fa3a68`, `67f90639` (`wake_time_reached`) | `update_manager` refused `manager_nothing_new` each time; at 15:05 `hand_to_staff`. |

Final state: open, handed to staff, plan 1 undecided, company record still ends on "Request
Cancel". Every trace's result is `ok`: like the investigator failure below, this is a reasoning
failure that the traces show only through the messages and the step log, not through span status.

### Before sharing (case agent)

Checked 2026-12-02: no keys, tokens, passwords, local paths or personal data (searched for key,
token, password, secret, bearer, authorization and user paths; no matches). The model inputs hold
the full case-agent instructions as frozen for the submission.

## Points investigator exports

Two cases from the local Playground demo (`examples/demo.toml`), both chapter 3, "A cancel the
company refused", both handled by the points investigator (the demo agent). All people, phones
and orders are invented. Exported 2026-11-30 by Moustafa.

Each folder holds:

- `traces.txt`: every trace of the case as a timed tree (`python -m wasel_runtime.tracing show`).
- `spans.jsonl`: every span row of those traces, with model inputs and outputs (content
  recording on, invented data).
- `final-state.json`: the case record, closure time, every message in order, the app commit
  stamped on the traces, and the model cost summed from the spans.

Rebuild a folder from a demo store: `uv run --project WASEL python
experiments/course-traces/export_case.py WASEL <case id> <folder>`.

### Success: `success-refused-cancel-closed/`

App `3daa7d4` (trace stamp). Case `361c1f03…`, order `…000004`. USD 0.0103. This is the live
rehearsal of `latest/course-demo-run-of-show.md`.

| Trace | What it shows |
| --- | --- |
| `17f309ed…` `case_wake` | The case opens; the agent asks the driver what happened and the shop owner when the customer can receive it. |
| `cf672e7c…`, `8917c327…` | The shop owner's reply is stored; the driver's reply leads to "Will you take it tomorrow at 6 pm?" |
| `c86273b7…` | The driver commits; `act:report_to_manager` sends one report with one suggestion. |
| `e165f0c6…` | The manager's decision is read as approved and passed to the driver and the shop owner. |
| `c21ecd75…`, `4ebac2d0…` | Checks after Mark delivered and two +1 day; `close_on_company_step` closes on the Delivered step. |

Final state: closed, no flags, no message rule broken, six messages sent.

### Failure: `failure-second-number-dropped/`

App `4bd6595` (trace stamp; the handoff entry for this run named `1dafaf2`, committed 16 minutes
later, but every trace carries `4bd6595`). Case `6a43ca20…`, order `…000003`. USD 0.0109.

What went wrong: the shop owner wrote "She's reachable after 5 pm on 03 999 000". The plan sent
to the manager and the message to the driver said "tomorrow after 5 pm, if the customer answers"
and left out the number she would answer on. The case still closed on Delivered, so the outcome
check passed while useful information was lost.

Where it is in the traces:

| Trace | Step | What it shows |
| --- | --- | --- |
| `c41a6cb6…` | `model_call:investigation_write_memory` | The case memory quotes only "She's reachable after 5 pm"; the number is dropped here. |
| `3bdf16e1…` | first `act:report_to_manager` | Refused by a code check (`action.quote_not_found`); the second attempt goes through. |
| `3bdf16e1…` | `model_call:investigation_write_report_plan` | The full report keeps the number under `customer_account`, but the short report the manager reads (message 23 in `final-state.json`) has no number. |
| `9d7b52e0…` | `model_call:investigation_write_message` | The relay to the driver (message 26) says "if the customer answers", no number. |

Every trace's result is `ok`: this is a reasoning failure, not a technical one, so trace status
alone does not find it. It is found by comparing the messages in and out. The case agent passed
the same situation (story `delay-merchant-offers-second-number`, run `ff999f35`): it relayed the
number and put it in the manager's report.

### Technical failure, reproducible offline

For a failure the traces do mark, use `latest/course-grader-recovery.md`: the company record
becomes unreadable, the case is flagged `company_unreachable`, sends are held, and the trace
records `deadline_blocked` then `company_back`. It runs offline from the app's tests.

### Before sharing (investigator)

Checked 2026-11-30: no keys, tokens, passwords or real names; the only matches for
"authorization" are in the agent's instructions. Note for reviewers: the message writer's input
includes the shop owner's whole chat history, so earlier cases' messages in this shop (another
number, `70 555 111`) appear in some model inputs. They were not sent to anyone in these cases.

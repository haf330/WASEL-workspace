# Course traces: one success, one failure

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

## Success: `success-refused-cancel-closed/`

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

## Failure: `failure-second-number-dropped/`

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

## Technical failure, reproducible offline

For a failure the traces do mark, use `latest/course-grader-recovery.md`: the company record
becomes unreadable, the case is flagged `company_unreachable`, sends are held, and the trace
records `deadline_blocked` then `company_back`. It runs offline from the app's tests.

## Before sharing

Checked 2026-11-30: no keys, tokens, passwords or real names; the only matches for
"authorization" are in the agent's instructions. Note for reviewers: the message writer's input
includes the shop owner's whole chat history, so earlier cases' messages in this shop (another
number, `70 555 111`) appear in some model inputs. They were not sent to anyone in these cases.

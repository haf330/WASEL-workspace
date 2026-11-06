# Split design test copy

The design agreed with the owner on 2026-11-05, built as a test copy. Decisions: `../draft_split_prompts.md`. Not product code: the application is
unchanged, and its checked tools still run every send.

**Calls, one prompt each, in `prompts/`:**

| Call | Model | Job |
|---|---|---|
| `decide` | Luna | One chain step: learned, means, still need, next, why; what to share |
| `write_message` | Luna | Question, request, answer, result, manager update, reminder or closing |
| `write_report` | Luna | The report to the Branch Manager |
| `review_message` | Haiku | Blocks a bad message, saying where it started |
| `review_report` | Haiku | Blocks a bad report |
| `read_confirmation` | Luna | Lists details someone corrected |
| `read_decision` | Luna | Reads the manager's reply: approve, change, decline, task or unclear |
| `read_follow_through` | Luna | Reads the answer to "will you do it" |

**What code does:** sends each person the order's details to confirm, in English and Arabic, with the agent's first question to one of
them; holds a question for someone who has not answered; compares phone numbers people write with the record; adds the local time, times of
steps and messages, and what the holder on record usually means; sends a writing block back to the writer and a decision block back to the
deciding step, flagging the case after two blocks; sends a report blocked twice with the reviewer's concern; records the manager's
decision, sends the closing messages, asks whoever must act whether they will, and closes the case.

**Choices made while building, for the owner to confirm:**
- A reviewer outage lets the message go, and the trace says so. A failed reminder falls back to the fixed reminder text.
- A manager task is stored as a set-aside report, so a new report can follow; nobody is told a decision.
- A report is refused while anyone still owes a reply, including to the confirmation.
- After everyone who had to act answers, the case closes with no further message.

Play it, optionally with a second order for the same merchant and driver:

```bash
uv run --project WASEL python experiments/coordination-play/play.py start phone-label-wrong-nobody-answers --agent split --change "Why."
```

```bash
uv run --project WASEL python experiments/coordination-play/play.py start phone-label-wrong-nobody-answers --agent split --second refused-really-postponed --change "Why."
```

Offline checks, every model call scripted:

```bash
uv run --project WASEL pytest experiments/coordination-chain/split/test_split.py -q
```

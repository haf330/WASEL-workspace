# Split design test copy

The design agreed with the owner on 2026-11-05, built as a test copy. Decisions: `../draft_split_prompts.md`. Not product code: the application is
unchanged, and its checked tools still run every send.

**No reviewers (owner, 2026-11-06).** The Haiku message and report reviewers were removed after R075, where the message
reviewer blocked the right question and its suggested message led the agent astray. They are in history before this change
(`prompts/review_*.md`, `score_reviewer.py`, `review_cases.json`).

**Redesign stage one (owner, 2026-11-10).** Code now keeps what people said (`facts`) and every point asked with its state
(`asked`: waiting, answered, not answered in their reply, no reply), in the case trace. The deciding call no longer retells the
case or writes person states and differences; the report shows what each person said from the kept facts, and the report writer
lists remaining differences. Not yet built: procedure and stop rules in code, per-reason checklists, the report built from facts.
The version before this change is `af836ef` (bench version B).

**Redesign stage two (owner, 2026-11-10).** Each asked point is tagged `cause` or `way_forward` (`ability` or `condition`)
and names any earlier point it `repeats`; the deciding step states `cause` (open, found, cannot_be_found). Code refuses: a
way-forward point while the cause is open; a condition point before an ability point is answered; a point the same person
already answered, or skipped twice; more than one request to act now, apart from one follow-up. No message cap yet: the case
file shows `messages_to_people_before_report` so plays can be read for it.
The writer gets the tagged points and asks exactly those, so these rules cover everything sent.

**Redesign stage three (owner, 2026-11-10).** `checklists.json` holds draft checklists per recorded reason (drafts until
T009). The case file shows the items for the case's reason, the general ones and the way-forward ones, each with its status; each
point names the `item` it covers, and the deciding step can `skip` an item with why. Code holds way-forward points and the report
until every cause item is covered; items whose skip rule is "never" cannot be skipped; the report lists items marked not needed.

**Role limits.** `roles.json` says what each role can and cannot do (owner, 2026-11-07). It is a draft; company facts stay under T009.
The deciding step, the writer, the report writer and the decision reader get it.

**Calls, one prompt each, in `prompts/`:**

| Call | Model | Job |
|---|---|---|
| `read_reply` | Luna | Reads each reply from the merchant or a parcel holder once: what it says (own, or passed on from the customer), which of that person's earlier entries it replaces, which asked points it answers, and any question to WASEL |
| `decide` | Luna | One chain step: `thinking` as its only scratchpad (no length cap), scenarios and the most plausible one, open questions (whom to ask and why), ways forward (has, needs, missing question ids, blocked by); next and why; what to share, and the one or two `points` a question asks |
| `write_message` | Luna | Question, request, answer, result, manager update, reminder or closing |
| `write_report` | Luna | The report to the Branch Manager, with any differences that remain |
| `read_confirmation` | Luna | Lists details someone corrected |
| `read_decision` | Luna | Reads the manager's reply: approve, change, decline, task or unclear |
| `read_follow_through` | Luna | Reads the answer to "will you do it" |

**What code does:** sends each person the order's details to confirm, in English and Arabic, with the agent's first question to one of
them; holds a question for someone who has not answered; compares phone numbers people write with the record (it no longer hides the company's phone, owner 2026-11-07); adds the local time, times of
steps and messages, and what the holder on record usually means; records the manager's decision, sends the closing messages, asks whoever must act whether they will, and closes the case.

**Choices made while building, for the owner to confirm:**
- A failed reminder falls back to the fixed reminder text.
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

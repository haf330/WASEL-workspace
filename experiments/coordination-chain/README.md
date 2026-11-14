# Chain loop test copy

> **Historical since 2026-11-14.** The open design now lives in the application as the case investigator
> (`WASEL/src/wasel_core/coordination/investigation/`, owner decision). The old application agents this code
> builds on were removed, so this copy and its tests no longer run. It is kept as a record. The question set
> (`open/question_set/`) and the play tool (`experiments/coordination-play/`) now use the application's
> investigator.

A rough test of the owner's idea, 2026-11-04: the agent works like support staff, and chains its reasoning. Not product code. The application is unchanged.

**The loop.** Start from the order and two messages, one from whoever asked to cancel and one from the merchant. Then repeat: analyze, take one action, read the result. One action is a tool, a message to one person, or the report to the Branch Manager. The manager decides, and the agent passes that on.

**What each tool can return.** This is also in `chain_instructions.md`.

| Tool | Returns | Application tool |
|---|---|---|
| `order_steps` | Every step: status, holder, reason, detail and time. Also branch, delay and cancel counts | `read_order` |
| `order_details` | Name, phone, other phone, address and price: now, as first submitted, and the differences | `read_order_details` |
| `earlier_cases` | Earlier cases on this order, how they ended and what was found | `read_earlier_cases` |
| `compare_phones` | Whether two numbers are the same or how they differ | `compare_phones` |

No tool can show whether a call was made, where a driver went, what a customer said, or company rules. These tools run on the simulator; what the real company can return is unverified (T009).

**How it differs from the application's agent.** One person at a time, no reviewer, no cause lists, no hints, no practical limit on questions for now (owner), and the agent may still ask someone after silence. Everything else goes through the same checked tools.

**Trust (owner, 2026-11-04).** What someone says they did, saw or know is taken as fact. It is doubted only if the record or another person says otherwise, which is then a conflict. This differs from the application, where statements stay unverified claims, so adopting it there would revise that rule.

**Who to contact (owner, 2026-11-04).** It starts from who gave the reason. It cannot reach Customer Service (M3 covers merchants, drivers and managers), so it asks the closest person and reports the gap.

**Trying to solve it (owner, 2026-11-04).** It may ask someone for a small try that could fill a gap, and tell whoever needs to know, before the manager decides. The application allows only questions at that stage, so adopting this would revise that rule. A `tell` message expects no reply.

**Disagreements (owner, 2026-11-04).** Someone may be lying and the model cannot tell. It checks once, briefly, that people mean the same order, person and place, only when something suggests they may not. It hears each person's own account first, then puts the other account to them, waits, and reports the conflict rather than guessing. A further try by someone involved does not settle it.

**Silence.** A reminder repeats the question at 2 hours. At 24 hours the agent assesses its other useful options. Those timers are the existing settings.

**Fixes stay general (owner, 2026-11-04).** Prompt changes are general rules, not rules or examples from the case just played.

**Limits.**
- The opening message from whoever asked to cancel is only the recorded reason and detail, because the scenarios hold no fuller sentence.
- After the report, the old step loop still runs the case, so a decline still ends with no next step.
- The file swaps a tool class at run time and switches off two application rules during its work. Fine for a test, not how to build it.

Play it:

```bash
uv run --project WASEL python experiments/coordination-play/play.py start phone-label-wrong-nobody-answers --agent chain --change "Why."
```

Offline checks, with a scripted model:

```bash
uv run --project WASEL pytest experiments/coordination-chain/test_chain.py -q
```

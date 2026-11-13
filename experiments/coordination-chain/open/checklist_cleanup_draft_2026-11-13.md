# Draft: cause-based checklist cleanup for the open decider — 2026-11-13

**Status:** APPLIED 2026-11-13 on owner approval, as drafted, plus H1 kept under C_NOT_HEARD as the audit table says. Files: `open/playbook.json`, `open_design.playbook_for`, `decide.md`, `roles.json`, and a wording touch in `write_report.md`. Tests: `test_the_playbook_is_cause_based_and_readable`, `test_settled_causes_hide_their_neighbours_questions`. Not yet measured with the model. Source: `menu/checklists.json`, which open
turns into its playbook (`open_design.playbook_for`). The menu agent and its tests also read that
file, so the proposal gives open its own playbook and leaves the menu file unchanged.

## The problem in one sentence

Each item's condition is only "the driver called" or "the driver went". Nothing hides the
questions for one cause once another cause is settled, so the agent keeps asking questions that
cannot change anything. R139 (K3, P4), R135 (H3/H6) and R130 (C2) all show this.

## The general rule (for every reason)

The playbook lists **possible causes**, each with the **one or two questions that test it**,
and **what to do when it is established**. Three rules apply on top:

1. **Before any cause is settled,** ask the person's own account first, then the questions that
   best tell the live causes apart.
2. **Once a cause is established,** stop asking questions that only test the other causes. Do
   what that cause allows (for example, the corrected-number call), then report.
3. **When no reachable person can settle the remaining causes,** report them as open.

Way-forward questions (this trip, receiving limits) come only after the cause is settled, as the
cause-first rule already says. Receiving limits (C2) become a report topic, not a question to
ask during the investigation.

## Item-by-item audit

Keep = unchanged. Narrow = keep with a tighter condition. Drop = not offered as a question.

### General (all reasons)

| Item | Verdict | Why |
|---|---|---|
| E0 own account | Keep, first | Everything starts here |
| E5 went / E8 called | Narrow: only if E0 did not say | Usually answered by E0 |
| E3 why neither went nor called | Keep | Tests "no real attempt" |
| E4 parcel with him | Keep, same condition | Tests "parcel not with driver" |
| E6 merchant spoke to customer, C1 customer's account | Narrow: skip when the rejection already gives the customer's account | The rejection often contains it (R130, R135) |
| C2 receiving limits | Drop as an investigation question; report topic only | Produced the R130 merchant question |
| E1, E2 tool checks | Keep | Cheap and not a question |

### Phone: shared K1–K3 (No Answer, Wrong Number)

| Item | Verdict | Why |
|---|---|---|
| K1 which number | Keep | Separates "called another number" from the rest |
| K2 where the number came from | Keep, right after K1 | Settles "called another number" |
| K3 what happened on the call | Narrow: **only when he called the number on the order** | If he called another number, the cause is settled (R139) |

### No Answer

| Item | Verdict | Why |
|---|---|---|
| N5 time of the calls | Narrow: only when he called the order's number | The time cannot matter for a wrong number |
| Causes | Keep: number / hour / phone off | When "called another number" is established, act: the corrected-number call |

### Wrong Number

| Item | Verdict | Why |
|---|---|---|
| P4 the number the merchant has | Narrow: skip when the rejection already states the number is correct | Produced the R139 merchant question |
| P5 where the order's number came from | Narrow: only when he called the order's number and it reached a stranger or was out of service | Tests "the order's number is wrong" only when that is live |
| C_MISLABEL (tested by K3) | Narrow with K3 | Only meaningful for a call to the order's number |
| When "called another number" is established | Act: ask him to call the number on the order, then report | The R138 path; R139 never got there |

### Customer refused

| Item | Verdict | Why |
|---|---|---|
| R1 customer's words | Keep, first | Settles most refusal causes |
| R2 door or phone | Keep | — |
| R3 who refused | Narrow: only when R2 is at the door | Not meaningful by phone |
| R4 refused the order, or only that day | Keep | Separates "does not want it" from "not now" |
| R5, R6 the amounts | Narrow: only when the refusal mentions price or payment | Not relevant to other refusals |

### Address not found

| Item | Verdict | Why |
|---|---|---|
| A1 which part was not found, A2 where he looked | Keep | Each tests one cause |
| A3 call for directions | Keep, when he called | — |

### Customer not at address

| Item | Verdict | Why |
|---|---|---|
| H1 what he did at the door, H2 time, H5 right place | Keep, as one follow-up | Wrong-door and time are testable |
| H3 anyone else there | Drop as a question | It probes a dispute nobody reachable can settle (R135) |
| H6 what the person there said | Narrow: only when the driver himself says someone was there | Asking otherwise tests honesty |
| C_NOT_HEARD | Keep as a possible cause, with no test question | It stays open in the report when the accounts conflict |

### Request rule (in `decide.md`)

"Call a corrected number, after something changed that could make the call work" does not cover
R138/R139, where nothing on the order changed and the driver dialled the wrong number. Proposed:
"call the number on the order, when the number he called was not that one, or after the number
was corrected."

## How it would be built

- **Playbook file:** a small `open/playbook.json` with causes, their tests, plain-English
  conditions and the action when established. It is built from the audit above. `menu` is
  unchanged.
- **What the decider sees:** `open_design.playbook_for` shows causes with their tests,
  instead of the flat `worth_finding_out` list and the garbled conditions such as "only when not
  when E5 is no".
- **Showing only open items:** whether a cause is settled is the decider's judgment, as now.
  The playbook says which tests stop mattering once it is. No code gate.
- **Tests:** offline tests check the new playbook structure, that every condition reads as
  plain English, and that the menu agent's tests still pass.

## Measurement

- **Question set:** 12 points, three samples each (36 calls, about $0.05), to replace the
  single-sample baseline.
- **Live replay:** `phone-driver-used-old-number`. Success means it asks where he got the number,
  makes the call request, and reports without asking about the dead call.
- **Not yet measured:** the earlier report and manager-task fixes.

Judgment: **7/10**. It removes the source of most of the bad questions seen in R130–R139, and it
shortens what the decider reads. Risk: a condition that is too tight can hide a question that
mattered. The 36-call baseline is there to catch that.

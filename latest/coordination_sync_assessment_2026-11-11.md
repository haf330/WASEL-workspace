# Coordination sync and next contribution — 2026-11-11

## Superseded next-step context — sync on 2026-11-12

The E8 implementation and reader harness described below were subsequently replaced
and removed by haf330. Do not restore them or treat provider recovery for that
harness as the next task. See the [current ownership, assessment and prompt](coordination_next_increment_2026-11-12.md).
The original dated observations below remain historical evidence.

## Follow-through — bounded offline increment, 2026-11-11

The owner subsequently said “go ahead”; reservation `d5cab4a` was published before
implementation. The [E8 review](../experiments/coordination-chain/menu/e8_correction_review_2026-11-11.md)
records the implemented source-link/correction boundary, literal traces, checks and
remaining choices. The assessment below is the pre-fix checkpoint, including the
original observation; it is retained as evidence. haf330's broader coordination
ownership/R109 remain. The subsequent authorized
[reader-only attempt](../experiments/coordination-chain/menu/reader_review_2026-11-11.md)
stopped on provider access denial without a completion; live semantic evaluation
remains incomplete. No D1 approval, live play or product status change.

## Refreshed state

Workspace fast-forwarded safely from `4e1ede6` to
`197e614a6885d35fee4c53dbcdf735bbe27aec5d`. Application main/origin remains
`3660ed6a0224097705c3e80379610f975476b498`; the redesign ref remains
`47c47d79e324868c4cd8d6bb1a9755586db3c9c9`. Both established origins were fetched.
The two unrelated untracked files were preserved. Intention `513325c` was published
before this assessment. This is documentation and offline inspection only.

haf330 retains coordination ownership. The new
[menu copy](../experiments/coordination-chain/menu/README.md) is built beside the
[split](../experiments/coordination-chain/split/README.md), which it imports.
The split's three reverted files match checkpoint `0c07db9`; its other redesign
work remains. [R109](../experiments/coordination-runs/runs/R109-play-menu-refused-really-postponed/manifest.json)
is still started, with only the opening message exercised live in the shared
record. Continue that play with its owner; do not run a bench unless asked.

## What changed the priority

The incoming redesign already keeps reply facts and asked points in code, applies
draft per-reason checklists, and constructs allowed moves before a small model
selection. Adding another independent fact store would now duplicate more work.
The [facts prototype](../experiments/coordination-facts/README.md) still has distinct
exact-source, event-scope, replay and ambiguity mechanics, but they are not adopted
by the menu copy. [D1](../experiments/coordination-facts/d1_clarification_contract_proposal_2026-11-10.md)
remains unapproved; this sync is not approval to implement it or transfer ownership.

| Current implementation | Remaining boundary |
|---|---|
| Split `_facts` keeps reader entries and same-thread replacement history; menu reuses it. | Entries are reader interpretations, not the prototype's exact-bound typed assertions. |
| Menu `_read_replies` records checklist item answers and same-outing limits. | Already answered items are excluded from later reader inputs and filtered from its output. |
| Menu `_item_reads` projects recorded gate values; `_menu` uses them for allowed moves. | The fact replacement log and gate projection are separate; a corrected account can leave a stale gate. |
| Existing scripted tests cover normal yes/no gates, waits, retries, reporting and updates. | They do not cover an answered yes/no gate followed by an explicit correction of that same event. |

Sources: [menu implementation](../experiments/coordination-chain/menu/menu.py),
[reader prompt](../experiments/coordination-chain/menu/prompts/read_reply.md),
[menu tests](../experiments/coordination-chain/menu/test_menu.py),
[split projection](../experiments/coordination-chain/split/split.py).

Read-only scripted observation on `197e614` with application source `47c47d7`:

| Literal input / supplied reader result | Observed mechanics |
|---|---|
| Holder: “I called the customer in attempt 1.” Reader records E0 covered and E8=yes. | Menu offers N2, which number was called. |
| Holder: “Correction: for that same attempt I did not call.” Scripted reader returns “For attempt 1 I did not call.”, `replaces=[F1]`, and E8=no. | E8 is absent from reader input; filtering drops its returned E8=no. Stored latest item list is empty; effective E8 stays yes. N2 remains listed; E3/E4 are absent. |

This demonstrates a projection inconsistency given supplied reader outputs, not
that a real model extracts either reply correctly. No fix was made.

## Recommended next increment: explicit correction reaches the menu gate

**Proposal, 9/10:** a small test-first increment for the **E8 call-made gate and its
N2 dependency**, coordinated with haf330 before any owned-file edits. It addresses
a direct inconsistency in the current experiment and can be checked offline. This
is a higher immediate contribution than extending the isolated D1 representation.
It does not establish model-reading quality or accepted company policy.

Freeze a literal same-attempt trace: the holder first says “I called the customer
in attempt 1.” Then: “Correction: for that same attempt I did not call.” Script the
reader's initial E8=yes and its later E8=no plus replacement of the initial account.
Expected after the explicit correction: the fact history and effective gate agree;
N2 (which number was called) is not offered for a call the holder now says did not
happen; E3/E4 applicability follows the existing checklist conditions. Keep the
original answer and asked-point history, rather than rewrite it.

Bound the work to this one gate and explicit same-event correction. Add controls
for a different attempt, another speaker/relay, and exact reply replay so a broad
“last answer wins” change cannot silently replace unrelated accounts. If the current
reader schema cannot distinguish those cases, show the concrete gap and agree the
smallest needed source/event link before fixing behavior; do not invent a policy.
Do not automatically repeat an answered question or treat an unknown as no.

Completion criteria: reproduce the current mismatch as a failing regression;
keep corrected/retained facts and gate evidence consistent; prove N2 and E3/E4 menu
membership; preserve question history, replay and unrelated account/event controls;
run affected menu/split/play checks offline. No new store, application change,
general D1 adoption, checklist policy expansion, timer, live run or benchmark.
Implementation requires an explicit bounded reservation agreed with the active
coordination owner. No implementation reservation is taken by this assessment.

## Verification and limits

Incoming offline suites: 118 checks passed, with one setup-dependent failure from
a missing temporary usage ledger; that exact check then passed after initializing
an isolated zero-usage scratch ledger. All 119 checks are accounted for (14 menu,
93 split, 12 play); this is not a claim of 119 passes in one invocation. Source and
branch-only example settings were archived from `47c47d7`, without switching main.
Initial environment failures involved missing Windows time-zone data/settings and
an over-broad socket guard blocking the Windows loopback event-loop self-pipe.
Verification used existing local time-zone data and loopback permission while
blocking external connections/DNS. No live model completion occurred; all responses
were scripted. The correction observation above was repeated successfully.

All 34 independent facts-prototype tests and its standard Ruff lint/format checks
pass. Temporary runners, logs, branch exports, test databases and the zero-usage
ledger stay in ignored scratch; no real ledger/configuration or saved play changed.
The application checkout, owned experiments, existing fixtures/tests and dashboard
files remain unchanged by this assessment. Living documents and product README
were reviewed; update workspace context only. M64 stays held; T009/checklist
conditions remain drafts. D2/D3 and late-report precedence are separate decisions.

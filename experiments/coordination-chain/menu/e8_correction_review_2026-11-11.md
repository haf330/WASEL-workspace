# E8 explicit correction boundary — offline review, 2026-11-11

> **Superseded 2026-11-11 (owner, haf330).** The mechanism described here was replaced by one rule for every yes/no item;
> see the [menu README](README.md#corrected-yesno-answers-owner-2026-11-11). Its code, checks and harness were removed and can be
> restored from `0ef2afd`. Kept as history.

Status: bounded experimental mechanics, authorized by the owner's “go ahead” after
[the sync assessment](../../../latest/coordination_sync_assessment_2026-11-11.md).
Intention/reservation `d5cab4a` was published before implementation. Starting refs:
workspace `06439d3`, application main `3660ed6`, redesign source `47c47d7`.
haf330 retains broader coordination ownership/R109. No message sent to another owner.

## What changed

An answered E8 remains available to the reply reader. Optional `items[].said_index`
links E8 to one exact, zero-based entry in the current reader output's `said` list.
Code assigns the existing chronological F ID and retains it in the existing
`reply_read` trace; there is no new record store. `recorded_e8` exposes the previous
value and linked entry ID to the reader. Earlier entries include their existing
`of` attribution. Raw model output remains in the existing call trace.

A known E8 changes only when one E8 item supplies a yes/no value, links an in-range
`of: self` entry, and explicitly `replaces` the current linked, active E8 entry in
the same thread, role and holder step. Existing `replaces` means correction or
take-back of that account, never a later event. This is not D1 target clarification.
The menu's fact projection links that target to the selected new statement, even
when unrelated statements precede it; the imported split remains unchanged.
Other items and unrelated explicit corrections retain their existing behavior.

Invalid E8 replacements are filtered from the accepted projection, retaining their
new words and the raw reader output. Linked historical E8 targets are protected
against stale take-backs. This does not validate the language or prove that the
reader identified the same event correctly.

## Literal trace and verified evidence views

All words below are invented; model outputs are supplied by tests. Source references:
[implementation](menu.py), [reader contract](prompts/read_reply.md),
[focused tests](test_e8_corrections.py), [existing conditions](checklists.json).

Before, holder thread H, E8 unanswered:

```json
{"said":[{"text":"I called in attempt 1.","of":"self"}],"replaces":[],"points":[{"id":"Q1","answered":true}],"items":[{"id":"E8","value":"yes","said_index":0},{"id":"E0","value":null}]}
```

Accepted E8 links to F1; active F1 says called; E8=yes; N2 is offered and asked as
Q2. E3/E4 are not offered under the existing draft conditions.

After, same H, explicit same-attempt correction:

```json
{"said":[{"text":"The parcel is at the depot.","of":"self"},{"text":"For attempt 1 I did not call.","of":"self"}],"replaces":["F1"],"points":[{"id":"Q2","answered":false}],"items":[{"id":"E8","value":"no","said_index":1}]}
```

Expected and observed: E8=no linked to F3, F1 retained with `replaced_by: F3`,
F2 depot statement and F3 active. N2 is not offered; E3/E4 are offered. Q1 remains
answered and Q2 remains asked/not answered in this reply. Only the explicitly
selected E3 creates Q3. Report evidence (`_said_lines`) contains the corrected
account and the unrelated depot statement; this test does not send a report.
Replay through the existing coordinator with the same inbound dedupe key changes
neither traces, reader calls nor transcript.

## Adversarial inputs and observed boundaries

Each row starts from linked F1/E8=yes unless noted. Expected and observed mechanics
are the same in the focused tests; these are supplied interpretation controls.

| Literal change to the trace | Effective gate and evidence |
|---|---|
| `said: "In attempt 2 I did not call."`, E8=no, index 0, `replaces: []` | E8 stays yes; both events' statements retained. No automatic event switching. |
| E8=no/index 0/`replaces: ["F1"]`, different thread, role or holder step | E8 stays yes; F1 remains active; new attributed words retained. |
| Same request, linked `said[0].of: "customer"` | Relayed words retained; holder's E8/F1 untouched. |
| Same request, no target or nonexistent F999 | No gate change; no implicit target selection. |
| Same request, no index, out-of-range index, duplicate E8 items or value null | No gate change/take-back of F1; words retained. Known-to-unknown withdrawal is unresolved below. |
| Accepted F1→F2/no; later E8=yes names stale F1 | E8 stays no/F2; F1 still points to F2; later words remain visible. |
| After that, E8=yes explicitly corrects current F2 | E8=yes linked to F4; history F1→F2→F4; unrelated F3 remains active. |
| Initially `"I do not know whether I called."`, E8=null/index 0; later `"I checked my log: I called in attempt 1."`, E8=yes/index 0, no replacement | Answered progress retained, E8 becomes yes; both statements remain; no question invented. |
| Legacy E8=yes with two `said` entries but no source link; later correction names those entries | Legacy gate remains readable/yes; no inferred binding. Both old entries retained conservatively. |
| Linked F1/E8=yes, unrelated F2 depot A explicitly replaced by F3 depot B, E4=no | E8/F1 unchanged; unrelated correction and E4 behave as before. |

## Verification and remaining decisions

Red regression: answered E8 was absent from reader input. After the change, 17
focused checks pass. All 136 menu/split/play checks passed together (119 existing
plus 17 new); final strengthened focused assertions passed again, and the independent
facts prototype passes 34/34 unchanged. The normal trace also verifies gate applicability, exact
multi-entry replacement, active/report evidence, asked history and exact replay.
The pre-change mismatch was separately observed in the assessment: fact correction
was stored while the answered E8=no item was filtered out.

Tests use exact exported redesign source/settings (`47c47d7`) and a scratch-only
usage ledger, not a change to application main. External connections/DNS blocked;
Windows loopback enabled only to allow asyncio's event loop. No live model/play,
benchmark, saved-run mutation, new timer or sending integration. Schema/prompt
changes have not been exercised with a live reader. The existing compact `menu.py`
fails whole-file Ruff formatting both before and after this increment; no unrelated
reformat. Standard lint and the new test module's format check pass.

Open choices, not silently adopted policy:

- **Legacy links:** no migration guesses. All entries in an unlinked E8 source reply
  are conservatively protected from replacement because their item mapping is lost.
  This can delay a legitimate unrelated legacy correction; a migration/review contract
  is needed before narrowing that protection.
- **Known → unknown:** null cannot retract a known gate in this bounded mechanism;
  the unknown statement remains visible. Decide retraction semantics separately.
- **Later attempts:** retain their accounts without switching this gate to them.
  Choosing the current attempt and resolving competing accounts remain separate work.
- **Reader truth:** `replaces`, index, value and attribution are supplied interpretation;
  there is no exact text-span validation, entity/event resolution or language proof.
  General split correction behavior outside protected E8 sources is unchanged.

D1-A/B/C remain unapproved; D2/D3, question selection, late-report precedence, M64
and T009 remain outside this increment. Smallest useful follow-up: authorize a few
invented live reader-only checks of this schema/prompt (no action selection or send),
then decide whether legacy migration or known-to-unknown withdrawal is needed.
No model-quality improvement or runtime readiness is claimed.

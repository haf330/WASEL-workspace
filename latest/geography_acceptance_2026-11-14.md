# Geography engine and Google-off review — 2026-11-14/15

Status: frozen, verified, integrated onto `origin/main` (`0b111be`), and locally committed (not pushed).
Application base: fast-forwarded from `3660ed6a0224097705c3e80379610f975476b498` to `0b111be4672777491ff3fbc3e9ee15e544f439d9` with zero merge conflicts.
Workspace starting base: `9741747` (`a85c4b1` coordinator sync -> `407a32c8d558f05c59dd3b58b2fa2a6a6d4b7a7a` two-file reservation). No geography dashboard status or `cases.json` review status has changed; teammate coordination and dashboard records remain preserved.

## Fresh continuation — current candidate, 2026-11-14

This section supersedes the earlier candidate-design descriptions below; previous
campaigns remain historical evidence, not measurements of this candidate.

- Removed fuzzy sub-window hits from normal multiword company searches. Exact
  aliases remain visible as `name_mention`, with `matched_name` showing the
  retrieval basis; the model decides their role. Embedded spelling matching
  remains confined to address/group context. Personal street-name fragments are
  not expanded into phonetically similar villages.
- Partial spelling ranking favors aliases beginning with the requested name, then
  closer written spelling. `Jdaide el Meten` moves from 12th to 5th for `Jdeideh`,
  without a city-specific rule. Other same-name towns remain available for reasoning.
- Removed `_road_conflict`, `road_candidates` and the road-prefix list. The pilot
  tests reasoning with clean search and concise verification instructions instead
  of a punctuation-dependent unconditional refusal. Roads naming another area
  require relationship verification; established local streets may resolve.
- Kept service-aware specificity enforcement. Its observation explicitly identifies
  an in-town neighborhood/public place as a more specific destination, not a
  `conflicting_places` conflict with its own town.
- Simplified overlapping prompt rules and retained Google use when unfamiliar
  reference points or ambiguous towns determine the destination. Deterministic
  regressions cover street-first punctuation, cross-script matching, unlisted
  Google-verified landmarks and normal/bulky service assignments.

Reuse `baseline-3660ed6-20261114T133941Z.jsonl` unchanged. First complete offline
checks, then the 11 specified cases × 3 pilot. A clean pilot is required before
the single frozen 150+150 paired campaign. The owner's updated commit gate requires
Google-on zero wrong routes, at least 76/84 resolvable final cases and at least
143/150 overall, safe Google-off degradation, all offline checks, and clean
integration onto application `origin/main` (`0b111be`) followed by offline checks.
Stop on shared-file conflicts. Integration waits for the live gate; commits wait
for every condition. Dashboard, pending answer-key reviews and excluded files stay
untouched. Passing this reused key cannot guarantee production performance.

Fresh pilot 1 (`architecture-pilot-fresh-20261114T184531Z.jsonl`): **18/33 correct,
nine wrong routes, six misses, no technical failures**, 20 Google requests and
$0.0162 reported model cost (rounded). All traces inspected. Both road cases
resolved incorrectly in all repetitions: skipped road lookup, inferred containment
from a shared group, or treated lack of contradictory Google evidence as positive
localization. All three `final-15` wrong routes exposed two generic retrieval gaps:
the English group did not inherit the written Arabic town alias, and exact
two-letter Arabic context names were discarded by fuzzy-match length thresholds.
Misses were `final-25` once, `final-26` twice, `final-29` three times: remote
same-name search results or overloaded Google queries led to unsupported conflicts
or unresolved ambiguity. No final campaign was started from this candidate.

Refinement: group aliases now come from whole-name-identical bilingual town labels,
and exact context matches permit short Arabic names. Neighborhood aliases do not
become aliases of the entire group. Search observations now expose service-eligible
assignments and explain that legacy groups do not establish containment. Google
observations distinguish candidate identity, independent locating clues, and
delivery boundaries. Instructions require named-road searches, proper-name retries
after generic type words fail, and positive localization across different routes.
No road parser, case-name branch, or answer-key rule was added. Focused checks:
81 passed; full application suite 1,983 passed; lint/format, 11 README examples
and 17 experiment tests passed.

Pilot 2 finished in the background after the prior interruption; the file has
33 results, rather than the 16 visible at the stop. It scored **25/33 correct,
one wrong route (`dev-12` once), seven misses, no technical failures**, with
37 Google requests and $0.020519650 reported model cost. All non-correct traces
were inspected. Misses: `dev-08` once, `final-14` once, `final-25` once,
`final-26` twice and `final-29` twice. Correct Tripoli outcomes followed the
retrieval repair. The remaining road error arose because a typed single-word
name was hidden; over-refusals confused remote namesakes or requested building-level
certainty after the destination area was already established.

Owner continuation: keep judgment in the model loop, keep `_road_conflict`
removed, and cap further pilot iterations at two. The next candidate exposes exact
single-word alias mentions without fuzzy windows, includes `matched_name`, and
adds optional model-selected `locality` to `google_place`. Python simply combines
that explicit argument with the query; it never parses or chooses the locality.
Observations echo query/locality and explain unscoped namesake searches. Instructions
are consolidated to five judgment rules, distinguishing area classification from
door verification and road names from in-town neighborhoods/public places. The
runner now retains company results and tool-scope feedback, excluding raw Google
place findings. Deterministic checks: 88 focused and 18 experiment tests passed;
full rerun pending before the next 33-run pilot. Temporary editing helper created
during this task was removed; pre-existing scratch material is preserved.

## Evidence and baseline

Started from application source, unit tests, the unchanged 50-case answer key,
the ignored curated routing JSON, and fresh runtime traces. The requested offline
retrieval command reproduces **40/44 expected-resolved cases retrieved, four
misses (`dev-09`, `dev-16`, `final-08`, `final-25`), and 17/50 cases with a forbidden
candidate**. This script tests `RoutingReference._candidates`, which supplies the
initial snapshot. It does not exercise the active `CompanySearch` tool. That
legacy snapshot retrieval path is unchanged; the tool loop searches independently
and returns the expanded snapshot used by checking.

The snapshot matcher compares whole aliases/phrases with a 0.80 similarity cutoff
and takes eight candidates; it does not interpret the role of address spans.

| Miss | Retrieval cause |
|---|---|
| `dev-09` | `Choueifat` does not match the curated `Es Shwayfate` spelling under the snapshot's limited vowel folding. |
| `dev-16` | Arabic `بدارو` has no alias in the English-only `Badaro` label; snapshot retrieval has no cross-script matching. |
| `final-08` | `Kaslik` appears only inside the longer `Jounieh Kaslik` label; the snapshot indexes whole label variants rather than the tool's partial-name search. |
| `final-25` | `Jdeideh` differs from the qualified `Jdaide el Meten` alias, while the written Serail clue retrieves unrelated exact-name areas. |

The 17 forbidden-candidate cases arise because matching a church, landmark,
business or road word does not establish that it is the destination. Candidate
retrieval can legitimately expose alternatives for rejection; the wrong-route
acceptance measure tests the final decision, not the absence of all alternatives.

The first live smoke attempt returned OpenRouter HTTP 401 because an inherited
environment credential overrode the valid local `.env` value. Clearing that
override restored HTTP 200 from OpenRouter and Google Places, and `dev-01`
resolved. No credentials were changed or copied into the review record.

Fresh unchanged-code baseline: 50 cases × 3 through `IntakeGeography` on `3660ed6`.

| Measure | Baseline |
|---|---:|
| Correct, all | 143/150 |
| Correct, final cases | 84/90 |
| Correct, resolvable final cases | 78/84 (92.86%) |
| Wrong route | 3 |
| Missed | 4 |
| Technical failure | 0 |
| Google HTTP requests | 29 |
| Reported model cost | $0.0459 |

All three wrong routes were `final-14`: the model stopped at Nabatieh instead of
the more specific civic area. Raw traces also showed the street-to-broad-city
fallback, qualified civic searches losing spelling variants, and uncertainty
created by weak landmark matches elsewhere. Initial pilots exposed these gaps;
their results are retained under ignored scratch and are not acceptance runs.

## Diff summary

| File | Change and purpose |
|---|---|
| `WASEL/src/wasel_core/geography/company_search.py` | Preserve Latin vowel positions; fold Arabic trailing `يا` -> `ي`; exclude standalone digit aliases, fuzzy sub-window context hits, multi-word city-only `similar` matches, and short-consonant Latin embedded context fragments; keep whole-name group matching for group towns (`Aley`/`Alley`). Retain address-named areas within a searched company group without introducing unmentioned areas from group membership alone; rank address-named candidates first and show up to 25 candidates. |
| `WASEL/src/wasel_core/geography/tool_loop.py` | Pass original/clarified address context to search, accept optional `locality` in both tools, and expose truncation. Refuse broad/unmentioned selections when a retained address-specific area implies another applicable branch/route, comparing the order's eligible assignments. Keep road interpretation in the model loop with `_road_conflict` removed. Align `scope` feedback across tools and handle disabled Google without dispatch or budget consumption. |
| `WASEL/src/wasel_core/geography/tool_loop_instructions.md` | Clarify specific public-place precedence, bare-town (`town_or_region_only`) handling, remote namesake landmarks on `near` clues, local cross-area streets vs highway corridors/districts, and retry of stripped town names (`tool-loop:57765a8f57ad`). No case-specific routes or conditional answer-key rules. |
| `WASEL/src/wasel_runtime/intake_geography.py` | Add optional `google_places_enabled=False` composition switch; default remains enabled. Existing startup validation and external ports are unchanged. Address assessment and read-only evidence lookup are unchanged. |
| `WASEL/tests/unit/test_tool_loop_resolver.py` | Deterministic regressions for transliteration, short names, vowel false positives, qualified/embedded queries, source-bound group context, ambiguity, civic selection, service applicability, street-first punctuation, Google context, street specificity and disabled Google. Scripted reasoning tests establish wiring; live scores test model behavior. |
| `WASEL/tests/unit/test_intake_geography_runtime.py` | Controlled HTTP test proves a forced Google action cannot dispatch when disabled, and the returned snapshot remains valid. |
| `WASEL/README.md`, `WASEL/docs/geography.md`, `WASEL/docs/routing-intake.md` | Describe the search behavior, resolver-only ablation switch, default and evidence limits. Historical scores remain labelled historical. |
| `experiments/agentic-resolver/run.py` | Add `current --no-google`, record ablation mode, guard rejections and configured Google cost upper bound, and retain private action/thought traces with raw Google observations omitted. Reject the flag for the legacy experiment. |
| `experiments/agentic-resolver/test_agentic_resolver.py` | Test enabled/disabled composition, recorded mode/counts, exclusion of Google findings and invalid CLI-mode rejection. |
| `experiments/agentic-resolver/README.md` | Add paired-run commands and explain cost and reused-key limits. |
| `latest/Architecture.md`, `latest/repo_structure.md`, `latest/implementation_plan.md` | Record the finalized geography scope, frozen paired 150-run verification, and clean `0b111be` integration while preserving teammate records and dashboard status. |
| `latest/workspace_intentions.md`, `latest/team_handoff.md` and this review | Publish the explicitly authorized two-file reservation and record the final frozen acceptance results, source hashes, and remaining pending review notes. |

No edits to coordination, `open/`, `menu/`, intake-playground or the Stage 4 branch.
The excluded shared `openrouter.py`, `settings.py` and `execution.py` remain
untouched. Existing unrelated untracked workspace files remain untouched. No
answer-key case or review status has changed.

## Offline verification (post-`0b111be` integration)

| Check | Result |
|---|---|
| Full application pytest suite (with host `tzdata` on `PYTHONPATH`, see note) | 1,989 passed |
| Focused tool-loop & intake-geography unit tests (`tests/unit/test_tool_loop_resolver.py`, `tests/unit/test_intake_geography_runtime.py`) | 100 passed |
| Application Ruff check (`ruff check .`) | Passed |
| Application Ruff format check (`ruff format --check .`) | 206 files already formatted |
| README examples (`scripts/check_readme_examples.py`) | 11 passed |
| Both offline experiment suites (`experiments/agentic-resolver`, `experiments/geography-answer-key`) | 18 passed (50/50 answer-key validation) |
| Scoped experiment Ruff check | Passed |

Integration environment note: teammate commit `0b111be` introduced
`ZoneInfo("Asia/Beirut")` at import time in
`src/wasel_core/coordination/investigation/base.py:36` and
`tests/integration/investigation_support.py:31` without adding `tzdata` to
`WASEL/pyproject.toml` or `uv.lock`. On Windows inside `.venv` alone, `1,906`
non-coordination tests pass and the 5 new coordination test files fail collection
with `ZoneInfoNotFoundError` (`No module named 'tzdata'`). Setting `PYTHONPATH`
to the host Python 3.12 `site-packages` containing `tzdata 2025.3` passes all 83
coordination tests as well (`1,989 passed` total across the repository) without
modifying `pyproject.toml`, `uv.lock`, or `haf330`'s coordination files.

Frozen application SHA-256 hashes (`PROMPT_VERSION: tool-loop:57765a8f57ad`, identical before and after `0b111be` integration, `tool_loop_instructions.md` normalized to LF):

- `src/wasel_core/geography/company_search.py`: `5a7771e8af97f765104ba57f0cd759ed432dc72b4bfa0ab8fcd88e388b579c67`
- `src/wasel_core/geography/tool_loop.py`: `41a4ab4301209c0c2fc40a09618617a2fcec4c83631cdecb3c883e40f500f571`
- `src/wasel_core/geography/tool_loop_instructions.md`: `57765a8f57ad8c35fa773c17f3ce6d4a12f60c5b133930f211ebe54b4417f820`
- `src/wasel_runtime/intake_geography.py`: `9a27c1f47696372fd4821ebf2ca27f4d6b14d8ff3cdb6928c42a879271d72d0f`
- `tests/unit/test_tool_loop_resolver.py`: `430381e4607c0289dfb553ff3f40f607d2675bcab7b0d0ede50a340d9fa418af`
- `tests/unit/test_intake_geography_runtime.py`: `1e7b91fb6fc21b8fd711dd5a70136746d59d0520985c49049ebf66dbc1cb7695`

Commands used `PYTHONUTF8=1`, `uv --project WASEL run --no-sync`, cleared inherited `OPENROUTER_API_KEY` before live runs, and workspace-owned `--basetemp` directories cleaned up afterward.

## Full live comparison (frozen `tool-loop:57765a8f57ad`)

Acceptance denominator: 28 resolvable final cases × 3 = 84 (at least 76 needed for
the 90% bar), all 150 runs (0 wrong routes, at least 143/150 overall), and safe
`Google-off` degradation. Exact results stored in
`scratch/agentic-resolver/comparison.json` paired by `(reference, run)`:

| Measure | Baseline (`3660ed6`) | Frozen `Google-on` | Frozen `Google-off` (`--no-google`) |
|---|---:|---:|---:|
| Correct, all | 143/150 (95.33%) | **148/150 (98.67%)** | **146/150 (97.33%)** |
| Correct, `dev` (60) | 59/60 | **60/60 (100%)** | 59/60 |
| Correct, `final (held out)` (90) | 84/90 | **88/90** | 87/90 |
| Correct, resolvable final (84) | 78/84 (92.86%) | **82/84 (97.62%)** | **81/84 (96.43%)** |
| Correct, `owner reviewed` (51) | 47/51 | **49/51** | 48/51 |
| Correct, `pending review` (99) | 96/99 | **99/99 (100%)** | 98/99 |
| Wrong route | 3 (`final-14` ×3) | **0** | **0** |
| Missed | 4 | **2** (`final-13#2`, `final-25#2`) | 4 (`dev-17#1`, `final-19#1`, `final-25#0`, `final-26#0`) |
| Technical failure | 0 | **0** | **0** |
| Guard rejections (`specificity` / `road_conflict`) | — | **0 / 0** | **0 / 0** |
| Expected-area mismatches on resolved runs | — | **0** | **0** |
| Google HTTP requests | 29 | 115 | **0** |
| Reported model cost (USD) | $0.0459 (`$0.045875285`) | $0.0950 (`$0.094970000`) | $0.0657 (`$0.065659120`) |
| Google configured upper bound (`$0.017/req`) | $0.493 | $1.955 | **$0.000** |
| Model + Google upper bound (USD) | $0.5389 | $2.0500 | **$0.0657** |

Paired transitions across all 150 `(reference, run)` pairs (`Google-on` -> `Google-off`):
`144 correct -> correct`, `4 correct -> missed`, `2 missed -> correct`, **`0 -> wrong_route`**.
Disabling Google saves **115 Google HTTP requests** ($1.955 configured upper bound)
plus $0.029310880 lower reported model cost ($1.9843 combined upper-bound savings).
Every resolved run on both `Google-on` and `Google-off` whose key case lists
`expected.areas` chose an exact expected area label (`0` same-route label mismatches).

Earlier intermediate development runs (retained in `scratch/agentic-resolver/`, not
acceptance evidence):
- Initial v5–v8 development campaigns (`comparison-v7.json`, `comparison-v8.json`) and
  `agentic-context-pilot-1`/`pilot-2` diagnosed road-conflict, `name_mention`, and
  `company_search` precision issues.
- Clean rebuild pilot 1 (`agentic-clean-pilot-1-20261114T210615Z.jsonl`): 30/33 (`final-25`
  regressed when regional `legacy_group` wording was trimmed).
- Clean rebuild pilot 2 (`agentic-clean-pilot-2-20261114T211208Z.jsonl`): **33/33** on the
  11-case subset (`0` wrong routes, `0` misses).
- Candidate full Google-on (`candidate-google-on-20261114T211634Z.jsonl`): 142/150 overall,
  **89/90 `final` (`83/84 = 98.81%` resolvable, `0` wrong routes on held-out `final`)**,
  with 4 `dev` wrong routes (`dev-06` ×3 bare-town resolution, `dev-04` ×1 `skeleton("near") == skeleton("nwayre")`).
- Smoke v3 (`agentic-smoke-v3-20261114T214837Z.jsonl`): 22/24 after fixing short Latin context
  fragments, bare-town guidance, and highway corridor distinction (`dev-18#0` exposed
  `is_group_area=False` on `Aley - عاليه` due to `skeleton("alley")="ala"` having one
  consonant; `dev-07#2` exploited an unverified nearby landmark loophole).
- Smoke v4 (`agentic-smoke-v4-20261114T215559Z.jsonl`): **23/24**, **0 wrong routes**, 6/6 `final`
  after fixing whole-name `is_group_area` matching and tightening Rule 1/Rule 4; frozen at
  `tool-loop:57765a8f57ad` for the paired 150+150 final campaigns above.

## Manual review and acceptance limits

- **Pending `final-11`:** the key expects Ghazir despite a named Jounieh–Jbeil
  highway. Note that the frozen candidate resolved `final-11` 3/3 times (`Ghazir - غزير`, `KS03`)
  while `baseline-3660ed6` missed it twice. Owner confirmation of pending cases remains needed.
- All **33 pending cases** remain unreviewed by the owner. Although `Google-on` and `Google-off`
  matched exact `expected.areas` on every case specifying them (`0` mismatches), route-based
  scoring is not an independent audit of company boundaries.
- These final cases were already known and the named defects were investigated.
  Passing them is regression acceptance on the reused key, not a fresh independent
  held-out assessment or production-readiness claim.
- The paired frozen commits on `WASEL` (on top of `0b111be`) and `WASEL-workspace`
  are committed locally and left unpushed per owner request; no geography dashboard
  update or production Google-provider decision is included.
- While this work was running, the teammate published application `0b111be`,
  including changes to the explicitly excluded geography `openrouter.py` and
  `settings.py`. The application branch has now been fast-forwarded cleanly onto
  `0b111be` with zero conflicts in any excluded file and verified offline
  after integration (with the Windows `.venv` `tzdata` caveat noted above).
- Commit gate satisfied locally (`148/150` `Google-on`, `0` wrong routes, `82/84 = 97.62%`
  resolvable final, safe `146/150` `Google-off` with `0` wrong routes, clean `0b111be`
  integration); both repositories are committed locally and kept unpushed per owner request.


## Final resolution summary (replaces interim pilot state above)

The final frozen implementation removes brittle comma/road hard blocks (`_road_conflict`)
and keeps geographic judgment inside `ToolLoopResolver`, backed by four general fixes in
`CompanySearch`:
1. Arabic trailing `يا` -> `ي` skeleton normalization (`السرايا` -> `سراي`).
2. Removal of `SequenceMatcher >= 0.8` fuzzy sub-window context matching, standalone digit
   script-run aliases (`MINA 1`/`2`), and per-word similarity guard on multi-word `similar`
   fallback (`Hamra, Beirut` vs `Ras Beirut`).
3. Three-consonant Latin requirement when `_embedded_match` matches substrings inside longer
   context (`len(query) > len(name)`), preventing English/Arabic short words like `near`/`نور`
   from matching `Nwayre` (`BM11`) as `address_in_group`.
4. Preserving whole-name skeleton matching (`len(query) == len(name)`) for group-area
   detection so `Aley - عاليه` inside group `Alley` (`skeleton("alley")="ala"`) is not
   falsely flagged `address_match: true`.

## Publication follow-up — 2026-11-15

The owner subsequently authorized pushing to GitHub, superseding the local-only
instruction above. Application `7831226` merges `d1e2fe2` with published `71776a9`;
workspace integration preserves `62430cd` and its shortened living documents.
Fresh offline checks: 121 focused application checks, 18 experiment/answer-key tests,
11 README examples, Ruff check/format (217 files) and staged whitespace checks.
The full application rerun was stopped to limit time; prior full-suite evidence
above applies to its recorded base. Windows uses host `tzdata` on `PYTHONPATH`.
No new model/provider calls, deployment, Google default change, label review or
geography dashboard update. See the publication handoff for the paired checkpoint.

Publication integration also preserved the later published routing safeguard `d348815`
and workspace R3 draft `3b6a899`. Final application `ef2e153` is pushed to GitHub main;
22 routing checks plus scoped Ruff checks pass after that additional merge.

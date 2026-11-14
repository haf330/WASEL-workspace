# Tool-loop geographic resolver (experiment)

Built 2026-10-31 to test whether a resolver that works like a person matching
addresses by hand beats the current product resolver. Now the product resolver
(see the product runtime check below); this folder keeps the experiment. It is measured against [the geography answer key](../geography-answer-key/README.md).

## How it works

The model (GPT-6 Luna, same endpoint as the product) works in a short loop of at most
10 steps, one JSON action per step:

- `search_company(query)` — `company_search.py` searches every company area label in
  both scripts. It ignores Arabic/Latin articles and common Lebanese spelling
  differences (ie/iye/ieh, ou/u, sh/ch, 7/3/2 in Latin-letter Arabic), then falls back
  to close spellings. The model can search as often as it likes, with its own
  spelling guesses, like trying "Dekou" after "Dekweneh" fails.
- `google_place(query)` — Google Places text search limited to Lebanon, returning
  each place's address and the neighbourhood/town/district names Google assigns.
  At most 3 per address. Google locates landmarks; it is not proof of the door.
- `finish` — code accepts only an area that a company search returned and takes the
  route from the company list. Anything else is refused and the model may continue.

If the model writes several actions at once, only the first is used; later ones
guess at results it has not seen. `instructions.md` holds the owner-confirmed rules
(most specific detail wins, town-only or no locality is unresolved, landmarks and
brands are not localities, street names pointing to another route are conflicting,
districts are context). It is deliberately free of per-address hints.

## Files

- `company_search.py`, `loop.py`, `instructions.md` — the resolver.
- `run.py` — runs `loop` or `current` (the product resolver via its integrated
  runtime) on answer-key addresses; paid live calls. Writes JSONL to ignored
  `scratch/agentic-resolver/`. Separate in-memory usage allowance as a safety stop;
  the shared geographic ledger is untouched.
- `score.py` — scores runs: correct (route matches an acceptable answer, or
  unresolved when acceptable), wrong route, missed (unresolved when it should
  resolve) and failed (technical).
- `test_agentic_resolver.py` — offline checks with synthetic areas and a scripted model.

## Tuning record

Instructions were tuned only on the 20 development addresses; the 30 final
addresses were not looked at until the frozen run. Development rounds (one or two
runs each): v2 13/20 (throttling failures, over-caution, missed conflicts); v3 19/20
after rules for searching the written town and accepting town + landmark; v4 35/40
after the district rule, with a conflict regression; v5 39/40 after listing the only
reasons for unresolved and making the street-name search explicit. The SHA-256 of the
frozen instructions is saved beside the run outputs.

## Results — 2026-10-31

Both systems, same GPT-6 Luna endpoint, all 50 answer-key cases, three runs each
(application `5fda126`, frozen instructions). Reported model cost is the provider's
reported charge, not an invoice; Google counts are requests.

| | Tool loop | Current resolver |
|---|---:|---:|
| Correct, all 150 runs | **138 (92%)** | 24 (16%) |
| Correct, held-out final 90 runs | **79 (88%)** | 15 (17%) |
| Wrong route | 3 | 5 |
| Unresolved when it should resolve | 9 | 58 |
| Technical failure | 0 | 63 |
| Reported model cost | $0.04 | $0.18 |
| Google requests | 32 | 227 |

All 63 current-resolver failures are its own `invalid_model_output` rejection, not
the provider. Its first campaign was invalid (149/150 provider throttling: it retries
once without waiting); the reported run is a rerun one address at a time, retrying
only throttled addresses after a pause (4 needed one retry).

Tool-loop errors: final-14 wrong in all runs (chose Nabatieh city GZ03; never
searched the Serail, which the owner chose, GZ02); final-26 unresolved in all runs
(Google said Beirut, the model searched "Beirut" instead of "Mar Elias"); five
other cases missed once each from over-caution. Not tuned on these held-out cases.

Caveats: one model and one answer key drafted by Claude and only partly owner-reviewed
(33 cases pending). The current resolver was built and tuned under different rules
and an earlier model; its unresolved-with-partial answers count as misses when the
key expects a route. Google's own contribution is not isolated: a run with Google
disabled would measure it.

Product runtime check, 2026-11-01: the loop moved into `wasel_core.geography.tool_loop`
and wired into `IntakeGeography` (reason codes and clarified address added to the
instructions), 50 cases × 3 through `run.py current --parallel`: 138/150 correct
(held-out final 81/90), 4 wrong route (final-14 ×3, final-15 ×1), 7 missed, 1 failed
(provider throttling after the runner's retries), reported model cost $0.06, 32 Google
requests. 43 runs hit provider throttling and needed the runner's paused retry; the
model adapter now pauses 2 s and 6 s between its own retries (added after this run
started, so not measured here).

Deferred by owner: a run with Google disabled, to measure what Google adds.

## Google-off comparison — 2026-11-14

`current --no-google` disables the product loop's Google Places tool while keeping
the same `IntakeGeography` composition, model, limits, reference and startup
validation. Google remains enabled by default. The legacy `loop` experiment rejects
this flag. Pair runs by case reference and repetition ID, with distinct labels:

```powershell
$env:PYTHONUTF8=1
# Clear an inherited override so the existing .env loader can use the local key.
Remove-Item Env:OPENROUTER_API_KEY -ErrorAction SilentlyContinue
uv --project WASEL run --no-sync python experiments/agentic-resolver/run.py current --cases all --runs 3 --parallel --label google-on
uv --project WASEL run --no-sync python experiments/agentic-resolver/run.py current --cases all --runs 3 --parallel --no-google --label google-off
```

Each record includes `google_enabled`, actual Google HTTP request count, the
configured request cost upper bound, and reported model cost. Their product is a
Google cost upper bound, not an invoice or measured Google billing. Saved traces
contain model actions, locality arguments, company matches and tool-scope feedback,
with raw Google place findings omitted; thoughts
can summarize evidence and remain local. Outputs remain under
ignored `scratch/agentic-resolver/`. Pending answer-key reviews remain unchanged;
this comparison does not make the reused final cases a fresh independent holdout.

Current candidate (`tool-loop:57765a8f57ad` over `0b111be`): exact name mentions in a
typed query stay visible as such (`name_mention`), while fuzzy sub-window hits,
standalone digits, and short-consonant Latin context fragments are excluded and
whole-name group aliases recognize group towns. The model interprets road names and
remote namesakes using company context and Google without a comma parser or `_road_conflict`
hard block. `google_place` accepts a separate model-selected locality; `search_company`
compares clue and `locality` separately when provided, and Google observations also
show independent service-aware company matches.

Frozen paired 150-run comparison (retained in `scratch/agentic-resolver/comparison.json`,
reusing the preserved `3660ed6` baseline at 143/150 overall, 78/84 = 92.86% held-out
resolvable, 3 wrong routes, 4 misses, 29 Google requests, `$0.0459` reported model
cost):

- **Google enabled** (`final-google-on-20261114T220014Z.jsonl`): **148/150 overall**
  (`dev` 60/60, held-out `final` 88/90, held-out resolvable **82/84 = 97.62%**),
  **0 wrong routes**, 2 misses, 0 technical failures, 115 Google requests
  (`$1.955` Google configured upper bound), `$0.0950` reported model cost.
- **Google disabled** (`final-google-off-20261114T222521Z.jsonl`): **146/150 overall**
  (`dev` 59/60, held-out `final` 87/90, held-out resolvable **81/84 = 96.43%**),
  **0 wrong routes**, 4 misses, 0 technical failures, 0 Google requests, `$0.0657`
  reported model cost (saving 115 Google requests / `$1.955` configured upper bound).

See [the current acceptance record](../../latest/geography_acceptance_2026-11-14.md)
for measured results, source freezes, integration notes, and acceptance limits.

## Commands

From the workspace root:

```sh
uv run --project WASEL python experiments/agentic-resolver/run.py loop --cases all --runs 3
uv run --project WASEL python experiments/agentic-resolver/run.py current --cases all --runs 3
python3 experiments/agentic-resolver/score.py scratch/agentic-resolver/<file>.jsonl
cd experiments/agentic-resolver && uv run --project ../../WASEL python -m pytest -q test_agentic_resolver.py
```

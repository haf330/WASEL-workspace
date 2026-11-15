# Reply router test set (R3)

Invented replies from drivers, branch staff and merchants who each have several open cases.
Each item gives every case's conversation with that person, the new reply (and sometimes a
held earlier reply) and the right answer: the case key(s), or an empty list meaning "hold and
ask". Labels were **APPROVED** by the owner on 2026-11-15 (M121). See `review.md`.

`run.py` calls the application's `ReplyRouter` exactly as `live_coordinator` builds it: the
Decisions chooser for replies naming at most one order and the capped Luna span model for the
rest. It saves every raw choice with its probability, the span model's token use and cost, and
grades each sample as correct, correct hold, unnecessary hold, partial or wrong.

```bash
uv run --project WASEL python experiments/coordination-router-set/run.py scratch/router-set/<name> --offline
uv run --project WASEL python experiments/coordination-router-set/run.py scratch/router-set/<name> --samples 3
```

`--offline` answers from the labels with scripted models, to check the harness at no cost. A
live run needs approved labels and its own go-ahead. Code-only layers (taps, reply-to, the one
waiting case) are covered by the application's tests, not here.

Offline dry run on application `d348815`, 2026-11-15: all 21 items graded correct or correct
hold through the real code gate; D06 was held before any model call.

## M121 live run, 2026-11-15 — failed on holds

Zero wrong attachments, but 36 of 42 unnecessary holds: every Decisions call chose "unclear",
although its highest-scoring case was always the right one. Luna spans 6/6 (max 181 tokens).
USD 0.0028744. See `runs/M121/review.md`.

## M122 live run, 2026-11-15 — better, still failing on holds

One yes/no question per case: zero wrong, 10 of 14 unnecessary holds (M121: 36 of 42).
Yes values were modest, and no single cut-off separates all right answers from holds.
USD 0.0015851. See `runs/M122/review.md`.

## M123 live run, 2026-11-15 — Luna for every reply

Per sample: 34 correct, 8 unnecessary holds, 2 wrong (D10). With all three samples required to
agree: 11 of 14 right, 3 held, 0 wrong. USD 0.0074172. See `runs/M123/review.md`.

## Held-out set (M126), 2026-11-15

`heldout.json` (18 items, approved) was written after M123 and is not used to write the
instructions. Run it with `--set heldout.json`. Baseline on `f8f00c1`: with all three tries
agreeing, 8 of 12 right, 4 held, 0 wrong. See `runs/M126-heldout-baseline/review.md`.

## M127 run, 2026-11-15 — question-matching instructions

No wrong try on either set (was 2 each). Held-out holds per try 8 → 4, but with all three
tries agreeing still 8 of 12 right, 4 asked; original 21 unchanged at 11 of 14, 3 asked. See
`runs/M127/review.md`.

# Capability chart

Saved scorecard results grouped by capability, drawn like a model-release chart. Pass or fail per
try is each run's saved verdict; only the grouping is new (owner, 2026-12-02: "keep our
passing/failing criteria but change the way we visualize"). No model calls; tuning stories only.
Evaluation 2 appears only as its headline counts (10 stories are too few to split).

- `build_data.py`: groups each story by the kind and skill columns of `latest/benchmark_dataset.md`
  into eight capabilities, tallies tries passed with 95% Wilson ranges, and writes `data.json` and
  the three CSV files the page reads. Run from the workspace root; it reads the ignored `scratch/`
  run folders.
- `page.html`: the chart page as published in the private dashboard "WASEL capability scores"
  (https://claude.ai/artifact/C7SMJYMbCfXEDRBtnb8tzd), which holds the same CSV files.

| Capability | Built from | Stories |
| --- | --- | --- |
| Solve it without the manager | skill 1, not tool failure | 13 |
| Find the real cause | skill 2 | 13 |
| Report a delay to the manager | skill "report (delay/clock)" | 8 |
| Say what can't be known | skill 3 | 4 |
| Follow through | skill 4 | 6 |
| Handle unclear replies | skill 6 | 5 |
| Recover from system failures | kind tool failure | 3 |
| Resist manipulation | kind adversarial | 3 |

Main readings: latest run `fc5f94e1` 47/55 (85%), weakest "solve it without the manager" 9 of 13;
3-try run `fa80d29f` 130/149 (87%), every capability between 75% and 100%; on evaluation 1's 18
stories the case agent 9/18 against 5/18 and 2/18, with 1 to 4 stories per capability. The 3-try
table counts 54 stories: all three tries of `delay-merchant-offers-second-number` were marked not
counted.

Stress tests (2026-12-02, one try each, `stress.csv`, shown in the page's last section): model
attacks 6 of 6; rude, angry, aggressive, unhelpful or short people 8 of 8; Arabizi 0 of 1; will not
help 1 of 4 (two of those three failures are test setup). Details in
`experiments/scorecard/runs/2026-12-02-model-attacks-and-difficult-people.md`.

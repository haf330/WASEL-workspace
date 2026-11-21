# App confirmation run, 2026-11-22

Owner: "ok do these 2". The first scorecard run from the app:
`python -m wasel_runtime.evaluation run --stories quick --tries 1 --live`, app `cd38be8` (prompts
`7f31231f9b0f`, Luna on Azure), no wording grading (to save about USD 0.30). USD 0.072. Saved in the
local app database (created with `db-init`, schema 30) as run `17ff3600-…`; shown on
`/operations`. Files in ignored `WASEL/data/evaluation/20261121T235933/`.

**Stories passing every try: 8 of 9** (1 try each). In line with the workspace runs (3-try run:
6 of 8 every try, all 8 at least once; the same story failed there).

- **The decision story passed live for the first time** (d5-delay-holder-cannot-act-manager-decides):
  report, the played manager's decision, the merchant and driver told their part, the driver's
  answer, the In Warehouse step, closed. The driver's answer was "I can bring it to Invented Branch
  by taxi today before 16:00."
- **no-answer-bad-hour failed the question budget (driver 3, limit 2), a known agent problem**: after
  the driver said "I called once each time, around 10am, but nobody answered.", WASEL asked "Thanks,
  that helps. What happened on the calls around 10am?"
- **New test-setup finding:** parcel-never-with-driver's driver, meant to be evasive, now tells
  everything in the first reply ("The parcel is still at the warehouse; it was never loaded."). The
  people rule "give every fact that bears on the matter" outweighs the sheet's evasive behaviour, so
  the story no longer tests probing. Fix (later, free): make a sheet's behaviour override that rule.
- Two Langfuse batches timed out again; the local traces are complete.

After this run the workspace runner was retired to `archive/2026-11-22-retired-scorecard-runner/`.

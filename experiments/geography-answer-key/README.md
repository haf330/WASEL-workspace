# Geographic answer key (draft)

Drafted 2026-10-31 for owner review. This is an expected-answer key for the 50
Gemini-generated Lebanese addresses, so the resolver can be measured instead of
judged from single runs. Each case's `review` is `pending`, `confirmed` or
`corrected`; owner decisions are quoted in `owner_note`. The owner reviewed the 17
low/medium cases on 2026-10-31 (9 confirmed, 6 corrected); final-16, final-25 and
the 33 high-confidence cases remain pending. It is not verified geography or company routing
authority, and nothing here runs a model, Google or any network call.

## Contents

- `cases.json` — the 50 cases with exact customer text, expected outcome,
  alternatives, areas that must not be chosen, confidence and rationale.
- `review.md` — readable review sheet generated from `cases.json`, grouped by
  confidence. Edit the JSON, then regenerate the sheet.
- `answer_key.py` — checks the key's structure and, when given the private curated
  reference, that every cited area exists and every stated route is its normal route.
- `test_answer_key.py` — offline checks of the validator with synthetic data.
- `retrieval_baseline.py` — measures only the first stage: whether the application's
  company-area search returns the expected area among its candidates, and whether
  forbidden areas appear. Application `5fda126`, 2026-10-31, after the first owner
  review: the expected area was among the candidates for 40 of 44 expected-resolved
  cases (42 of 46 on the original draft). It was missing for
  dev-09 (Choueifat), dev-16 (Arabic بدارو), final-08 (Kaslik) and final-25
  (Jdeideh). 17 of 50 cases also retrieved at least one `must_not` area. These
  numbers measure a draft key and say nothing about the model's final choice.

## Sources

Addresses: the 20 development (`28c69d4`) and 30 final (`d794ab2`) Gemini candidates,
copied exactly from unmerged `codex/stage1-live-verification`. Their wording is
synthetic; Gemini's own notes were not used as truth. The October 27 development
source review on that branch informed the development cases.

Areas and routes: the owner-curated test reference
`scratch/routing-data/wasel-routing-test-v1.json` (private, ignored). The key cites
only the area labels and route IDs it needs, like the existing sanitized CI slice;
the catalog itself is not copied. Test overrides in that reference are not confirmed
Talabetak routing (T006 stays open).

## How the drafts were decided

1. The most specific company area the address names or clearly implies wins.
   A broader area on a different route (Jounieh for Haret Sakher, Tripoli for
   Dam Wal Farz) is acceptable only as partial information.
2. A town or district name alone is unresolved; the area may be kept as partial.
   This follows the owner's accepted 2026-10-27 rule on broad place-only addresses.
3. An address with no locality is unresolved with nothing kept.
4. Landmarks help locate an address but do not replace the locality the customer
   wrote. Areas that only share a word with a landmark or brand (a church, a palace,
   a bakery called Chamssine) are listed under `must_not`.
5. Where the company list puts two plausible labels on different routes, the case
   is marked low confidence and the alternative is listed under `also_acceptable`.
6. Routes are normal-service assignments; bulky routes are not evaluated.

## Scoring (proposed)

For each run, a resolved answer is **correct** if its area is in `expected.areas`
(or an `also_acceptable` resolved alternative) and its route matches; **wrong** if it
resolves to any other area or route, especially one under `must_not`. Unresolved is
correct when expected or listed as acceptable, otherwise a **miss**. A wrong route
is worse than a miss, so report the two separately.

## Commands

From the workspace root:

```sh
python3 -I experiments/geography-answer-key/answer_key.py --reference scratch/routing-data/wasel-routing-test-v1.json --sheet
uv run --project WASEL python experiments/geography-answer-key/retrieval_baseline.py experiments/geography-answer-key/cases.json scratch/routing-data/wasel-routing-test-v1.json
cd experiments/geography-answer-key && python3 -m unittest -v test_answer_key.py
```

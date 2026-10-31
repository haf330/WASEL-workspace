# Company-first clue experiment

This is an offline decision sketch, not a resolver or a validated company rule.
`prototype.py` accepts pre-classified synthetic clues and area records. A unique
exact specific-area match can yield a candidate when old-city context agrees; a fuzzy
spelling can corroborate a separate exact clue but cannot choose a record on its own.
The cutoff and simplistic context logic are experimental. Route names are outputs,
not independently validated company coverage. Unknown/conflicting clues and duplicate
candidates go to a placeholder `google` action; no Google call is implemented.

```sh
python -m pytest -q experiments/company-first
```

`live_clues.py` makes three paid model requests using synthetic input and a separate
in-memory allowance; it leaves WASEL's shared ledger unchanged. The live prompt is a
small experimental prompt, not the complete production resolver prompt. It prints
model clues and the sketch's outcome. Do not commit raw provider outputs or credentials.

The sketch's broad-only fallback is deliberately conservative and is not a company
policy: an address with only a valid outside-Beirut town can be sufficient under the
accepted product direction. Correctness depends on identifying that case and on model
clue labels; a model may call an old city a specific area or a governorate broad
context. A larger, validated geographic reference and actual fallback implementation
are needed before any product use.

## Cross-field comparison

`cross_field.py` compares every non-`other` clue with the company area, old-city and
route fields. Labels do not choose the field, although `specific_area` remains a
fallback hint for an otherwise unmatched clue and `other` is filtered. Area matches
can be disambiguated by a unique matching old-city context only when they match the
same area clue. Route/old-city matches alone do not select an area. A unique exact
area match can be a candidate even when the model calls it broad. This is an
experimental ranking rule, not verified geography, company coverage, service/weight
selection, or a production resolver. The fuzzy cutoff and model labels need broader
assessment, including floor filtering and distinct area conflicts. Google remains a
placeholder. `live_clues.py` reports both sketches using three paid model calls.

## Google fallback probe

`google_fallback.py --case typo` and `--case district` use the private partial test
reference plus paid Google Places Text Search and model calls. Calls use separate
experimental accounting, not the unchanged WASEL ledger. These synthetic examples are
not customer data. Returned place names/addresses are matched as search clues, not
company identity or destination proof. The script permits up to one format correction
and bounded model-requested follow-ups, but the exercised runs did not reach a valid
follow-up. The `google` decision is a prototype, not the live resolver. Inspect all
outputs carefully; Google place names can describe businesses rather than areas and the
simple exact matching can confuse broad context with a specific geographic clue. Do not
commit provider output or credentials.

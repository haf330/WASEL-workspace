# Geographic spelling candidate experiment

This isolated experiment asks a real model for exact address excerpts and unverified
search variants. It compares original excerpts and suggestions with the area,
old-city and route-name fields of the partial local company test reference. Fuzzy
matching uses a provisional similarity cutoff; every result is a candidate, not a
resolution. Each match records whether it came from original or model-suggested text
and whether it was exact or fuzzy. The input address remains unchanged.

The model may label a location as `other`; the probe retains such excerpts for local
matching unless the existing floor-detail pattern identifies them as floor information.
That pattern is not comprehensive, and this does not authorize transmitting other
personal or non-geographic text to external services. Search-result ranking, complete
coverage, Google fallback, model assessment and company assignment are not implemented.

```sh
python -m pytest -q experiments/spelling-candidates
python experiments/spelling-candidates/probe.py
```

The second command makes three paid synthetic model requests with a separate in-memory
allowance; it does not use or change the WASEL ledger. It needs existing local test
reference and credentials. Do not commit provider output or credentials. No product
code is modified.

## Model comparison test

`compare_model.py` makes eight paid synthetic model requests (clue extraction and
candidate assessment for four addresses) with separate in-memory accounting. It
shortlists at most 12 area-name candidates using a provisional deterministic rank,
then asks the model to choose or request more evidence. It checks that chosen
references exist, but it does not validate factual reasoning or assign a real route.
The company reference is partial and normal-service-only in this experiment. Results
can be affected by ranking, truncation, model prompt, and model variability; compare
repeated trials and unknown-area cases before drawing conclusions. This is not the
live resolver, and no Google fallback is exercised. Do not commit provider outputs.

## End-to-end company-first test

`end_to_end.py --case marj|typo|conflict|district|unlisted` executes paid synthetic
model extraction, company candidate retrieval, model assessment and up to two Google
Places lookups when requested. It rechecks company area names appearing in Google place
text as hypotheses and preserves their source. Candidate references are bounded to a
12-result area shortlist. The script uses separate in-memory usage accounting; it does
not change the WASEL ledger or submit orders. An experimental final consistency check
holds an area choice when another exact original area clue remains unexplained.
The check can miss truncated candidates and does not establish company boundaries.
The prototype uses normal-service records, incomplete floor filtering and a partial
reference; real service selection, retries and confirmed-order integration are absent.
Do not commit raw output, company data or credentials.

The experiment checks a selected candidate against all locally retrieved matches,
not only the displayed shortlist. An unexplained exact original area clue or two
same-context fuzzy-area candidates causes an unresolved result; model suggestions do
not count as independent original clues. This is a conservative experimental check,
not an authoritative company rule. An invalid model action format gets one correction
attempt, then remains unresolved. The correction path has deterministic tests; the
latest live retest did not encounter the malformed output again. Model-only decisions
can still vary, and a unique fuzzy match with context is not independently verified.

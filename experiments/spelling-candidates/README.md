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

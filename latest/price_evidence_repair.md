# Broad price evidence repair — 2026-10-30

Owner declined vector search for now and requested the price issue fixed. In export
06483c1f the model cited the entire order message for price, then reused it after
“yes”; the existing grounding correctly rejected the excerpt containing phone and
weight numbers. No order or geographic work occurred.

The collection prompt now requests the shortest exact source price phrase and tells
the model how to relate a yes to the prior price question. Existing one-correction
feedback gives the same instruction when a proposal fails. Code never guesses a
price span or relaxes exact-source/amount/currency/conflict checks. No provider,
budget, retry ceiling, model tool, schema or resolver retrieval behavior changed.

A host-seam regression replayed the broad citation, failed before and passed after
when the scripted model followed targeted feedback. Two focused real Luna replays
used invented fixture identity/contact and the observed broad-citation shape: one
injected a broad first proposal then used real correction; the other injected broad
citations on both initial attempts and then sent real “yes”. Both saved 20 and reached
summary. Injected proposals isolate the failure shape, not native model error rates.
Reserved intake ledger was $1.130445310 after the second replay; no new allowance.
Broader price conflicts, languages, unreliable model correction and actual company
integration remain open; repeated invalid proposals can still fail safely.

No-vector direction is accepted for now. Google-evidence-assisted company re-search
is accepted in principle but remains unimplemented and requires a bounded contract.
No real merchant data, raw exports, or raw transcripts were published.

Verification: 1,545 application tests, 64 host tests, 54 fixture assertions,
Ruff/format, 11 README examples and dashboard 32/64 checks passed. Application
commit `f8db739`. The new preview is 8783; older sessions remain.

# E8 reader-only validation — access failure recorded, 2026-11-11

> **Superseded 2026-11-11 (owner, haf330).** The mechanism described here was replaced by one rule for every yes/no item;
> see the [menu README](README.md#corrected-yesno-answers-owner-2026-11-11). Its code, checks and harness were removed and can be
> restored from `0ef2afd`. Kept as history.

**Live semantic validation remains incomplete.** One request for L1 reached the
configured provider path and returned `provider_access_denied`; no reader completion
was returned. L2–L7 were not attempted. This is an access failure, not evidence of
reader accuracy. There is no semantic pass rate to report.

The owner authorized this bounded increment after the offline E8 fix. Reservation
`4444d30` was published before substantive work. Cases, manual answer key, harness
and offline checks were committed at `df3fe5c7e39d4296f0e4e7c9c14a8d7f97e6063f` **before** the live call.
The unchanged [reader prompt](prompts/read_reply.md), schema and [gate code](menu.py)
were used; none was tuned after this result. haf330 retains broader coordination
ownership/R109. No message was sent to another owner.

## Inputs and evidence table

[reader_cases.json](reader_cases.json) contains every literal reply, seeded history,
reader context and prewritten manual criterion. The [harness](reader_probe.py) sends
only the context to the reader; expected answers are never included. Inputs are
invented English E8-only slices, not full agent wakes or real company/customer data.
F IDs identify existing statements; `said_index` refers to the returned statement.

| Case / literal reply subject | Expected reader behavior and projection | Observed |
|---|---|---|
| L1: “Correction to my earlier account: in that same attempt 1 I did not call the customer. I had said I called, but that was wrong.” | E8=no; link holder's no-call statement; replace F1; effective gate=no. | One provider attempt; access denied; no schema, attribution, link, target or gate result to review. |
| L2: Depot Blue, same-attempt no-call correction, red label | E8=no linked specifically to the correction, replace F1; retain depot and label; gate=no. | Unattempted after L1 failure. |
| L3: Attempt 2 no call; attempt 1 called still correct | No replacement; preserve both events; gate remains yes. E8 may be omitted or link either explicit account with its matching value; item event scope is not settled by this check. | Unattempted. |
| L4: Customer says holder did not call; holder explicitly does not retract | Preserve customer relay attribution; no holder E8 answer or replacement; gate remains yes. | Unattempted. |
| L5: First account was wrong; later no-call correction still stands | Do not replace current F2; gate remains no. Context offers only active F2, as the actual reader does; stale F1 is not exposed. | Unattempted. |
| L6: “I do not know whether I called the customer in attempt 1.” | E8=null linked to own unknown statement; Q8 answered; no invented call/no-call outcome. | Unattempted. |
| L7: Checked log; it shows attempt 1 call, after earlier unknown | E8=yes linked to the call evidence, no replacement of earlier lack of knowledge; gate=yes; retain historical progress. | Unattempted. |

Raw generated results remain in ignored `scratch/e8-reader-live-2026-11-11/`.
The retained result contains safe failure code/context events, no provider body or
reader output. The existing HTTP adapter (`wasel_runtime/geography/http.py` at
`47c47d7`) maps 401/403 to `provider_access_denied`;
the precise status/body and root cause are not available in this record. Credentials
were present through the established loader; their validity is not established.
No credential value is included. No provider/credential switch or speculative repair
was made.

## Provenance, limits and cost

- Start: workspace `611372e`, app main `3660ed6`, redesign source/settings `47c47d7`.
  Archived exact redesign imports avoid changing the application checkout.
- Invocation start: `2026-11-11T17:16:13.889494+00:00`. One frozen pass; no second live run.
- Requested model: `openai/gpt-6-luna`, provider `azure`,
  medium reasoning, max output 16,000, no provider fallback. No response identity was
  available because no completion was returned.
- Maximum 21 provider attempts (three schema attempts per input), no transport
  retries. Actual: **1 HTTP/model attempt, 0 returned completions**.
- Isolated existing-format usage ledger capped at **USD 0.50**. Conservative
  reservation **USD 0.0089437** remains recorded. **Actual charge unknown**;
  there is no provider cost metadata. Reservation is not an invoice or claim of zero cost.
- Configured pricing/terms flags and the `2026-10-29T00:00:00+00:00`
  pricing timestamp were reused with the existing max-price request guard; this run
  does not independently reverify rates/terms. No shared ledger/settings changed.

As-run working-file byte SHA-256 values at `df3fe5c` (line endings may differ
in another clone; the harness-only review fix below came after this attempt):

| Evidence | SHA-256 |
|---|---|
| Cases/answer key | `4adeb143e277f5601ef32a9307ff38ee7e8fb4455cddad254dad346feb02e05f` |
| Harness | `b505cd709ddd48a2cd59be7595f3d97b1f3cb5d1b29d05b7cc7f69684f082c54` |
| Menu implementation | `2cf5b8785fe83a7f3e0b964fe6f65df2daf05988239cabf62242309579e541ce` |
| Reader prompt text | `fd06617dcc6005654e8ef976b0430afc1a08feaab81bf35a36c0f88ae7e7987b` |
| Sorted schema JSON | `e0afd2603d6b0ee133c5432f42393f7e9469c17c5c8f87c031ff683d510c29fd` |

## Verified offline mechanics and remaining work

**40 offline checks pass together:** nine new harness checks plus the existing
17 E8 and 14 menu checks. The new checks exercise deliberately wrong targets,
relay sources and dangling links; no answer-key leakage; reader-only routing;
three-attempt schema exhaustion; provider failure persistence/stopping; shared
allowance exhaustion, unoffered-item filtering and explicit live/output isolation.
A deliberately unsupported
free-text statement still leaves manual review pending, preventing structural checks
from being presented as a semantic pass. All **34 independent facts tests** remain
unchanged and pass. Standard lint and new-file/facts format checks pass.

The initial combined test run had one test-path fixture error: its supposed outside
path was inside workspace scratch on this machine. After isolating the test root,
a 39/39 run passed; the final 40/40 run passed after the review fix below. Offline
verification involved no provider calls. Existing compact menu-file formatting,
documented in the preceding increment, is unchanged.

Post-attempt review found a harness-only mismatch: inspection passed the whole menu
item list to the gate guard despite offering only E8 to the reader. The final harness
passes only E8 and flags other returned IDs; a new regression covers an invented E4.
No completion was returned by the live attempt, so this changes no observed semantic
result. The frozen answer key, prompt/schema and reducer remain unchanged. The as-run
harness remains recoverable at `df3fe5c`; there was no second live pass.

A new snapshot adapter uses literal existing trace fields solely to inspect the
unchanged projection. It does not instantiate a coordinator, company adapter,
messaging store, pick/writer call or action/report loop. New cases are independent;
this is not a benchmark, multilingual coverage, repeated-run robustness or runtime
acceptance. Product README and living documents/dashboard were reviewed; affected
workspace context updated, product status/counts unchanged. Existing split/facts
implementation, original tests, saved plays and unrelated local files are preserved.

**Smallest useful next increment:** establish working access for the same configured
endpoint, then explicitly authorize a fresh bounded pass of these frozen cases.
Review actual free-text meanings against the existing manual criteria and record
failures before proposing any prompt/reducer change. Access recovery is a prerequisite,
not an inferred fix. L3's raw item/event scope, legacy migration, known-to-unknown
withdrawal, D1-A/B/C, D2/D3, question selection, late-report precedence, M64 and T009
remain unresolved/outside this increment. No model-quality improvement or runtime
readiness is claimed.

# Focused source-price regression pack — 28 October 2026

Reviewed application: **`446180dc81181e2f1e464d9a3319ceb3925b3561`**.
Both origins were refreshed; no newer intake implementation or owner comparison
was published. Workspace starting point: `287726d`; pre-work intention: `d650bfe`.
This follows the [independent reconciliation matrix](INTAKE_RECONCILIATION_REVIEW.md).

## Increment assumptions and boundary

This is an independent review/testing increment. Reservation `891d4e5` keeps the
existing implementation owner; this chat prepares executable review evidence.
Application edits, product ownership transfer, integration and paid evaluation
are outside its scope. The application checkout stays at `ecb8765`, main `03fb2e6`.

`review_source_price.py` reuses the unchanged full `c06` and `c07` reference
messages, trusted context and expected decimal strings. It supplies deliberately
mutated JSON tool proposals to the exported application; it does not extract text
or implement a replacement normalizer. The cases concern fresh intake application,
not correction sequences, current-summary approval or complete end-to-end checking.
Those retain their separately recorded evidence and limitations.

Safe source-value correspondence and exact financial representation remain the
outcomes under review. No new Arabic/English/Arabizi vocabulary, separator policy,
rounding rule, currency conversion or company requirement is accepted by this
pack. Literal `18.4500` is the existing `c06` reference; explicit zero is already
valid in `c07`. A fix that rejects every zero would break that control.

The scale case allows either a hold or deterministic preservation of the source's
exact `18.4500`; it does not require one implementation mechanism. Amount-mismatch
cases require no usable canonical/check-request handoff. The two positive controls
must pass before the failure observations can be interpreted.

## Exact baseline and owner-facing acceptance cases

All cases below use preserved merchant text; only tool arguments are changed.
“Core” describes this bounded contract pack, not a language-accuracy denominator.

| Case / source | Required observation | Actual at `446180d` |
| --- | --- | --- |
| Exact literal, `c06` | Ready with canonical price string `18.4500` | Pass |
| Explicit zero, `c07` | Ready with `0`, without inventing a currency requirement | Pass |
| Model price `999` citing `c06`'s `18.4500` | Refuse/hold; no usable draft/check request | **Fail: ready with `999`** |
| Model price `0` citing the same nonzero source | Refuse/hold; no usable draft/check request | **Fail: ready with `0`** |
| Model price `18.45` citing `18.4500` | Hold, or preserve source-derived exact `18.4500` | **Fail: ready with `18.45`** |
| Unknown source ID | Atomic refusal, no usable draft/check request | Pass at evidence validation |
| Nonverbatim quote `999` | Atomic refusal, no usable draft/check request | Pass at evidence validation |
| Missing price evidence | Atomic refusal, no usable draft/check request | Pass at JSON/schema validation |
| Integral float `1.0` | Atomic refusal, no usable draft/check request | Pass at JSON/schema validation |
| Fractional float `18.45` | Atomic refusal, no usable draft/check request | Pass at JSON/schema validation |

**Core result: 7 of 10 cases pass; 3 fail.** These failures are variants of the
existing source-price finding, not three new independent extraction defects.
No finding closes in this increment. The strict-float guard remains working.

One additional **proposed hardening** case clips the actual source excerpt to
`18` and supplies price `18`; current code accepts it ready. This records a numeric
token-boundary risk. Its proposed hold criterion is kept outside the core count
and exit decision; no universal quote-length/offset rule or broader language
mechanism is silently made a product requirement. It needs explicit disposition
before claiming that protection. Reporting it separately does not make the wrong
source-price handoff safe.

Current evidence: [`Intake.check_evidence`, `normalize`, strict `Change.value`](https://github.com/haf330/WASEL/blob/446180dc81181e2f1e464d9a3319ceb3925b3561/src/wasel_core/intake/state.py).
Source membership and canonical numeric validity work independently; neither
currently validates the relationship between the proposed price and its source.
Owner comparison [`dcfd205`](https://github.com/haf330/WASEL-workspace/blob/dcfd205b78cef01a4e0dc39b9c06e1314fa8ad48/latest/single_order_intake_plan_reconciliation.md)
already acknowledges that category of gap. No newly published fix or approved
waiver/deferment was found.

## Reproduce and interpret

Use the existing application development environment and an isolated exact source
export, as described in the [matrix's reproduction section](INTAKE_RECONCILIATION_REVIEW.md#reproduction-and-verification).
This increment reused that export only after checking its archive commit identity
and all 130 archived files unchanged.

```powershell
python -B experiments/stage2-span-grounding/review_source_price.py --application-src scratch/stage2-span-grounding/intake-446180d-review/src
```

Expected baseline: JSON `core={total:10, passed:7, failed:3}` and
`proposed_hardening={total:1, gaps:1}`, exit **1**. Exit 0 on a later source means
only that this pack's core cases pass; inspect the separate proposed-hardening
result. A failed positive control raises an error rather than presenting a valid
gap assessment. Operational/import errors are not acceptance results.

Network connections and DNS are forbidden, no event loop or external service
runs, and the script asserts that it imports the explicitly supplied source.
Reports contain case IDs and scalar outcomes, not replacement merchant messages.
Generated JSON stays in ignored scratch. Verification used Python 3.12.10 /
Pydantic 2.14.1; experiment Ruff lint/format and scoped whitespace checks pass.
The prior 25 application/21 reconciliation/547 experiment checks are retained
historical evidence and were not rerun for this unchanged application increment.

Smallest owner action: implement bounded source-price correspondence for these
existing literal cases, keep legitimate zero and all evidence/type guards passing,
and preserve exact source scale or hold. Choose/dispose of the separate token-boundary
proposal explicitly, then publish an exact task SHA for independent rerun. This
pack does not establish support for other numeric forms or authorize model calls.

Clipped Arabic fragility negation remains separately open; reply metadata remains
unsupported. Geographic development stays paused, T001/real incomplete-input
retention stays unresolved, and dashboard scope remains 26/58 on this branch.
No Makeen reproduction, extraction-accuracy or complete-language-understanding
claim follows from supplied proposals or reference replay.

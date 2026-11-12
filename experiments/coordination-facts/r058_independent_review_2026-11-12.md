# Frozen R058 evidence review — 2026-11-12

## Reading recorded before opening the walkthrough assessment

Reservation `127418d` was published first. Read the original saved
[R058 transcript](../coordination-runs/runs/R058-play-chain-parcel-never-with-driver/manifest.json)
(all 23 zero-based turns) and ran unchanged `saved_case.py` for all four prefixes.
The required handoff/intentions had already exposed the earlier 5/10 summary;
this is an independent source reading, not a blinded evaluation.

| Prefix | What the report establishes as attributed assertions | What remains uncertain |
| --- | --- | --- |
| `initial` | `outcome-short` (t1) and `outcome-route` (t3) say no answer; the latter retains “while i was in route”. | Neither establishes a call, number, attempt identity or actual failure. One comparison marks missing event/time, not overlap. |
| `before-correction` | `called` (t7) says call; `outcome-call` separately says no answer. | Three outcome comparisons do not establish three attempts or independent corroboration. `contact-account` is supplied. |
| `corrected` | `not-called` (t9) explicitly supersedes `called`; the original remains in retained history. | All three no-answer assertions remain active. Only call-kind was corrected; this does not reconcile the whole account or establish a new attempt. |
| `final` | Adds `not-held` (t11), tentative `location-belief`/`location-scan` (t13/t15), and `location-relay` (t19), attributed to holder reporting unnamed branch staff. | No verified custody, warehouse identity, handover or completed delivery. Unequal tentative texts are “unresolved”, not a demonstrated contradiction. Six comparisons mark uncertainty, not six disputes. |

The final report has no merchant statement. Original t21 is only “what happened ?”;
t8's agent claim “The merchant says nobody called” is not independent merchant
or customer testimony. No completed operational outcome or sent manager report
appears. Empty missing-information/question sections do not mean the case is complete.

## Audit against supplied interpretation and assessment

Read [saved_case.py](saved_case.py), [its tests](test_saved_case.py) and the
[walkthrough](saved_case_walkthrough_2026-11-12.md) after recording the reading above.
Independently matched all eleven copied turns, actors and receipt timestamps to
original JSON, and all nine excerpts to original Python Unicode slices:
`outcome-short` t1[0:9], `outcome-route` t3[0:87], `called` t7[0:13],
`outcome-call` t7[18:37], `not-called` t9[3:17], `not-held` t11[0:24],
`location-belief` t13[0:36], `location-scan` t15[0:74], `location-relay` t19[13:70].
All these incoming texts are ASCII; this case supplies no non-ASCII offset evidence.
The four tests establish supplied mapping/replay mechanics, not semantic correctness.

- **Correction is defensible, narrowly.** T7 explicitly asserts a call and t9
  denies calling in the same exchange. Same-speaker `not-called -> called` with
  supplied `contact-account` makes that reviewable. It does not establish event
  identity externally or retract `outcome-short`, `outcome-route` or `outcome-call`.
  Reading active outcomes as proven failed calls, or “no call” as proof no contact
  ever occurred, overstates the source. The residual tension is real for readers;
  the report does not compare kind against result across predicates.
- **Possession and tentative text are defensible accounts.** T11 supports false
  possession for the holder at their statement, not “never loaded” or proof of
  physical location. T13/t15 retain both “i think” hedges. Their unequal text could
  elaborate one story; the unresolved label establishes no disagreement or lie.
  Grouping both under `account.location` retains words but also mixes location
  belief with a causal account of scanning; it is a manual categorization.
- **Relay is contextual, not authenticated.** T18 asks for branch staff's response,
  so “branch staff (unnamed)” for t19's “they told me” is reasonable. That identity
  is not in the cited slice, which omits “they told me”; the report needs the original
  question/full reply to audit it. The final clause about Operations may be part of
  that relay or the holder's own added account; sentence punctuation cannot settle
  this. “Staff confirmed custody” or “Operations said” would overstate the evidence.
  Operations is a reported custodian, not an identified speaker; no handover is shown.
- **Scope labels are honest but not discovered facts.** Invented merchant/case scope,
  holder/parcel subjects and `contact-account` are fixture choices. Literal route
  wording and `now` are defensible labels, not clock times or matching intervals.
  Receipt time is metadata. All six notices have missing_event/missing_time; even
  equal unknown keys do not establish overlap. No assertion value is unknown here:
  null event/time and empty missing slots must not be read as an answered unknown
  or full coverage. Unknown scope does not mean independent events either.
- **Stored words are not rendered dialogue.** T5 (address), t17 (branch context) and
  t21 (merchant question) are raw-only sources. The report prints none of them as
  standalone dialogue. Its relay label therefore has contextual support outside the
  rendered excerpts. The original t8 agent allegation supplies no independent
  merchant/customer disagreement. The manifest's scenario name and explanation
  also cannot establish a never-loaded fact absent from person statements.

The walkthrough's prefix counts/order and warnings match this reading: active/
views/comparisons are 2/2/1, 4/3/3, 4/3/3 and 8/6/6, with one final unresolved view.
Its 5/10 hypothesis is defensible **for manual auditability only**: correction
provenance and preserved hedges/relay are concrete benefits. It has not established
standalone comprehension or decision benefit. “Prevents separate views from being
mistaken for established compatibility” in its assessment of D3 is too strong:
notices expose a caution but do not demonstrate prevention of reader mistakes.
The twelve repeated comparison assertion lines add reading cost without new
witnesses. No mapping was repaired, new statement supplied or semantic rule adopted.

## Recommendation and verification

**Stop expanding this prototype on the strength of R058.** The frozen material is
understandable with source and mapping guidance, but its report alone leaves the
active-outcome tension, contextual relay identity and omitted dialogue unexplained.
More semantics or cases are not justified by this one guided audit. Preserve this
checkpoint as evidence of traceability and its limitations. R058 has neither
independent merchant/customer disagreement nor a completed operational outcome.
D1 remains unapproved. No extraction accuracy, model-quality improvement,
company-policy adoption or runtime readiness follows.

Unchanged four reports ran; requested unittest discovery passed 47/47, Ruff check
passed and Ruff format --check passed (14 files). No implementation, fixtures,
tests, D3 breadth/order, saved plays, menu/open/split, application or dashboard/count
changes were made by this review. No model/provider calls or messages were sent.

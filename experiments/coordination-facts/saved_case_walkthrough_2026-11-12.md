# R058: correcting a call account without erasing the evidence

Offline review, November 12. **Supplied human interpretation, not automatic
extraction.** This evaluates the existing facts/report mechanics on one saved
invented play; it adds no semantics. D1 remains unapproved.

Source: [R058 saved transcript](../coordination-runs/runs/R058-play-chain-parcel-never-with-driver/manifest.json),
`transcript` entries numbered from zero. All eleven incoming turns are copied
verbatim into [saved_case.py](saved_case.py), with their saved receipt timestamps.
`R058:tN` names entry N; `holder` means its `Parcel holder said` actor. The local
merchant label and case scope are supplied fixture identifiers. No old agent
message/report is treated as a merchant/customer statement or company snapshot.
Saved files and ownership are preserved; no play command or message was sent.

## Supported case and limits

R058 has an explicit call correction, uncertain event/time references and a later
staff account relayed by the holder. The saved play ends without a report or manager
decision. It cannot demonstrate a completed operational outcome or independent
merchant/customer disagreement: its only incoming merchant text is “what happened ?”.
The old agent says the merchant reported no call, but that is not an incoming person
statement here. It is excluded from assertions. This is a fallback evidence case,
not a successful demonstration of all requested dimensions of a complete case.

Selection review included saved R056/R058/R060/R062/R064, R076–R083, R094–R096
and R102–R105. Clear call corrections were in stopped R058/R076; R102’s earlier
“no answer” does not explicitly assert a call. Complete R060 changes the merchant’s
belief into a later customer relay, rather than supplying a same-speaker/relay
correction target. R079/R080 reach reports but have no explicit earlier call claim
to correct. No missing statement was filled in to force the desired combination.

## Manual mapping

Offsets below are Python Unicode character positions `[start:end]` in the original
turn, independently checked against the saved transcript. All cited R058 incoming
turns happen to be ASCII; the unchanged suite supplies non-ASCII offset coverage.
`None` means unknown scope, never a guessed timestamp. Receipt times do not identify
attempts. `contact-account` is a supplied local label for the explicitly corrected
call account; it is not a transcript event identifier or entity-resolution result.

| Assertion | Turn; offsets; exact excerpt | Existing predicate/value; event; time |
|---|---|---|
| outcome-short | 1; 0:9; `no answer` | attempt.result = `no answer`; None; None |
| outcome-route | 3; 0:87; `i couldn't reach them since there was no answer, and that happened while i was in route` | attempt.result = `no answer`; None; `while i was in route` |
| called | 7; 0:13; `i called them` | attempt.kind = `call`; contact-account; None |
| outcome-call | 7; 18:37; `there was no answer` | attempt.result = `no answer`; None; None |
| not-called | 9; 3:17; `i did not call` | attempt.kind = `no call`; contact-account; None; corrects only called |
| not-held | 11; 0:24; `i do not have the parcel` | account.possession(holder) = false; None; None |
| location-belief | 13; 0:36; `i think it was left at the warehouse` | account.location(parcel) = exact excerpt; None; None |
| location-scan | 15; 0:74; `i think when we scanned the parcels we left it by mistake at the warehouse` | account.location(parcel) = exact excerpt; None; None |
| location-relay | 19; 13:70; `they have the parcel, and operations have its custody now` | account.location(parcel) = exact excerpt; None; `now`; reported speaker = branch staff (unnamed) |

All assertions have speaker `holder`. The last keeps the staff separate from the
holder; Operations is the reported custodian, not a newly invented speaker. The
staff identity comes from the preceding question at turn 18. The two “i think”
values remain tentative text, not verified warehouse locations. Turns 5, 17 and 21
remain raw sources without new assertions. No explicit unknown-value answer exists;
none is manufactured. There are no supplied question-progress records, record
snapshots, delivery actions or customer messages.

## Selected prefixes and unchanged report

From the workspace root:

```powershell
python experiments/coordination-facts/saved_case.py initial
python experiments/coordination-facts/saved_case.py before-correction
python experiments/coordination-facts/saved_case.py corrected
python experiments/coordination-facts/saved_case.py final
```

These call the existing `report` unchanged. Prefix lengths count inputs, including
sources, not transcript turns. Final retains every incoming turn of the saved play.

| Prefix | Resulting evidence | What a reviewer learns |
|---|---|---|
| initial (4 inputs) | 2 assertions, 2 fact views; outcome-short/outcome-route comparison: missing_event, missing_time | The repeated “no answer” accounts lack identified attempts; route wording is a literal time label, not a clock time. |
| before-correction (8) | 4 assertions, 3 views; 3 result comparisons | “I called” and its outcome are separately attributed. Equal outcome strings do not establish one attempt or independent corroboration. |
| corrected (10) | 4 active assertions, 3 views; same 3 comparisons | `not-called supersedes: called`; the earlier call assertion is retained under correction history. The no-answer results remain active. |
| final (20) | 8 active assertions, 6 views; 6 comparisons; one unresolved location view | Holder denies possession; two tentative warehouse statements remain, beside a later staff relay labelled `now`. No winner or inferred location. |

The final pair order is outcome-short/route, short/call, route/call, location-belief/
scan, belief/relay, scan/relay. Every reason list is `[missing_event, missing_time]`;
no present event labels differ. D3 breadth and ordering were not filtered or ranked.
The belief/relay comparison is useful: it makes an earlier uncertain “left at the
warehouse” account and later relayed custody visible together despite separate
literal time keys. It does not establish that they concern the same event or conflict.

## Practical assessment

**Limited benefit, 5/10 for this manually prepared evidence review.** A reviewer can
trace the holder’s call correction directly to both messages, with the original
account retained. That is the clearest concrete benefit. D3 also draws attention to
scope gaps between the warehouse belief and later custody relay; it prevents separate
views from being mistaken for established compatibility. Notice count is not success.

The unchanged report is dense and repetitive: six comparisons reprint twelve
assertion lines already represented in active evidence. The first three repeat
one person’s same “no answer” wording. The two hedged warehouse descriptions are
`unresolved` solely because their text differs; that is not a contradiction verdict.
Only the call-kind assertion is superseded: old no-answer results still appear
active beside “no call”, with no automatic explanation of the dependency. This can
mislead a reader who skips provenance. No cascading correction was invented.

A reviewer cannot recover **every person’s words from the report alone**: raw-only
sources, including the merchant’s question, are stored in evidence but not rendered
as standalone dialogue. The walkthrough/source table is necessary. Missing-information
output is empty because all supplied slots have values, despite unknown event/time
scopes and unverified parcel location. Empty output is not completeness. The case
therefore demonstrates traceable correction and modest comparison value, not a
self-sufficient complete coordination brief.

Next: have one reviewer independently read this frozen walkthrough and unchanged
reports, then record whether they recover the correction, relay and unresolved scope
without treating old outcomes as current truth. Do that before adding semantics or
more cases; these output limitations do not justify prototype expansion by themselves.
No extraction-accuracy, model-quality, company-policy or runtime-readiness claim.

Verification: 47 unittest checks (43 unchanged plus four focused saved-case checks),
Ruff lint and format checks pass. New checks block socket/DNS/connections, match all
copied turns/timestamps/actors and exact offsets to the saved transcript, check
correction retention, literal scopes, relays, unchanged comparison order, all-prefix
replay and report output. Generated reports remain ignored under scratch.

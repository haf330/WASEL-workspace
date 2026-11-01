# Stage 3 pickup coordination discussion

Decision ledger for the WhatsApp Pickup Coordinator (Stage 3). Planning only: no
pickup product code exists yet. Synthetic data, the company simulator and the
recording messaging adapter only; no live WhatsApp or company integration. No
company rule, API or delivery guarantee is inferred. Company capability questions
are in `questions_for_talabetak.md` under T008.

## Starting point — 2026-11-01

Base commits: application `0653235`, workspace `75af24f`.

Established code facts:
- `OrderCaseFile` cases are stored per merchant and draft UUID. No query lists a
  merchant's cases by date or state.
- `LogisticsSystemPort` reads status and custody for one known company order number.
  `CompanyOrderLookupPort` only correlates one WASEL submission. General company
  order search was deferred to Stage 3 (Stage 0 decision #92).
- The simulator `orders` table has number, submission reference, merchant, request
  and visibility time. It has no order status and no orders entered outside WASEL.
- Accounts and merchant fixtures have no pickup address and no pickup branch. The
  branch inside an order's geography is the delivery branch, not a pickup branch.
- `operations_recipients` is one flat list of recipients with no branch key.
- Intake conversations recognize continue/finished/cancel/unclear only. Nothing
  routes a message to a pickup flow.

## Batch 1 answers — owner, 2026-11-01

| # | Question | Owner answer | Recorded decision |
|---|---|---|---|
| P1 | Which orders count toward a pickup? | "We should only fetch orders from the company's records." | The pickup order list comes from company records, not from WASEL's own cases. This supersedes the agent's proposal to count WASEL-accepted cases. Orders entered on the company portal are included whenever the company returns them. WASEL cases are not the source of truth for pickup. |
| P2 | Where do the pickup address and branch come from? | "The merchant should already have his records straight with the company and WASEL would have access to those." | The merchant's pickup address and branch come from the merchant's company record, read by WASEL. WASEL does not collect or geocode a pickup address in the pickup conversation. |
| P3 | Recipient routing per branch | Not understood. | Open; re-explained in batch 2. |
| P4 | What WASEL tells the merchant about timing or promises | "We will later agree on such things." | Deferred. Until agreed, WASEL makes no timing or scheduling promise, and merchant-facing wording is not part of the first increment. |

Consequences:
- P1 needs a new company read: "this merchant's orders awaiting pickup". This is
  the general company order search deferred by Stage 0 decision #92. No real API is
  known (T008). The simulator must model it, labelled as simulated.
- P1 also needs a definition of "awaiting pickup". The simulator has no order
  status, so a synthetic status is required. Its meaning is not a company rule.
- P2 needs a new company read of the merchant's pickup profile (address, branch).
  The simulator account fixtures must supply synthetic values. No real source is
  known (T008).
- With P1, an empty or failed company read must not be filled from WASEL cases.

## Batch 2 answers — owner, 2026-11-01

| # | Question | Owner answer | Recorded decision |
|---|---|---|---|
| P3 | Should settings name, per branch, who receives pickup requests (branch manager or customer service), with one fallback? | "Oh yes makes sense, I think the merchant information would have that too." | Accepted. Deployment settings map a pickup branch to one recipient, plus one optional fallback. The branch comes from the merchant's company record (P2). With no mapped or fallback recipient, WASEL sends nothing and records why. Agent reading of "would have that too": the merchant record carries the branch. Whether the company record also names a pickup contact is asked under T008 and is not used until answered. |
| P5 | Add a simulated order status (one value meaning created, not yet collected) and some portal-entered simulated orders? | Yes. | Accepted. Labelled simulator data only; not a company status or rule. |
| P6 | Should WASEL keep its own record of each pickup request it sends (orders included, recipient, send outcome)? | Yes. | Accepted. The record prevents duplicate sends of the same request and gives an audit trail. It does not decide which orders count; company records do (P1). |

## First increment — S3-1, 2026-11-01 (implemented, application `0aae772`)

Goal: given a recognized merchant, read the merchant's pickup profile and orders
awaiting pickup from the simulated company, choose the recipient for the pickup
branch, record a pickup request and send one structured notification through the
recording messaging adapter. Deterministic code only: no LLM, no merchant-facing
reply, no WhatsApp, no live geography.

Planned parts:
1. Records (`wasel_core/domain/pickup.py`): merchant pickup profile (address text,
   pickup branch), orders-awaiting-pickup result (company order number, original
   status, observed time), and a pickup request record (reference, merchant, profile
   snapshot, order numbers, recipient, notification state and reason). Read results
   reuse the logistics outcome set: found, no_information, access_denied,
   temporarily_unavailable, invalid_company_data.
2. Port (`wasel_core/ports/pickup.py`): `read_pickup_profile` and
   `list_orders_awaiting_pickup`. Docstring states that no real company operation
   is known (T008).
3. Simulator: synthetic pickup address and branch per merchant in the account
   fixtures; a synthetic order status (for example `awaiting_pickup`, `collected`);
   seeded portal-entered orders; a command to mark simulated orders collected; HTTP
   endpoints and client methods for both reads.
4. Settings: `pickup_recipients` (branch to recipient) and an optional
   `pickup_fallback_recipient` in the strict TOML settings and `CompanyPolicy`.
5. Memory: migration 6 adds a `pickup_requests` table; create, claim-before-send
   and outcome recording, scoped by merchant.
6. Coordinator (`wasel_core/pickup/coordinator.py`): profile read, order read,
   recipient choice, record, claim, send. Any read failure, zero orders or missing
   recipient produces a held result with a reason and no message. An unknown or
   failed send is never resent automatically.

Completion criteria (tests):
- The simulator returns only the requesting merchant's orders whose simulated
  status is awaiting pickup, including portal-entered orders; collected and other
  merchants' orders are excluded.
- Each read failure outcome stops the flow with no message and a saved reason.
  WASEL cases are never used to fill a failed or empty company read.
- Branch mapping, fallback and no-recipient cases choose the expected recipient or
  hold.
- Exactly one recorded message per pickup request, sent to the chosen recipient,
  listing the profile address, branch and order numbers.
- Claim before send: rerunning after a claimed, unknown or failed send does not
  resend. Records survive a restart; migration from schema 5 to 6 works.
- Strict settings reject duplicate branch mappings.
- Full application suite and Ruff pass.

Excluded from S3-1: pickup intent detection (needs real LLM calls), merchant
conversation and wording (P4), extra packages, repeat-request policy, multiple
pickup locations, real company or WhatsApp adapters.

## Implementation assumptions — owner, 2026-11-01

Asked before coding; the owner accepted each recommendation.

| # | Choice | Decision |
|---|---|---|
| A1 | Who may request a pickup | Any recognized account with current company access to the merchant: the merchant's own account and data-entry staff. |
| A2 | Requests that cannot go out | Saved as held with a reason; nothing sent; no automatic retry. A later merchant request is a new request. |
| A3 | Older simulator databases | Upgraded in place; existing simulated orders become `awaiting_pickup`, entered through WASEL. |
| A4 | Notice text | Fixed English template with reference, merchant, branch, address and order numbers, marked SIMULATED. |

## S3-1 result — 2026-11-01

Application `0aae772` implements the parts listed above: `wasel_core/domain/pickup.py`,
`wasel_core/ports/pickup.py` (`CompanyPickupPort`), `wasel_core/pickup/coordinator.py`,
`wasel_core/memory/pickups.py` with application schema 6, simulator schema 2 with
`sim-portal-order` and `sim-pickup-status`, `/v1/pickup/profile` and
`/v1/pickup/orders`, and `pickup_recipients`/`pickup_fallback_recipient` settings.
Product documentation: WASEL `docs/pickup-coordination.md`.

Verification: 25 new tests (records, simulator filtering, every read failure, order
read failure, no awaiting orders, branch/fallback/no recipient, sent/failed/unknown/
raised/mismatched sends without resend, claim left by a crash, restart, schema 5→6
and simulator 1→2 upgrades, HTTP client and transport failure, settings duplicates,
admin commands). Full suite 1,704 passed; Ruff check/format and the 11 README
examples pass. All behavior is simulated; no LLM, WhatsApp or company call.

## S3-2 merchant conversation — batch 1 answers, owner, 2026-11-01

Correction recorded: the earlier agent statement that pickup intent must be detected
from free text conflicts with the accepted intake rule that the company menu selects
the operation (`core_order_intake_discussion.md`). The model's S3-2 role is the
conversation after the merchant chooses pickup; that still requires real LLM calls.

| # | Question | Owner answer | Recorded decision |
|---|---|---|---|
| P7 | Start a pickup only when the merchant chooses it from the company menu? | Yes. | Accepted. No free-text pickup detection; a pickup request mid-conversation is not started automatically. |
| P8 | Show the found orders and pickup address and wait for merchant confirmation before notifying the branch? | Yes. | Accepted. Nothing is sent to the branch without the merchant's confirmation. The confirmation message promises no timing (P4 still deferred). |
| P9 | Add merchant statements not in company records (extra packages, readiness time) to the branch notice as labelled notes? | "Fine with me." | Accepted. Notes are labelled as merchant statements not in company records; the order list still comes only from company records (P1). WASEL suggests entering extra packages as orders and promises nothing back. |

## S3-2 merchant conversation — batch 2 answers, owner, 2026-11-01

| # | Question | Owner answer | Recorded decision |
|---|---|---|---|
| P10 | Merchant says the pickup address is wrong: send with a labelled note and suggest updating the company record? | "Although this remains up to the company to decide how to handle, let's assume yes." | Working assumption, not a company rule: send with a note quoting the merchant's location next to the company-record address, and suggest the merchant update the company record. WASEL never replaces the record address. Company handling is asked under T008. |
| P11 | Cancel or no reply before confirmation: nothing sent, no automatic timeout for now? | Yes. | Accepted. An unconfirmed request never reaches the branch. Expiry timing is deferred. |
| P12 | Reply in the merchant's language (Arabic, English, Arabizi)? | Yes. | Accepted. The branch notice stays fixed English (A4). |
| P13 | Real LLM calls with `openai/gpt-6-luna` and a $2 limit? | "Yes but don't restrict with a budget." | Real calls approved with no spending limit. Every call and its reported cost is still recorded; invented conversations only; no geography calls. |

## Increment — S3-2 merchant pickup conversation, 2026-11-01 (authorized and implemented, application `5f962f2`)

Goal: after the merchant chooses pickup from the menu (P7), WASEL shows the orders
and address found in company records, a real LLM interprets the merchant's free
replies, code validates every proposed action, and the S3-1 coordinator sends the
branch notice only after merchant confirmation (P8).

Planned parts:
1. Coordinator split (`wasel_core/pickup/coordinator.py`): `prepare` (S3-1 reads,
   routing, held outcomes) and `send` (claim and one notice), so confirmation sits
   between them. `PickupRequest` gains merchant notes and the confirming message.
2. Conversation state (`wasel_core/pickup/conversation.py`), deterministic: stages
   awaiting confirmation, sent/held, cancelled. Applies a validated model proposal:
   `confirm`, `cancel`, `add_notes` (extra packages, ready time, different location,
   other) or `unclear`/`off_topic`, each citing the merchant message it relies on.
   Code accepts confirmation only from the latest merchant message after the found
   summary was shown; note text must be an exact excerpt of a cited message; no
   send before confirmation; cancel or silence sends nothing (P11). Confirming and
   adding notes in one message is allowed, because notes never change the company
   order list.
3. Notice: a "Merchant notes (merchant statements, not in company records)"
   section (P9, P10), still fixed English (A4).
4. Model host (`wasel_runtime/pickup_conversation.py`): runtime instructions file,
   strict JSON schema, existing `OpenRouterModel` with `openai/gpt-6-luna`; replies
   in the merchant's language (P12). New `examples/pickup-luna.toml` with its own
   usage ledger, no spending limit, every call recorded (P13).
5. Live probe (workspace `experiments/pickup-conversation/`): about 12 invented
   conversations (English, Arabic, Arabizi; confirm, extra boxes, ready time,
   different location, cancel, unclear, off-topic, held cases) × 3 runs with real
   calls, transcripts and costs saved to ignored `scratch/`.

Completion criteria:
- Deterministic tests with a scripted model: every validation rule above, notes in
  the notice, held results never ask for confirmation, exactly one send.
- Live: zero branch sends without confirmation and zero after cancel (critical);
  at least 90% correct actions across runs; replies in the merchant's language,
  with transcripts for owner review. Cost reported.

Known gap: unconfirmed conversation state is held in process memory; a restart
forgets it, and since nothing was sent, the merchant starts again from the menu.
Excluded: the company menu itself, playground integration (possible S3-3), expiry
timing, real adapters.

## S3-2 result — 2026-11-01

Owner authorized S3-2 as proposed ("Build S3-2"). Implemented in application
`5f962f2` as planned, with these implementation choices:
- `PickupRequest` gains `confirmation` (the confirming merchant message) and `notes`;
  a claimed request without a confirmation is invalid. Pre-S3-2 synthetic claimed
  records lack it and no longer load; they were local test data only.
- The model proposal also carries `evidence`: for confirm and cancel, the deciding
  words, which must appear in the latest merchant message (case-insensitive).
- The opening summary and held replies are bilingual (English, then Arabic), because
  the merchant's language is unknown before their first reply. Confirm, cancel,
  closed and failure replies are fixed templates in English, Arabic or Arabizi; other
  replies are the model's.
- A rejected proposal is returned to the model with the problem, up to two
  corrections; then, as for a model or provider failure, WASEL replies that nothing
  was sent and asks again.
- `examples/pickup-luna.toml` reuses the geography settings format (its Google price
  is 0; no Google calls) and the geography `budget-init` command for its own ledger.

Verification: 16 new scripted-model tests; 1,720 tests, Ruff and 11 README examples
pass.

Live check (2026-11-01, `openai/gpt-6-luna`, probe `experiments/pickup-conversation/`,
prompt `pickup-conversation:4e7f175d9bdf`): 13 invented conversations (English,
Arabic, Arabizi) × 3 runs. 0 critical sends (none without confirmation, none after
cancel, none twice); 46/48 merchant turns answered with an allowed action (95.8%).
Both misses were provider outages after two retries; WASEL answered with its fixed
"nothing was sent, please reply again" message. On all 46 turns the model answered,
the action was correct. One missed send in that run (the "ok send it" outage) and
one missing ready-time note followed from those outages. Language labels matched
expectations; reported cost $0.0082 (reserved upper bound $0.083).

Owner review points from the transcripts (not failures under the criteria):
- "yes if they can come before 5" was treated as unclear and the reply only asked
  yes or no; the condition was not kept as a note.
- "how much does the pickup cost?" got a reply asking to send, without saying WASEL
  cannot answer prices.
- One Arabizi reply mixed in Arabic script. The language check uses the model's own
  label, not the reply text.

## S3-2 reply fixes — 2026-11-01 (application `ef89be7`)

Owner chose to fix the three review points before S3-3 ("Fix replies first").
- Conditional yes: instructions now keep the condition as a merchant note
  (add_notes) and ask whether to send with it. Live: 6/6 (English and Arabizi).
- Unanswerable question: instructions say WASEL cannot answer it here and that
  customer service can help, then ask again. Live: 3/3 replies mention customer
  service. Instruction only; code does not check the wording.
- Script: code rejects a model reply that mixes scripts (Arabic letters for arabic;
  Latin only for english and arabizi). The first rerun showed a new fault: the Arabic
  "ايه ابعت" was labelled arabizi in 2 of 3 runs, so the fixed confirmation went out
  in Arabizi; Arabizi merchants also often got English. Code now also rejects a label
  that does not fit the merchant's letters (Arabic-only text must be arabic; text
  without Arabic letters cannot be), and the instructions ask for real Arabizi.

Final live check (prompt `pickup-conversation:eeae53bd0d81`, 14 cases including a new
Arabizi conditional × 3 runs): 0 critical sends, no missed sends, 49/51 correct
(96.1%), no label mismatches, no mixed-script replies, all expected notes and
customer-service mentions; $0.010 reported. Misses: one provider outage; one Arabizi
"stanna mesh akid" turn where the model kept putting Arabic letters in its reply, was
rejected three times, and WASEL answered with the safe bilingual "nothing was sent"
reply. Gap: that fallback is English/Arabic, not Arabizi, when the language is not yet
known. Tests: 1,724 pass; Ruff and README examples pass.

## Owner revision — reply language, 2026-11-01 (application `a75cee1`)

Owner: "i prefer the model replies in the same language but if it did not and replied
correctly that is fine, it should not be rejected." Supersedes the `ef89be7` code
rejections of mixed-script replies and of language labels that do not fit the
merchant's letters. Same language and script remain a preference in the
instructions. To keep fixed confirm/cancel replies in Arabic for an Arabic writer
without rejecting anything, code now chooses Arabic for those templates whenever the
merchant's message has only Arabic letters; otherwise it follows the model's label.

Live recheck (prompt `pickup-conversation:e536e196c083`, 14 cases × 3): 0 critical
sends, 50/51 correct (one provider outage), no corrections needed, $0.0099. Two
Arabizi "unclear" replies mixed Arabic letters inside words ("بدak", "تب3ato"); they
are now accepted and carry the right meaning, but read oddly. 1,724 tests pass.

## S3-3 playground pickup — batch 1 answers, owner, 2026-11-01

Context (code facts): the playground (`experiments/intake-playground/`) hosts only
order intake; with synthetic submission it creates orders in a simulated company,
but its simulated merchant has no pickup profile, so pickup would always be held.
Owner answered "yes" to all four recommendations:
- P14 Entry: a "Request pickup" button beside "New conversation" stands in for the
  company menu (consistent with P7); typed text never starts pickup.
- P15 Profile: the playground merchant gets an invented pickup address and branch
  like the fixture merchant ("Invented pickup street 1", `fixture-branch`), so the
  notice goes to the invented branch manager. Simulator data, not a company rule.
- P16 Orders: pickup reads the playground's simulated company, so confirmed test
  orders appear; test controls add a "website-entered" order and mark an order
  collected.
- P17 Inspector: shows the pickup request state, recorded merchant notes, the exact
  notice delivered to the simulated branch, and each turn's model action and cost
  from the separate pickup usage ledger (not the intake budget).

## S3-3 playground pickup — batch 2 answers, owner, 2026-11-01

Owner answered "yes" to all four recommendations:
- P18 Availability: "Request pickup" works only when the playground runs with
  synthetic submission (its simulated company holds the orders); otherwise the
  button is disabled with a short explanation.
- P19 Repeat: after a request is sent or cancelled, the button starts a new request
  listing whatever the company still reports awaiting pickup, even orders from an
  earlier request. Playground behaviour only, labelled as such; the real
  repeat-request policy stays open.
- P20 Ports: the new version starts on a new port; running playgrounds and their
  sessions are not changed.
- P21 Acceptance: scripted-model host tests (button start, held reason, exactly one
  notice on confirm, nothing on cancel, website-order and collected controls), one
  live smoke run with the real model (create order, request pickup, add a note,
  confirm, check the notice), then the owner tries it in the browser. Model
  understanding was measured in S3-2.

## Playground cleanup — owner, 2026-11-01

- P22 Cleanup before S3-3 (owner: "do your suggestion"). Done in workspace: the
  playground README's dated preview sections moved unchanged to
  `experiments/intake-playground/HISTORY.md`; the README is now a short current
  guide. Finished preview/probe folders and screenshots in ignored
  `scratch/intake-playground/` were deleted; `usage.sqlite3` (intake ledger) and
  `debug/` kept. No playground was running. Found and fixed during the check: two
  playground tests still expected database schema 5, but S3-1 (`0aae772`) moved it
  to 6; they now use the application's `SCHEMA_VERSION` (78 pass again).

## S3-3 result — 2026-11-01

Built in the workspace playground only; application code unchanged (`0c5c3c8` only
drops the playground from the pickup doc's gap list).
`experiments/intake-playground/pickup.py` wires the button, test controls and
inspector to the S3-2 `PickupConversation`, the playground's simulated company and
recording messaging; the playground merchant has the invented pickup profile (P15).
Interpretation of P18: the button also needs `--live`, since the conversation needs the
model; without either option it is disabled with the reason. Pressing the button while
a request awaits confirmation starts a fresh one and drops the unconfirmed one unsent.
Checks: 7 new scripted host tests (held with no orders and no model call; intake order
sent once with labelled note; cancel sends nothing; website order, mark collected and
repeat requests; unavailable modes; cost tally; HTTP routes and token), 85 playground
tests and 54 offline checks pass. Live smoke run on port 8800: invented intake order
created (`SIM-…-000001`), pickup requested, "I also have 2 more boxes, they will be
ready after 4pm" became extra_packages and ready_time notes, "yes send it" confirmed;
exactly one notice reached `synthetic:fixture-branch-manager` with the order and both
notes; two model calls, $0.00039518 reported. The controls and the back button were
checked in the browser. Owner browser try-out (P21) is pending.

## Open

- P4 merchant-facing wording, timing and promises (deferred by owner).
- Repeat requests: if an order already appeared in an earlier sent request but the
  company still reports it awaiting pickup, include it again or not?
- Several pickup locations per merchant. (Extra packages and merchant confirmation
  are handled in S3-2 as labelled notes and a required confirmation.)
- Operation routing from the company menu (P7); the playground button (S3-3) only stands in for it.
- Expiry of unconfirmed conversations; saving them across restarts.
- T008 company capabilities.

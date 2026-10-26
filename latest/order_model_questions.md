# Order model questions and decisions

Questions 14–100 replace the earlier versions. Answers and the proposed field definition are recorded below. Answer yes, no, or undecided; a question is not an agreed requirement. Company API facts require confirmation from Talabetak.

Questions 1–13 are recorded in implementation_plan.md. Question 7 remains open as T001 in questions_for_talabetak.md. Each deployment serves one company; company selection is deployment configuration. Single-order and batch-order paths are required, and each order draft has a unique WASEL ID. Pre-submission information is distinct from the official company order. Real WhatsApp/LLM calls belong in workflows; object construction and exact validation run locally.

## Merchant and source

14. Must each individual order belong to exactly one merchant?
15. Must the merchant be identified before WASEL accepts order details into the intake workflow?
16. Should WASEL determine merchant identity from a verified account or staff selection, rather than trust a name in message text?
17. Should authorized warehouse staff be able to enter orders on a merchant's behalf?
18. Should merchant identifiers be stored as text to preserve leading zeros?
19. Should an optional merchant order reference be supported?
20. Should each order record whether it came from WhatsApp, the portal, or warehouse entry?

## Customer

21. Must the customer's name be present before submission?
22. Is one full-name field sufficient?
23. Should names accept Arabic, Latin, and mixed scripts?
24. Should leading and trailing spaces be removed from names?
25. Should repeated spaces inside names be reduced to one?
26. Should names made entirely of digits be rejected?
27. Should an optional shop or business name be separate from the customer's name?
28. Should customer email be excluded from the initial model?

## Phone

29. Must a customer phone number be present before submission?
30. Should one optional alternative phone number be supported?
31. Should the originally entered phone number be preserved alongside its normalized form?
32. Should normalization remove spaces, hyphens, and parentheses?
33. Should an international prefix written as 00 be normalized to +?
34. Should local numbers use the delivery country's configured dialing code?
35. Should international customer numbers be allowed for deliveries inside Lebanon?
36. Should accepted phone-number countries and formats come from company configuration?
37. Should an invalid primary phone number block submission even when the alternative is valid?
38. Should ordinary order intake avoid requiring the customer to verify their phone with a one-time code?

## Address and geography

39. Should the original address text be preserved?
40. Should the clarified address be stored separately?
41. Should addresses support Arabic, Latin, and Arabizi text?
42. Should locality or town have its own field?
43. Should street have its own field?
44. Should building have its own field?
45. Should floor have its own field?
46. Should landmark have its own field?
47. Should delivery instructions have their own field?
48. Should Lebanon be the configurable default delivery country for the first deployment?
49. Should optional coordinates be supported, requiring both latitude and longitude together?
50. Should a supplied map link be preserved separately from coordinates?
51. Should unresolved geographic ambiguity block submission?
52. Should a confirmed delivery zone be required before submission?
53. Should branch and route requirements come from company configuration?
54. Should the user confirm an address correction that changes the delivery locality?

## Money and parcels

55. Should COD mean the total amount the driver must collect from the recipient?
56. Must the collection amount be specified before submission, including an explicit zero when nothing is due?
57. Should zero collection amounts be allowed?
58. Should negative collection amounts be rejected?
59. Must currency be explicit even when the amount is zero?
60. Should USD and LBP be the only initially supported currencies?
61. Should amounts with unsupported decimal precision be rejected rather than silently rounded?
62. Should a delivery fee, when supplied, have a separate field from the total collection amount?
63. Should the maximum allowed collection amount come from company configuration?
64. Should one order support multiple physical parcels going to the same recipient and destination?
65. Should parcel count default to one when omitted?
66. Should an optional parcel description be supported?
67. Should an optional total parcel weight in kilograms be supported?
68. Should an optional fragile-handling flag be supported?
69. Should an optional preferred delivery date be supported?
70. Should an optional preferred time window be supported as a request rather than a guarantee?

## Single-order validation and confirmation

71. Should WASEL report all currently detected validation problems together?
72. Should validation distinguish submission-blocking errors from nonblocking warnings?
73. Should a user explicitly confirm the final order summary before submission?
74. Should authorized warehouse staff be allowed to provide that confirmation for a merchant?
75. Should confirmation record who confirmed and when?
76. Should changes to order details after confirmation require confirmation again?
77. Should a correction made by the LLM be visible in the summary before confirmation?
78. Should submission retries reuse a stable identifier so that the same order is not created twice?
79. Should WASEL check whether an order was created after a submission timeout before attempting creation again?
80. Should editing an already submitted order use a separate amendment workflow?

## Batch intake

81. Should each batch receive its own WASEL identifier in addition to the individual order identifiers?
82. Should a WhatsApp batch be able to span several messages?
83. Should the user explicitly indicate when they have finished adding orders to a batch?
84. Should spreadsheet or CSV upload be included in the initial batch scope?
85. Should each batch be restricted to a single merchant?
86. Should users be able to edit one order without re-entering the rest of the batch?
87. Should users be able to remove an order from a batch before submission?
88. Should the batch summary show validation problems separately for each order?
89. Should one explicit confirmation be able to approve all ready orders shown in a batch summary?
90. Should users be able to confirm selected orders from a batch?
91. Should valid, confirmed orders be submitted while other orders in that batch still need correction?
92. Should successfully submitted orders remain submitted if another order in the batch fails?
93. Should retrying a batch target only orders that have not already succeeded?
94. Should WASEL flag likely duplicate orders within a batch for user review?
95. Should company configuration set the maximum number of orders per batch?

## Traceability and testing

96. Should every draft record creation and last-update timestamps in UTC?
97. Should drafts reference source messages while full conversations remain in separate conversation records?
98. Should edits retain a history of who or what changed each field?
99. Should repeatable local tests cover model rules alongside separate live WhatsApp and LLM integration tests?
100. Should I present the resulting field definitions and unresolved decisions for your review before implementing the model?

## Recorded answers

These answers supersede the pending status above. Customer answers 21–28 and phone answers 29–38 are tentative pending Talabetak's exact contract. A question mark or qualified answer is not approval of a proposed default.

| Questions | Answer or qualification |
| --- | --- |
| 14 | Yes, one merchant per order. |
| 15–16 | Merchant is already identified from credentials/account records before talking to the agent; do not ask for identity. |
| 17 | Staff enter under their own data-entry credentials, never the merchant's credentials. |
| 18 | Delegated to implementation: store internal merchant identifiers as text; adapters handle external representation. Merchant identity still comes from trusted authentication. |
| 19 | Use the delivery company's official order number as the operational reference. No merchant-specific reference field initially. Keep the WASEL draft ID for pre-submission tracking. |
| 20 | Yes, retain source channel. |
| 21–24 | Yes: required full name, Arabic/Latin/mixed scripts, trim outer spaces. |
| 25 | No: preserve repeated internal spaces. |
| 26 | Tentative yes to rejecting all-digit names (user: "ig"). |
| 27 | User doubts this field exists in Talabetak's contract; await contract. |
| 28 | Yes, exclude email initially. |
| 29–30 | Yes, required primary phone and optional alternative. |
| 31 | Accepted: store the usable phone on the order; preserve original input through source references and edit history rather than duplicate phone fields. |
| 32 | Use Lebanese format for Lebanese numbers; include country code for non-Lebanese numbers. Use portable, country-aware parsing/normalization; company adapters handle company-required output formats. Add a country code only from known context; ask when an international country is unknown. |
| 33 | Yes, normalize 00 prefix to +. |
| 34 | Country codes can be added automatically; only do so when country is known, not guessed. |
| 35 | Yes, permit international numbers. |
| 36 | Use portable country-aware phone validation in the core-facing service, with deployment policy and adapter formatting. Keep Talabetak-specific formats out of the core. |
| 37 | Yes, invalid primary phone blocks even if alternative is valid. |
| 38 | Yes, no customer verification during intake. |
| 39–41 | Yes, preserve original and clarified address; support Arabic/Latin/Arabizi. |
| 42 | Locality is derived after localization, not a required input field. |
| 43–47 | Street, building, floor, landmark, and delivery instructions stay in address text, not separate entry fields. |
| 48 | Yes, default country Lebanon. |
| 49 | No coordinate fields in this order model. This does not prohibit internal geo-provider coordinates. |
| 50 | Yes, preserve map link separately. |
| 51 | Geographic ambiguity does not block intake/submission; flag it for operations during route splitting. |
| 52 | No required confirmed zone before submission; derive it from address. |
| 53 | Accepted: derive routing using deployment-specific company configuration. |
| 54 | Accepted: routing classification stays internal; substantive destination/address changes are visible in the final confirmation summary. |
| 55 | Superseded by clarification: merchant supplies order price excluding delivery charge. Keep order price, delivery charge, and final receipt total distinct. |
| 56–58 | Yes: order price explicitly supplied, zero allowed, negatives rejected (price excludes delivery charge per later clarification). |
| 59 | Accepted: zero amount does not require an explicit currency choice. For a nonzero amount, use a known merchant/company currency default and display it in confirmation; ask if no default is known. |
| 60 | Yes, USD/LBP initially. |
| 61 | Accepted: preserve exact entered precision until the company rounding rule is known; do not silently round. Receipt/API rounding remains an integration contract question. |
| 62 | Confirmed: order price excludes delivery charge; charge is added automatically when printing the receipt. Rate source, calculator owner, currency handling, and API/printing contract remain to verify with Talabetak. |
| 63 | Yes, company-configured monetary limit; verify whether the external limit applies to order price or final collection under T004. |
| 64 | Confirmed: one order may contain multiple parcels for the same recipient/destination; two boxes can be one order with parcel_count=2. |
| 65–70 | Yes: count defaults to one, optional description/weight/fragile/date/time window. |
| 71–73 | Yes: report all current issues, separate errors/warnings, explicit final confirmation. |
| 74 | Clarified: data-entry staff confirm staff-entered orders under their own credentials. Merchant-entered orders can be confirmed only by that merchant. |
| 75–79 | Yes: record confirmer/time, reconfirm edits, show LLM corrections, stable retry key, reconcile timed-out submissions before another create. |
| 80 | Undecided; ask Talabetak about post-submission amendments (T003). |
| 81 | No batch entity or batch ID; record individual orders only. |
| 82–94 | Yes to each: multi-message intake, explicit completion, spreadsheet/CSV intake, one merchant, per-order edits/removals/errors, whole or selected confirmation, partial submission, preserve successes, retry only unresolved failures, duplicate warnings. |
| 95 | Maximum 10 orders per intake batch. |
| 96–100 | Yes: UTC timestamps, message references separate from conversations, field edit history, local plus live integration tests, review field specification before coding. |

## Approved fields and first implementation

The user approved the field set and authorized implementation. `CanonicalOrderDraft` now implements the intake snapshot. The separate `GeoResolution` result contract was subsequently implemented on 2026-10-23; address reasoning and routing workflows remain future work. Company-specific customer/phone requirements remain provisional. OrderCaseFile and its confirmation/submission record contracts were subsequently implemented on 2026-10-23; lifecycle and batch workflow execution described below remains future work. See `Architecture.md` for the implemented contracts and boundaries.

- Identity and provenance: `draft_id`, text `merchant_id` from trusted context, `created_by` identifying the merchant or staff actor, `entry_mode` (merchant or data entry), `source_channel`, source message/request references, UTC creation/update times.
- Tentative customer data: `customer_name`, `customer_phone`, optional `alternative_phone`. No separate merchant reference initially; use the company order number after creation. Preserve original phone input via source references and edit history. No customer email or separate business-name field initially, subject to the contract.
- Address: original address text, clarified address text, optional map link; internally derived locality and geo-resolution outcome. Street/building/floor/landmark/instructions remain in address text. No coordinate fields in this order model. Unresolved routing is an operations flag, not an intake blocker.
- Money: `order_price` excluding delivery charge and `currency` (USD/LBP initially). Preserve exact decimal values. Resolve nonzero currency from explicit input or known merchant/company default; otherwise ask. Zero does not require a currency question. Delivery charge is computed automatically at receipt printing, separately from entrant-supplied price; verify the calculation/printing contract under T004.
- Parcel details: optional description, weight in kilograms, fragile flag, preferred date/time window. Include positive integer `parcel_count`, default 1; one order can contain two or more parcels.
- Lifecycle records: per-order confirmation with actor/time/revision and entry authority (merchant or data-entry staff), edit history, validation issues, stable submission retry key, company order ID after successful submission. The implemented OrderCaseFile links the immutable draft to optional OrderConfirmation/OrderSubmission records; the official company number sits on the case so company-owned creation needs no invented WASEL history. Immutable submitted core inputs and a request UUID are separate from the logical draft UUID. Workflow execution and retained history remain unimplemented. Staff confirm staff-entered orders; only the owning merchant confirms merchant-entered orders. Post-submission amendment remains pending T003; the latest confirmation clarification does not decide amendment APIs.
- Batch intake is a workflow over up to 10 individual orders for one merchant, not a persisted batch model. Conversation/workflow state must retain enough per-order context to resume multi-message intake and retries; it does not create a batch business record.

## Geographic result clarification — 2026-10-23

The subsequent GeoResolution discussion supersedes proposals for separate geographic/routing statuses or resolved routing without locality. One overall status is used. Resolved requires derived locality, branch, and route; unresolved and technically failed results retain supported partial information, require reason codes, and remain nonblocking. Locality is a named area, not a map pin. The result sits beside the draft and references its identity and address-input fingerprint. Original/clarified address and map link remain on the draft. Country context is configurable, with no core default. Company mappings and rules stay outside the core. See the completed GeoResolution increment in `implementation_plan.md` and the implemented contract in `Architecture.md`; actual address reasoning remains future work and must handle semantic differences between address wording and company area definitions.

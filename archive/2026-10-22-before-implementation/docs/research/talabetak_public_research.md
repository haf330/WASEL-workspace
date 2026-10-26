# Talabetak public research for Wasel

Research date: 5 October 2026, Lebanon time. Purpose: prepare the professor meeting and identify what must be learned before adapting Wasel to Talabetak's existing operation.

## How to read the evidence

This is public-source research, not an operational audit. **Observed** means a public page or indexed first-party page exposes that information. **Company claim** means Talabetak says it offers something; this does not verify service performance or current deployment. **Inference** means a design implication drawn from the evidence. No one was contacted, no forms were submitted, and no private accounts or shipment records were accessed.

Several live requests to talabetak.com failed with timeouts or HTTP 500/503 responses. Its first-party content was accessible through search-engine indexing, typically labelled as crawled one or two months before this research. Accordingly, descriptions below establish what the public website says, not that every form currently works. Fetch failures alone do not establish that the company or its system is offline.

## Company and service profile

Talabetak's homepage describes a Lebanese domestic courier serving individuals and businesses, established in 2020 by four partners in response to pandemic-era needs. It lists five regional branches: Beirut, Bekaa, North, South, and Mount Lebanon. Advertised services include door-to-door delivery, convenient collection, tailored packaging, storage, and online tracking. An embedded collection form asks for readiness time, COD, currency, name, pickup city/address, telephone, and package count. Some sections contain placeholder copy, including food/grocery delivery and 24/7 service headings; those headings should not be treated as confirmed offerings or service commitments. The form indicates relevant data concepts, but its functionality and exact interpretation are unverified. [Talabetak homepage](https://talabetak.com/)

A short company post dated 29 November 2023 describes parcel transportation from collection to drop-off. It does not document the intermediate warehouse or branch-transfer sequence. [Talabetak delivery announcement](https://talabetak.com/2023/11/29/talabetak-delivery/)

The services archive contains an announcement dated 21 March 2024 for an upcoming Zouk Mikael branch. This proves an announcement existed; it does not establish when the branch opened, whether it remains active, or whether it increased the five-region footprint. [Official services archive](https://talabetak.com/category/services/), [official blog](https://talabetak.com/our-blog/)

## Public customer interfaces

| Interface | Public evidence | What it does not establish |
|---|---|---|
| Tracking | A tracking page exposes a tracking-ID input and Track control. A 24 November 2023 announcement advertises website shipment progress from collection to delivery and refers to account login. | Actual status vocabulary, refresh delay, location precision, events returned, account permissions, or whether lookup works today. [Tracking page](https://talabetak.com/track-your-order/), [tracking announcement](https://talabetak.com/2023/11/24/track-your-orders-online-now/) |
| Quote request | The indexed quote form asks for origin/destination city, width/height/length, and email. It displays size labels with $3, $9, $12, and $15 amounts. | Current valid tariffs, size thresholds, distance/weight rules, taxes, return fees, COD fees, or negotiated merchant pricing. Indexed form text may include all conditional results simultaneously. Confirm prices directly before using them. [Quote form](https://talabetak.com/quoting/) |
| Recruitment | An application page collects contact information, address, desired position, and CV. | Hiring status, open roles, team size, or organizational structure. [Application page](https://talabetak.com/apply/) |

The tracking announcement predates the current project by almost three years. It is evidence that shipment visibility was already part of the advertised service, so Wasel should not be framed simply as introducing tracking. [Tracking announcement](https://talabetak.com/2023/11/24/track-your-orders-online-now/)

## Public business contact channels

The footer of the tracking and recruitment pages publishes:

- Address: Al Hadath – Saint Thérèse, Beirut, Lebanon.
- Email: info@talabetak.com.
- Mobile: +961 81 774 285.
- Landline: +961 5 471 925.
- Social labels: @talabetak.delivery and Talabetak Delivery.

These are website-published business channels, not verified current availability. No contact was attempted. [Tracking page](https://talabetak.com/track-your-order/), [application page](https://talabetak.com/apply/)

## People and historical operational context

Two public self-authored LinkedIn profiles affiliate Hussein El Hajj and Ayman Sheet with Talabetak. The accessible indexed profile text does not establish their titles, ownership stakes, authority to approve integrations, or involvement in the similarly named shopping app. Treat them as possible introductions to validate with the professor, not verified owners. [Hussein El Hajj profile](https://lb.linkedin.com/in/hussein-el-hajj-7a0b6082), [Ayman Sheet profile](https://lb.linkedin.com/in/ayman-sheet-6968a922)

A public Bayt profile by Chirine Ghorayeb describes a Talabetak Delivery branch-manager role in Tyre from January 2021 to January 2022: supervising four staff, scheduling logistics/deliveries, handling complaints, inventory, reporting, and budgeting. This is an individual historical account, not a current company process specification. It suggests branch-level coordination is worth investigating but cannot determine today's team size or workflow. [Historical branch-manager profile](https://people.bayt.com/chirine-ghorayeb-87010046/)

Third-party people aggregators offered ownership claims, but these were not used to establish ownership. We have not verified the legal entity, registration number, current directors, or a common owner with Talabatak shopping/food apps.

## Implications for Wasel: hypotheses to validate

1. **Collection coordination is plausible.** A readiness time and package count could support investigating unready collections, changed pickup instructions, or mismatches between expected and collected packages. These are candidate scenarios, not documented Talabetak incidents.
2. **Branch and storage coordination deserve investigation.** Regional coverage and advertised storage make warehouse-related work plausible, but they do not prove that every delivery passes through a warehouse or that branch-transfer events exist.
3. **COD may matter.** The public collection form makes COD and currency relevant interview topics. It does not define cash settlement, exchange rates, reconciliation, or permissions for changing amounts. Start outside financial modifications unless a validated use case requires them.
4. **Basic tracking is already advertised.** The useful agent contribution should be resolving ambiguous cases and maintaining follow-up, with current systems continuing to own shipment state.
5. **Operational pain remains unknown.** Nothing retrieved establishes the frequency of failed attempts, lost packages, complaints, slow responses, incorrect statuses, or cost of manual coordination. Interviews and representative cases are necessary to select the project scope.

These are inferences from the evidence above, not additional company claims.

## Missing information to request

| Area | Evidence needed from professor/company |
|---|---|
| Identity and sponsorship | Confirm the exact legal/business entity; who sponsors the project; whether an introduction covers both operational staff and software provider. |
| Shipment lifecycle | A walkthrough of one collection, one successful delivery, one failed attempt, and one return; actual statuses, identifiers, branch handoffs, and who changes each record. |
| Persistent cases | Anonymized examples involving delayed replies, multiple participants, conflicting records, or handoffs between shifts/days. |
| Existing automation | Current tracking, notifications, dispatch, rescheduling, exception queues, and what still requires staff judgment. |
| Communications | Actual channels used with merchants, recipients, drivers, and branches; whether messages and notes can be exported or accessed with authorization. |
| Technical access | System vendor, available API/export/webhook documentation, test tenant, API licensing, allowed actions, and who can approve access. |
| Business rules | Retry limits, cancellation/return rules, warehouse readiness checks, proof requirements, contact windows, and escalation responsibility. |
| Evaluation | Baseline handling time, unresolved-case age, repeated contacts, correctness of next actions, and realistic cases suitable for assessment. |

## Integration and app evidence

## Technical integration evidence added during consolidation

The public [merchant sign-in page](https://system.talabetak.com/clients/) identifies itself as Talabetak Delivery and credits System Tunes. It establishes a branded authenticated portal, not its internal schema, permissions, installed version, or available operations.

[System Tunes' delivery-product page](https://info.systemtunes.com/delivery-system/) advertises tracking, signature/photo proof of delivery, dispatch and scheduling, late-order handling, merchant ordering, Shopify/WooCommerce/Magento integrations, notifications, and light accounting. Its Pro plan lists an API add-on. These are vendor product claims, not a verified list of Talabetak's enabled modules. The vendor publishes info@systemtunes.com and +961 70 831 833. No public API contract, webhook specification, sandbox, or Talabetak entitlement was found in the searches performed.

[Etijara's features page](https://etijara.app/features) names Talabetak as a last-mile integration alongside Shopify and WooCommerce. This is Etijara's own integration claim, without a tested connection or Talabetak-side confirmation. Its general REST API/webhook claims do not establish a public Talabetak API.

The [System Tunes Google Play catalog, linked from Quickest](https://play.google.com/store/apps/details?hl=en&id=com.systemtunes.quickest) links an Android Talabetak app at package `com.systemtunes.talabetak`. The destination could not be retrieved by the research browser; that does not establish removal or availability in a particular region.

The [privacy policy linked by the Talabetak driver iOS listing](https://systemtunes.com/app_privacy/) describes driver locations, contact, device and order-related information. The [App Store listing](https://apps.apple.com/lb/app/talabetak-delivery/id6483004208) declares no data collection. These public statements are inconsistent; neither establishes actual technical data flows. Obtain a data-field inventory before selecting project inputs.

### Distinguishing similarly named applications

The [Talabatak shopping app](https://play.google.com/store/apps/details?id=com.talabatakapp.app) lists Meraky Development s.a.r.l and links talabatakapp.com, whereas the courier's merchant portal credits System Tunes. This establishes different public software-provider attribution, not different ownership. Common ownership of the courier and shopping service remains unconfirmed. The shopping site's research-browser result displayed a suspension page; no conclusion about the shopping service's operational status follows.

### Consequences for Wasel — proposed design, not company facts

1. Keep the persistent operations-agent architecture, but treat Talabetak as authoritative for shipment/order state.
2. Introduce an adapter exposing only documented, authorized reads and actions. Store investigation history, source references, waits, ownership and deadlines separately.
3. Obtain the real status vocabulary and transition rules before mapping our collection/warehouse/delivery model. Warehouse services alone do not prove every order passes through a warehouse.
4. Prefer the vendor-supported API if accessible. If unavailable, evaluate exports/read-only access and a recommendation workflow. Preserve a simulated adapter for repeatable evaluation.
5. Start with one operator-validated exception workflow. Failed deliveries, pickup-readiness uncertainty and missing handover evidence are hypotheses to investigate, not documented Talabetak deficiencies.
6. Establish how the agent detects concurrent dispatcher edits, duplicate events, delayed replies and failed writes. Query versions and revalidate before consequential actions where the integration supports it.
7. Avoid expanding the first slice into COD settlement or broad accounting. If cash fields affect a selected case, read and preserve them without assuming authority to alter balances.

### Specific evidence to request at the next meeting

- Introduction to an operations manager/dispatcher and to the person managing System Tunes integration.
- A walkthrough of a normal order and three difficult cases, with timestamps and actual actions.
- An anonymized order export showing identifiers, statuses, branch, driver, attempts, notes, evidence and relevant cash/currency fields.
- Current software modules, API entitlement, documentation, allowed actions and a test environment.
- Who updates each field; which messages live outside the system; and which actions require participant agreement.
- Current follow-up and escalation rules, return handling, evidence requirements and human handback.
- Baseline handling time, contacts per case and resolution criteria; confirm what is actually measurable.
- Agreement on a fallback prototype if direct integration is unavailable.

### Research coverage and limits

Searches covered courier services/history/branches, tracking and quote pages, merchant login, published apps, software-provider offerings, integration claims, public affiliation/ownership leads and policies. No accounts were created, forms submitted, private orders queried, or people contacted. Failed live fetches and indexed pages are recorded as access limitations, not proof of business inactivity. Public marketing and store descriptions establish advertised capabilities, not production performance.

### Published courier iOS apps

- [Talabetak Delivery](https://apps.apple.com/lb/app/talabetak-delivery/id6483004208), app ID 6483004208: described as a driver application with pickup/drop-off details, item information, client instructions, performance metrics and configurable settings. English and Arabic are listed. Developer: Mohamad Awada; System Tunes attribution appears in the listing. These are publisher descriptions, not tested features.
- [Talabetak App Delivery](https://apps.apple.com/lb/app/talabetak-app-delivery/id6756938865), app ID 6756938865: described as order-management software, with the same developer and System Tunes copyright. The indexed Lebanon listing shows version 1.1.13 dated 31 August and an initial release dated 27 December 2025. Its description does not identify whether the intended user is a merchant, dispatcher or driver, or explain whether it replaces the older app.

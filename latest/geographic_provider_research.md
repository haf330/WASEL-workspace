# Stage 1 geographic evidence provider research

Research date: 2026-10-27. Official sources only. No API calls, account changes, paid usage, credentials inspection, or product implementation. Provider choice remains a proposal.

## Recommendation

Investigate **Google Maps Grounding Lite first**, rather than assume ordinary Places Text Search plus ad hoc Maps-page parsing is sufficient. Provisional fit: **7/10**. It has explicit LLM grounding support and an official short-link resolver. Important gaps remain: country verification, bounded result handling, evidence retention, LLM data handling, and Lebanon performance. The score is an engineering judgment, not measured quality.

Do **not** choose the public Nominatim service for WASEL's customer-address resolver. Its public-service policy conflicts with this use case in several ways below. Commercial or self-hosted OSM services are different candidates and need separate review.

## Google candidates

- **Places Text Search (New):** supports free-text place/address search. `regionCode` affects formatting and can bias results; it is not a country filter. `locationRestriction` uses a rectangle and is documented for categorical queries, not geopolitical queries. A country's bounding rectangle is not its border. WASEL must independently check country evidence and must not label a biased query as country-enforced. [Text Search](https://developers.google.com/maps/documentation/places/web-service/text-search)
- **Geocoding v3:** `components=country:LB` is a documented country restriction. Route, locality and administrative-area components influence results but are not enforced filters. Partial matching can occur, and ambiguous queries need not return all alternatives. This is address evidence, not a complete ambiguity detector. Do not transfer v3 behavior automatically to the newer v4 API. [Requests](https://developers.google.com/maps/documentation/geocoding/guides-v3/requests-geocoding), [FAQ](https://developers.google.com/maps/documentation/geocoding/faq)
- **Maps URLs:** the documented URL API launches Google Maps; it is not a general server-side address extraction API. Search URLs can contain a query, coordinates or Place ID. A map-view `center` is a viewport center with no marker, not proof of the intended destination. [Maps URLs](https://developers.google.com/maps/documentation/urls/get-started)
- **Official Maps Tools Resolution API:** accepts standard Google Maps place URLs and `maps.app.goo.gl` short URLs and resolves them to Place IDs. General query URLs and links without one unique place are unsupported. Text resolution expects a specific name/address, not a category or generic chain. Supports batches up to 20 with per-item failure reporting. It does not establish support for every dropped pin, directions link, legacy short domain, Apple Maps or Waze link. [Resolution API](https://developers.google.com/maps/ai/grounding-lite/resolution-api)
- **Grounding Lite search:** returns a generated summary, associated places, IDs, coordinates, source links and attribution. Its documented input has country/region formatting and circular location bias, with no hard country restriction or result-count parameter shown. Country-confirmation evidence and safe truncation to five findings therefore need verification. The summary is generated evidence and must not be treated as independent verified company truth. [Search reference](https://developers.google.com/maps/ai/grounding-lite/reference/mcp/search_places)
- **Lebanon:** Google's coverage table marks geocoding available with good quality. This does not verify informal Lebanese address wording, Arabic/transliteration, border cases, company locality definitions or Grounding Lite performance. These need real evaluation. [Coverage](https://developers.google.com/maps/coverage)

## Setup and cost

Grounding Lite normally needs a Cloud project, billing and service enablement. Its docs also mention a no-cost demo key for testing/prototyping; eligibility and limitations were not tested. Resolution API calls are documented as no-charge under Text Search Essentials IDs Only. Grounding Lite requires compatible LLM data handling: Google content must not be cached, stored or used to improve the selected LLM. Sources must follow the supported generated content and be accessible within one interaction. **An OpenRouter ZDR label alone does not verify this condition**, because OpenRouter permits some in-memory prompt caches. [Grounding Lite setup and requirements](https://developers.google.com/maps/ai/grounding-lite)

Current global list: Geocoding has a 10,000 monthly free usage cap, then $5/1,000 at the first paid tier; Text Search Pro has 5,000 then $32/1,000; Maps Grounding Lite has 10,000 then $7/1,000. Actual billing depends on selected fields/SKU and account usage. Do not promise evaluation is free or rely on the obsolete general $200 monthly credit. No subscription is proposed. The user's **$10 total evaluation usage budget** must cover the selected evidence and LLM usage together. [Pricing](https://developers.google.com/maps/billing-and-pricing/pricing)

## Storage, output and LLM constraints

Places and Geocoding generally restrict storing/caching their content; Place IDs have an indefinite-storage exception. Displaying content requires Google Maps attribution, including when no map is shown. No cross-evaluation cache does not by itself settle whether saved evidence records, logs or case outputs are allowed. [Places policies](https://developers.google.com/maps/documentation/places/web-service/policies), [Geocoding policies](https://developers.google.com/maps/documentation/geocoding/policies)

The general terms restrict creating content from Maps content, including example restrictions on Places coordinates for point-in-polygon analysis and AI-model improvement/testing. Grounding Lite has an explicit exception for LLM grounded output with source links and a limited 30-day evaluation/display optimization cache permission. It still restricts extraction, alteration and AI-system improvement. **Unresolved:** whether WASEL's persistent locality/company assignment, evidence records and evaluation process fit the applicable permissions. Confirm this use before choosing the service; user approval cannot replace a provider permission. [General terms §3.2.3](https://cloud.google.com/maps-platform/terms), [Service terms §10](https://cloud.google.com/maps-platform/terms/maps-service-terms)

## Public Nominatim comparison

Nominatim supports free-text search and a hard `countrycodes=lb` filter based on OSM boundaries, plus result limits. These capabilities do not establish Lebanese address completeness or Google-link resolution. [Search API](https://nominatim.org/release-docs/latest/api/Search/)

The **public** service allows at most one request/second across the application, requires identifying requests and visible attribution, and prohibits submitting personal/confidential data. Repeated/bulk queries must be cached; repetitive uncached requests can be blocked. Its policy specifically requires geocoding-related services, including package/vehicle tracking, to run their own service. ODbL obligations also apply. This makes the public endpoint unsuitable here despite no API fee. See the policy directly before any proposed use. [Public Nominatim usage policy](https://operations.osmfoundation.org/policies/nominatim/)

## Decisions and verification still needed

1. Confirm permitted Google-content handling with the chosen LLM gateway/endpoint, case persistence and evaluation workflow. Otherwise select a provider with terms suited to these requirements.
2. Define supported Maps URL families explicitly; preserve unsupported links and report their limitations. Do not scrape Maps pages or claim arbitrary URL resolution.
3. Verify country evidence, result count handling and attribution against actual sanitized responses. Preserve uncertainty where country cannot be confirmed.
4. Confirm whether one WASEL connector may use several endpoints from the same provider. Do not silently add Geocoding/Places as extra calls outside the lookup budget.
5. Count URL resolution and follow-up detail/search operations within the accepted budget: four logical lookups, at most five findings, at most one transient retry per lookup, ten seconds per lookup and sixty seconds total. Multi-endpoint fan-out must not multiply these limits.
6. Real sanitized Lebanon cases must verify actual coverage, false confidence, failures, latency and cost. No paid calls are authorized by this research task.

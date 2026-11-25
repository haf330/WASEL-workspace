# M191 static WhatsApp pin intake

App `9aacbaf`. The WhatsApp bridge, service coordination and Google connector suites
passed all 69 offline tests. Ruff passed. The models, carrier and company were scripted
or simulated, with no Meta, Google or model calls in this run.

```sh
uv run pytest -q tests/integration/test_whatsapp_bridge.py tests/integration/test_service_coordination.py tests/unit/test_google_geographic_connector.py
```

## Before and after

The parser from app `63cbf51` returned `unsupported` for an invented native pin. The
signed Meta route sent the bridge's text-and-buttons note and stopped there. The same point
as a pasted URL already entered the text path with the driver, inbound ID and quoted message
reference. A before-and-after parser probe kept those fields fixed and confirmed that only
the native pin changed path.

The signed route now decodes coordinates as exact decimals and renders them as a Google Maps
search URL. The regular channel event carries the mapped sender, Meta message ID and
`context.id`. The normal service checks the receipt, attributes the text to a case or holds
it for clarification, and supplies attributed text to the next coordination wake. The
native message contributes the point. Its optional location label does not establish what
that point means. [Meta static location example](https://www.postman.com/meta/whatsapp-business-platform/documentation/wlk6lh4/whatsapp-cloud-api?entity=request-13382743-2309e8d8-c804-4053-a070-fc2d0371ba52)
[Google Maps URL syntax](https://developers.google.com/maps/documentation/urls/get-started)

## Signed fixtures

- When the driver has two open orders, replying to one WASEL question attaches the link
  to that order alone. The case and agent input retain the exact native point. The pasted
  version preserves its original query parameters and fragment. A Meta resend records
  one reply and starts no extra coordination wake.
- A bare native pin with two waiting orders stays on the driver's thread, linked to
  neither case, while WASEL asks which order the driver meant.
- Missing, malformed, nonfinite and out-of-range coordinates stay out of the case.
  The valid fixtures cover zero, a negative longitude, and more precision than a binary
  float can preserve.

The invented evidence fixture stores these replies in the same open case:

| Meta message ID | Sender and evidence | Exact case text |
| --- | --- | --- |
| `wamid.old-pin` | Driver. This is the attempted point, identified by the next driver message. | `https://www.google.com/maps/search/?api=1&query=33.891234567891230123%2C35.50123456789123` |
| `wamid.old-pin-context` | Driver, replying to the same WASEL question. | That is the old pin I followed. I called the customer and got no answer. |
| `wamid.confirmed-pin` | Merchant, reporting what the customer confirmed for the recorded address. The sender is the merchant. | The customer confirmed 12 Cedar Street, Beirut, at the blue door. `https://www.google.com/maps/search/?api=1&query=33.897654321%2C35.507654321` |

The fixture scripts the questions and verifies the original messages, case assignment and
attribution. Agent interpretation and relay require a live-model replay. In the earlier
two-try replay, WASEL asked the driver where they went and relayed the confirmed address in
both tries. In both, it asked the merchant before asking the driver to try the customer or
establishing that the driver could not reach them. The driver-first scorecard check passed
despite premature fallback. [Prior verbatim replay](../2026-11-25-m191-ask-where-2-tries/transcripts.md)

Proposed paid check, pending approval: two tries with invented replies through the
test bridge and the current coordination agent. Use a confirmed pin for the recorded
address in one try and a confirmed different address in the other. Check separately
whether WASEL asks the driver to try the customer, uses the merchant only when the driver
cannot get the answer, relays a same-address result with the exact link, and takes a
different address to the Branch Manager. Preserve the exact messages and report premature
fallback independently. Estimated total model cost USD 0.02–0.04. The earlier two tries
cost USD 0.0208.

The owner subsequently approved the two tries. [Live results and messages](../2026-11-25-m191-static-pin-live/results.md)

For Talabetak, obtain sanitized Frinzo events for a forwarded native pin and a pasted
link. Verify sender, inbound ID, quoted-message ID, coordinates or URL and resend behavior.
Confirm drivers can contact customers and whether the company record carries a confirmed
point alongside the street address. Live Meta test phones still need a native reply check.
[Talabetak questions](../../../../latest/questions_for_talabetak.md)

## Short-link decision

Keep capture and clarification as the default. A link alone cannot establish whether
the point was attempted, confirms a destination or changes the recorded address. Existing
public samples show that Google can produce Place IDs. Point fidelity and saved turns
remain unmeasured on controlled phone-generated shares.

| Phone-share control | Capture and clarify | What a future lookup would need to demonstrate |
| --- | --- | --- |
| Named place with a recorded map point and Place ID | Keep the link. Ask for the place or the link's role if it matters and is still unclear. | Return the intended place. Use a conflicting coordinate fallback to verify that a resolvable Place ID takes precedence. Count a saved turn only when the missing fact was the target and the sender already established its role. |
| Dropped pin with known coordinates | Keep the link. Ask for the exact point or request a native pin when needed. | Compare the returned point with the point saved before sharing. A nearby establishment or an address label alone is insufficient. |
| Broken or unresolvable short link | Keep what the person sent and request a new pin or address if needed. | Return unresolved and use the same clarification. The connector's mocked failure cases return no pin data. |

The offline probe confirms the current intake parser takes the coordinate fallback in a
URL containing both `query` and `query_place_id`. Google documents Place ID precedence
when the ID resolves. Before reusing the connector for coordination, check the precedence
with conflicting controls, compare dropped-pin point error with the original point, and
measure whether any clarification turn can actually be removed. If those checks support
it, propose a read-only call on an already attributed case message through the existing
connector. [Google Maps search parameters](https://developers.google.com/maps/documentation/urls/get-started#search-parameters)
[Google URL Resolution API](https://developers.google.com/maps/ai/maps-experience-agent-tools/resolution-api)

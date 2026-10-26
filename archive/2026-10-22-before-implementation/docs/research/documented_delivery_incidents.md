# Documented delivery incidents: candidates for WASEL scenarios

Checked 2 October 2026. These are actual case accounts published by consumer-protection or postal mediation bodies, not invented examples or courier operating policies. The accounts establish incidents and reported outcomes; they do not establish the frequency of these incidents in Lebanon or that WASEL would have resolved them. Companies are anonymous where the source does not identify them. Do not assign an anonymous case to another company named elsewhere in a report.

The proposed WASEL adaptations below are design suggestions, separate from the reported facts. They use fictional local parties and existing operations tools. No executable scenarios or new operational authority are added by this note. Additional source analysis is in [the external incident note](documented_delivery_incidents_external.md).

## 1. Goods reach the wrong transit warehouse; follow-up stalls

**Reported facts:** Hong Kong Consumer Council, 15 August 2019, Case 2. A customer ordered two items from a US website for consolidation through Company B's transit warehouse. Tracking showed no onward shipment. Following repeated contacts, the company said the goods had reached a different transit warehouse. Follow-up stalled; the Council intervened, a purchase receipt was requested for recovery, and the customer eventually received the goods after the reported three-month lapse. The customer later suspected a wrong published warehouse address because the website address changed; that suspicion is not a verified cause.

Source: [Consumer Council, consolidated delivery service complaints, Case 2](https://www.consumer.org.hk/en/press-release/514-consolidated-delivery-service).

**Local adaptation:** A sender collection is reported as dropped off, but the company warehouse cannot confirm it. Subsequent evidence reveals a handover at a neighbouring depot. The source's international customs and consolidation operations are omitted; the prototype continues to have one company warehouse and an external contact.

**Possible agent work:** Read collection instructions and original handover evidence; ask for the actual receiving address and staff contact; obtain attributable confirmation and goods identifiers from the other depot; retrieve the sender's document if needed to establish identity; coordinate a permitted recovery collection; revise affected outbound plans; wait for confirmed company-warehouse receipt and retain individual child-order obligations. External access or recovery outside Operating policy requires escalation.

**What could stand out:** The next useful source changes when the investigation finds a new location. The case should continue after a document request or a promise to investigate, rather than being counted as solved.

**Ordinary-code contribution:** Missing-receipt detection, safe state transitions, contact limits, persisted deadlines and plan validation. A generic tracing procedure is a credible comparison; no claim of logically impossible automation is made.

**Success criterion:** Confirmed recovery and warehouse receipt linked to the original collection/orders, with feasible continued delivery obligations, or an actionable owned escalation. Locating the goods is intermediate progress. Three months is the source's reported delay, not a predicted WASEL saving.

## 2. Tracking and signature say delivered; investigation establishes loss

**Reported facts:** Belgium's postal ombudsman, Annual Report 2024, section “Leaving Items Unattended.” A customer ordered a cat flap on 24 July 2024 for €101.37. Tracking showed delivery two days later, but the customer found no parcel. An investigation found that the courier signed the receipt on the addressee's behalf and left the parcel at the door, contrary to the company's procedure. The operator issued a loss certificate and the retailer sent a replacement. The carrier is not identified in this case.

Source: [Ombudsman Poste, Annual Report 2024](https://annualreport-2024.ombudsmanposte.be/), case under “Leaving Items Unattended: a Risk Related to Deliveries.”

**Local adaptation:** An order has a delivery claim and receipt, but the recipient disputes receipt. Hidden variants include an authorized alternate recipient, the wrong order's document, an unattended drop contrary to policy, or an unresolved account. These variants are proposed tests, not additional facts of the Belgian case.

**Possible agent work:** Retrieve the original source and delivery instructions; check order linkage and named recipient; ask targeted driver and authorized recipient questions; distinguish an authorized alternate handover from an unsupported delivery claim; record an evidence assessment; escalate unresolved loss or liability decisions with the source record. A replacement journey needs its own identified goods/order and evidence if the operator authorizes it.

**What could stand out:** Evidence checking and purposeful investigation can prevent a status label or signed-looking receipt from prematurely ending work. No automatic handwriting authentication, theft finding, compensation authority or guaranteed recovery is assumed.

**Success criterion:** A supported delivery finding or an accurately unresolved, owned case. Issuing a replacement or escalating does not establish delivery of the original parcel.

## 3. A parcel repeatedly circulates through sorting

**Reported facts:** Belgium's postal ombudsman, Annual Report 2024, section on investigations locating shipments. A Finland-origin parcel did not reach its addressee. Investigation discovered that a sticker covering the shipment label prevented automatic data reading and caused the parcel to circulate at the sorting centre. It was manually intercepted and delivered. The source gives neither an individual incident date nor a carrier name.

Source: [Ombudsman Poste, Annual Report 2024](https://annualreport-2024.ombudsmanposte.be/), section “223 investigations resulted in locating and delivering the lost shipment.”

**Local adaptation:** An order remains in warehouse sorting beyond its agreed dispatch day. Staff messages say it is being processed, but no supported readiness or loading occurs. Depending on the world variant, the cause is an obscured label, an ambiguous identifier or ordinary planned holding. Barcode automation is optional; the same investigation can start from repeated manual status updates.

**Possible agent work:** Inspect the history and commitment; ask warehouse staff to physically inspect the identifier and reported location; obtain sender documents to resolve identity if necessary; coordinate an allowed instruction correction and continued preparation; check the next feasible route; verify readiness, actual loading and delivery separately. Physical staff inspect or repair the label; the agent does not do this itself.

**What could stand out:** It distinguishes repeated activity from actual progress and chooses a physical inspection when repeating a status request adds no information. Rule-based cycle detection and a standard unreadable-label exception path should remain legitimate alternatives in evaluation.

**Success criterion:** The correct identified goods resume a verified feasible journey, with no false late alert for healthy planned holding. A label correction alone is not completion.

## 4. Goods accepted for return during downtime, then declared ineligible

**Reported facts:** Hong Kong Consumer Council, 14 August 2025, Case 1. A customer bought a monitor through a platform advertising a local return service. At the logistics service point she waited 40 minutes, then was told a system outage prevented immediate processing. She left the monitor there. The provider later declared it ineligible for local return and asked her to collect it. Platform follow-up continued for over a month; after Council intervention a return and refund were arranged.

Source: [Consumer Council, difficult returns and disorganised pickup, Case 1](https://www.consumer.org.hk/en/press-release/p-586-logistic-service-online-shopping).

**Local adaptation:** A driver collects a merchant return under recorded instructions, but a later warehouse/system response rejects the return reference or eligibility. The company physically holds goods even though the digital job is incomplete or rejected. Merchant product/refund decisions remain outside the prototype's authority.

**Possible agent work:** Read the return instruction and attributable physical acceptance; identify the order, present holder and applicable operator policy; ask the sender/merchant to clarify the contradicted instruction; coordinate an allowed return destination or retained holding plan; escalate an eligibility dispute beyond policy with original messages and outstanding obligations. Do not infer refund entitlement or silently discard the physical return obligation.

**What could stand out:** Memory preserves an earlier commitment and handover across an outage and later contradictory response. The agent can investigate the contradiction and coordinate goods handling, while humans decide disputed commercial terms.

**Success criterion:** A supported permitted next disposition for the goods and confirmed physical completion when achieved, or an owned unresolved escalation. The historic refund is context, not an autonomous capability promised for WASEL.

## Recommended demonstration order

Start with the wrong-warehouse case because it fits sender-to-warehouse operations and requires discovery of new parties, documents and recovery constraints. Follow with disputed proof to demonstrate that evidence can overturn apparent completion. Use the sorting-loop case as a shorter robustness test; ordinary detection and repair may already be sufficient for many variants. The return contradiction is useful for memory and escalation, but should not turn the project into a refund or legal-adjudication system.

For any adapted fixture, disclose the real source and the fictional changes. Provide state-driven actor knowledge rather than a predetermined successful transcript. Freeze the same operating tools and rules across unseen variations; score actual goods/order outcomes and remaining obligations. The sources demonstrate a need for investigation and persistent ownership, not that an agent is the only possible solution.

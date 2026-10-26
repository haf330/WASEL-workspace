# Documented delivery incidents: evidence and WASEL adaptations

Researched 2 October 2026. These are actual published cases from official postal ombudsmen, not invented carrier incidents. They concern Australia and Belgium; they establish that these operational failures occur elsewhere, not their frequency in Lebanon. Operators are unnamed where the source does not identify them.

**Important distinction:** the incident summaries describe source findings. Every proposed WASEL action below is an adaptation, not something the source says an agent did or could reliably do. An incident's complexity does not by itself prove an agent is preferable to a reusable investigation procedure.

## 1. A parcel repeatedly circulates because a sticker covers its label

**Documented facts:** The Belgian 2024 report describes a Finland-origin parcel circulating within a sorting centre because a sticker obstructed automatic label reading. Investigation led to manual interception and delivery. The exact incident date and carrier are unspecified. [Official report, Solutions → locating shipments](https://annualreport-2024.ombudsmanposte.be/)

**Proposed Lebanon adaptation:** A child order from a sender's collection batch has repeated warehouse-processing updates without a verified departure. Repeated timestamps alone do not establish the same cause as the documented incident.

**Rules already useful:** Detect repeated sorting stages without progress, check the planned dispatch day before declaring delay, open a case, and retain ownership. A known scanner failure could have a fixed manual-inspection recovery procedure.

**Possible agent contribution:** Read the underlying scan history; distinguish intentional holding from failed identification; question the last handler; request an inspection of the physical label; obtain sender identifiers when needed; reconcile the parcel with the correct child order. Then check feasible driver capacity and recipient availability before executing a policy-valid revised plan.

**Tools:** `read_case_context`, `read_related_operations`, `read_source`, `send_question`, `record_observation`, `read_availability`, `check_plan`, `execute_change_plan`, `request_wait`.

**Limit:** Someone must physically find and inspect the parcel. WASEL cannot fix a sticker digitally or infer parcel identity from a plausible description. A warehouse confirmation is physical evidence, not an approval gate.

**Good demonstration criterion:** Resolve identification and establish a supported handover while preserving all child-order quantities. Do not merely update tracking to look resolved.

## 2. Tracking says delivered, but the recipient has nothing

**Documented facts:** Mr H ordered a €101.37 cat flap on 24 July 2024. Tracking showed delivery two days later, but it was missing. Investigation found the courier had signed for the recipient and left it at the door contrary to procedure. A loss certificate enabled a replacement. Carrier unspecified. [Official report, Lost Parcels → Leaving Items Unattended](https://annualreport-2024.ombudsmanposte.be/)

**Proposed Lebanon adaptation:** A recipient denies receipt after a driver's completion message. WASEL retrieves the actual handover evidence and the delivery instructions instead of treating a tracking flag as sufficient proof.

**Rules already useful:** A delivery denial opens a dispute; required recipient evidence must be checked; contradictory proof prevents automatic case closure. Authentication and evidence requirements belong in code.

**Possible agent contribution:** Ask targeted questions about who received the parcel and where it was left; compare the sources with recorded instructions; investigate an alternate recipient or location if evidence introduces one; coordinate retrieval or permitted replacement-related work through company procedures. Request human handling of unresolved responsibility or compensation.

**Tools:** `read_case_context`, `read_source`, `send_question`, `record_observation`, `record_evidence_assessment`, `send_factual_update`, `escalate_case`.

**Limit:** No claim that the agent can identify a forged signature, establish theft, or decide legal liability. A loss certificate in this historical case is not a document WASEL may invent. The prototype should escalate any compensation decision outside its policy.

**Good demonstration criterion:** Avoid false completion and produce a clear evidence-backed next action, even when the parcel cannot be recovered. Human escalation can be correct without constituting autonomous delivery resolution.

## 3. A reported missing item does not establish courier fault

**Documented facts:** A recipient in Mons reported a missing memory card. Before/after photos, sorting-centre images, recorded weight and tracking supported intact transport. The mediator found the evidence favoured transport without issue. Exact date and carrier unspecified within the 2024 report. [Official report, Solutions → notice to postal user](https://annualreport-2024.ombudsmanposte.be/)

**Proposed Lebanon adaptation:** A multi-box child order is reported incomplete. The system must establish the intended item/box allocation and compare collection, warehouse and recipient evidence rather than accepting whichever stakeholder speaks last.

**Rules already useful:** Compare recorded quantities, require authenticated sources and preserve contradictions. A complete structured handover ledger can make much of the check deterministic.

**Possible agent contribution:** Decide which missing source can distinguish a packing mismatch, sorting discrepancy, partial delivery or recipient misunderstanding. Ask for the relevant label, packing list or handover record; revise the investigation when new evidence appears. Explain what is established and what remains uncertain.

**Tools:** `read_related_operations`, `search_history`, `read_source`, `send_question`, `record_observation`, `record_evidence_assessment`, `escalate_case`.

**Limit:** Intact external packaging does not universally prove contents were correct. The historical mediator's assessment is specific to that record; WASEL must not declare sender/recipient fraud. It also must not infer ten boxes mean ten orders.

**Good demonstration criterion:** Evidence-sensitive outcomes: a complaint may require further inquiry or escalation rather than automatic rerouting, replacement or blame.

## 4. A depot fails to respond while a return threat remains active

**Documented facts:** In a 2016 Australia Post complaint, a recipient received delivery and collection messages but reported neither delivery nor a card. Redelivery was denied and return threatened. Ombudsman involvement revealed the delivery centre had not responded to the contact centre; its manager apologised, promised monitoring and staff training, and supplied direct contact details. [Official April 2018 review, case study 2, printed p18 / PDF p21](https://www.ombudsman.gov.au/__data/assets/pdf_file/0025/82618/review-of-australia-post-complaints.pdf)

**Proposed Lebanon adaptation:** A recipient reports a failed delivery notice and asks for redelivery, but warehouse/dispatcher replies do not arrive before the planned return action. Avoid assuming the reported failure-to-attempt allegation is itself proven.

**Rules already useful:** Track unanswered requests, alert before policy deadlines and identify the responsible location. A structured retry-and-escalate procedure may be enough.

**Possible agent contribution:** Locate the right operational owner, investigate the actual access issue and available delivery alternatives, retrieve previous relevant cases, and arrange a feasible policy-valid next attempt if the evidence supports it. Recognise when a shared depot problem affects several orders instead of repeating identical independent contacts.

**Tools:** `read_case_context`, `read_related_operations`, `search_history`, `send_question`, `read_availability`, `check_plan`, `execute_change_plan`, `request_wait`, `escalate_case`.

**Limit:** The source does not specify the parcel's eventual disposition, so do not claim that redelivery or a prevented return was the documented outcome. The agent cannot override carrier policy or make an unresponsive depot act.

**Good demonstration criterion:** Keep the physical order and its next obligation owned, respect return policy, avoid repeated pointless messages, and escalate with the actionable record when necessary.

## Context and interpretation

The Belgian report also records 54 bpost complaints in 2024 involving a receipt scan followed by no trace; investigation did not recover those shipments. [Official report, Parcel Lost During Handover](https://annualreport-2024.ombudsmanposte.be/)

That is a useful warning about limitations: better investigation cannot guarantee recovery. It is a complaint count, not a parcel-loss rate and not a Lebanon estimate.

For a demonstration, incidents 1 and 2 offer the clearest contrast: a warehouse problem discovered through investigation and a supposedly finished delivery that still requires evidence reconciliation. Incident 3 ensures that the system does not always side with the complainant. Incident 4 exposes durable follow-up and ownership across non-responsive departments.

Testing should freeze a competent baseline's procedures and both systems' tools/policy before revealing held-out variations. Compare supported outcomes, false completion, contact burden, elapsed operational time, escalation quality and cost. Treat the above as candidate benchmarks, not proof of agent superiority.

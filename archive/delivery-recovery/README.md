# Agentic Delivery Recovery Platform

**Status:** Agreed design baseline for the Agentic Systems project. The overview below describes a proposed system; the linked documents distinguish agreed choices from unverified assumptions and open implementation details.

## Working model

The [functional model](docs/functional_model.md) records the decisions made so far, the provisional assumptions, and the questions intentionally left open. The overview below remains a short proposal, not a finalized specification.

The [agent design](docs/agent_design.md) records technical choices as they are settled.

The [technology stack proposal](docs/tech_stack_proposal.md) recommends a first implementation and lists choices to validate before committing to them.

The [design defense brief](docs/design_brief.md) summarizes the current system and the claims that still need evidence.

## The problem

A delivery company can track drivers and orders, but when a driver cannot finish a route, the dispatcher must quickly determine what remains undelivered, find another driver, arrange a parcel handoff, and keep customers informed. Much of the information arrives through informal messages and may be incomplete.

## The product

An operations room for a central dispatch team serving Lebanon. It manages drivers and parcels, creates and assigns routes, tracks deliveries, and shows incidents and parcel custody. Drivers report problems through a messaging interface such as WhatsApp, including text or voice notes in Arabic, English, or Arabizi. The system investigates the report and coordinates recovery.

## Proposed core scenario

A driver with several undelivered parcels reports that they cannot continue.

1. The system interprets the message, reads the live manifest for undelivered parcels, and asks for missing critical details such as the driver’s location and whether they are safe. It assumes the live manifest matches the parcels the driver has, so the driver is not asked for a routine recount.
2. It identifies replacement drivers using location, available capacity, existing deliveries, delivery time commitments, and the cost of a detour. Route estimates are treated as uncertain inputs to be checked, particularly in Lebanon.
3. It contacts suitable candidates in parallel. A driver's acceptance is provisional until the system confirms that the revised assignment is feasible. It may divide different orders among drivers, but keeps every parcel in the same order together.
4. The dispatcher reviews the recovery plan. If no feasible plan is accepted, the recovery incident is escalated for human handling.
5. Each receiving driver meets the original driver, physically takes a complete transfer batch, and records its parcel count and IDs in the app. The original driver confirms that record before custody changes. An incomplete or disputed batch changes no custody and is brought to the dispatcher.
6. The agent prepares updates to affected customers and senders. It may send a factual disruption notice after verifying the incident; a revised arrival time or new delivery promise requires an approved plan and a calculated ETA.
7. The system follows the incident until every affected order is delivered, has a dispatcher-approved reschedule, or is physically returned with confirmation, with no custody dispute remaining. A rescheduled order remains active in the delivery system.

## Why agents may be useful

The task is not simply finding the nearest driver. The system must work toward the goal of completing and accounting for the deliveries while information is incomplete and conditions change. It may need to question the original driver, consult several candidates, revise its plan after a refusal, coordinate changed customer commitments, and verify that the handoff occurred.

The first implementation uses one **incident agent** that investigates the report, contacts candidates, and constructs and revises recovery plans. It uses tools for route and capacity facts, while conventional software validates hard rules such as *one confirmed custodian per parcel*. A dispatcher approves consequential changes. Additional agents would need evidence of a benefit.

## Proposed project scope

Build one convincing end-to-end demonstration: a disrupted route, several remaining parcels, multiple candidate drivers, a revised plan, confirmed handoffs, and final order outcomes. Fleet and order data can be simulated. The everyday dashboard makes it a plausible operational app; the disruption demonstrates autonomy, communication, tool use, adaptation, and verification.

## Project materials

- [A0 poster draft](output/pdf/agentic_delivery_recovery_a0_draft.pdf)
- [Course PDF](./https:lms.aub.edu.lb:pluginfile.php:3642359:mod_resource:content:4:503N_798S.pdf)
- [Previous organizational agent network proposal](archive/organizational-agent-network/README.md)
- [Earlier NORA concept](archive/nora/README.md)

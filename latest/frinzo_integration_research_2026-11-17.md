# Frinzo: what it answers in the Talabetak questions

Checked 2026-11-17. Scope: official public Frinzo pages, without signing in,
contacting anyone, or making live integration calls. The owner remembers Talabetak's
CRM as “Frinzo”; Talabetak's account, plan and configuration were not inspected.

## Main finding

Frinzo narrows the WhatsApp questions. It advertises message-sending API access,
a shared inbox, chat ownership and reassignment, and interactive buttons/lists.
These are product claims, not a verified WASEL integration contract. The remaining
questions should ask for access and exact event/API behaviour, rather than ask
whether a shared inbox or assignment feature exists.

Direct page retrieval returned access restrictions or no readable content. The
findings below use search-indexed text of official pages, crawled about three to
five months before this check. No public developer reference or event payload
schema was found in the official-source searches performed. This is a limit of
this research, not proof that private documentation or a capability does not exist.

## Answers and limits

| Topic / current question | What the official source establishes | What stays open |
| --- | --- | --- |
| Q1: WhatsApp connection | Frinzo advertises API endpoints for sending messages and managing subscriber lists. Its FAQ advertises external workflow integration. [Homepage](https://frinzo.com/), [FAQ](https://frinzo.com/faq). | Talabetak's API entitlement, permission for WASEL, authentication, same-number connection, inbound message delivery, supported message types, error handling and limits. A separate number is not proven necessary or unnecessary. |
| Q2: staff ownership | Frinzo advertises assignments to users/departments, reassignment, and tracking which staff member handles a conversation. [Support management](https://frinzo.com/features-details/7). The shared inbox displays open/assigned chats. [Shared inbox](https://frinzo.com/features-details/12). | Whether WASEL can read assignment state or receive assignment changes; whether all staff-sent messages are delivered to WASEL, including WhatsApp Web messages; automated-reply pause/resume behaviour; Talabetak's handover policy. |
| Q3: incoming typing | No incoming customer typing signal was documented in the reviewed public sources. | Whether such a signal exists and is available to external systems. Lack of a public description does not establish that it is unsupported. |
| Q4: contacts and permission to message | The homepage advertises contact management and custom fields. [Homepage](https://frinzo.com/). | Whether driver, merchant, manager and branch contacts exist in Talabetak's account; whether WASEL can read them; allowed recipients, hours and frequency. Contact storage is not identity verification. |
| Q7: rejected cancellation | General inbound chat and automation are advertised. [Support management](https://frinzo.com/features-details/7), [FAQ](https://frinzo.com/faq). | How Talabetak represents a rejection, its reason and order number; whether it is a button answer, free text or separate system field; whether WASEL receives it; who returns the order to delivery. |
| Q9: company order updates | The FAQ advertises workflows triggered by events from external systems. [FAQ](https://frinzo.com/faq). | Whether Talabetak's order system emits events, their content and reliability, polling limits, status meanings and reasons. Frinzo workflow support does not establish a Talabetak order-history feed. |
| Q19: account permissions | Frinzo advertises team permissions and assignment. [FAQ](https://frinzo.com/faq). | Talabetak merchant/staff identity, merchant associations, order-confirmation rights, disabled accounts and defaults. Inbox permissions are not the company order system's authorization contract. |
| Buttons, lists and reply links | The FAQ explicitly advertises interactive buttons and lists. [FAQ](https://frinzo.com/faq). | API access to send them and exact inbound identifiers; original-message links, reply-to IDs, selected button/list IDs, delivery/read status events, and retry/deduplication behaviour. |
| Webhooks | The FAQ describes workflows based on events from external systems; the homepage describes sending collected details to a webhook. [FAQ](https://frinzo.com/faq), [Homepage](https://frinzo.com/). | These descriptions do not specify a complete outbound feed from Frinzo to WASEL. We still need inbound-message, staff-message and assignment-event documentation, example payloads, authentication, retries and event IDs. |

Frinzo also advertises internal team notes and escalation to senior staff. That
supports a possible human handover workflow, but does not prove an external API
for those actions. [Team collaboration](https://frinzo.com/features-details/10).

## Practical replacement questions

1. **Can we connect WASEL to Talabetak's Frinzo account and existing WhatsApp number?**
   Please provide the API documentation, account access requirements and limits.
   We need WASEL to send and receive through the current channel if the account
   supports it.
2. **Which messages and staff changes can Frinzo send to WASEL?** Please provide
   examples for customer messages, staff-sent messages, chat assignment changes,
   button/list selections and replies to an earlier message. We need to identify
   the right conversation and pause the agent when staff take over.
3. **How should staff take over and return a conversation?** Frinzo has assignment
   features. Which ones does your team use, and when should WASEL stop or resume?
   The product feature is documented; your operating rule is still needed.
4. **Can Frinzo notify WASEL when a customer is typing?** This remains unresolved.

The other company questions should remain open. Knowing the messaging tool does
not establish Talabetak's cancellation rules, order data, permissions or API.

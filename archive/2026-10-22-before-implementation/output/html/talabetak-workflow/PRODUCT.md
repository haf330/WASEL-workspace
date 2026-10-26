# Talabetak × WASEL workflow explorer

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Local HTML, CSS and JavaScript with an optional loopback-only Python editor server. No framework or live Talabetak integration. The server saves only the validated model to its specific data file, with version checks and backups. Browser-only use supports drafts and portable export.

## Users and purpose

Hassan and Talabetak meeting participants follow the full company workflow and inspect narrowly defined WASEL scopes at specific points. The overview must stay clean; each selected scope opens an in-page detail tab with an operating diagram, information access, contacts, permitted actions and limits. Returning restores the overview position.

## Confirmed constraints

- Preserve the original Talabetak logo and red/charcoal/gray/white template identity. Teal/mint distinguish one WASEL operations agent.
- Preserve manual merchant onboarding. Merchants normally enter customer-specific orders and request pickup in the company app. Missing order data is entered at the first receiving warehouse.
- Baalbek pickups first reach the Baalbek branch. Local orders stay; other-area orders travel via Beirut for onward distribution.
- WASEL may help capture order details through approved messaging, investigate unconfirmed expected custody, reconcile evidence, clarify data and routing, and follow missed transfers.
- API access is reported as probable, not verified. Actions and channels need specific authority and supported interfaces. Evidence can remain unresolved.
- Only the first two workflow slides have been discussed in detail. Dispatch, delay, cancellation and return scopes are explicitly candidates to review. Manual onboarding and financial execution have no WASEL scope nodes.
- Cancellation needs merchant approval through CS and Branch Manager action. Return receipt is separate from cancellation.

## Evidence

The company-supplied deck and the user's corrections in this conversation govern the process. Examples are illustrative, not reported incidents. The original two HTML slides remain preserved separately in `../talabetak-pickup/`.

## User-selected interaction

Vertical scrolling workflow; one WASEL agent alongside; intermediate clickable scope nodes. Selecting one opens a detail tab within the same page. Back restores scroll and focus. Critical access categories are Read, Contact and Write or apply.

## No-code editing

Edit mode supports page text, stages, steps, decision paths, return links, scope connections and scope content. Users can reorder/delete/add items, change diagram headings and visibility, and add capability elements. Undo/redo is session-scoped. Browser drafts, project saves, JSON backups and single-file HTML export have distinct meanings. Imports and saves validate structure and references. An edit made during a save remains a draft. No editor operation changes live Talabetak records.

## Meeting notes

Each workflow step supports hidden meeting notes without entering edit mode. Notes opens a textarea with Cancel and Save notes; reopening restores the saved text, and saving an empty field removes it. Save first keeps a browser draft and attempts a project save when the local editor server is available. Feedback identifies the actual save destination. Notes stay out of the overview and print, but remain embedded in JSON backups and portable HTML data.

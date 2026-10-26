# Meeting guide

Open `index.html` in a browser. It contains the complete presentation and works offline. Use the fullscreen button when supported. Start with Play, or move one scene at a time with Next / Right Arrow. Space plays or pauses; Left Arrow returns to the previous scene. Playback pauses at a decision and at the ending.

## Suggested opening

“We brought an illustrative operation so we can discuss where this could fit. It is not a claim about how your team works. Please stop us whenever a step or assumption differs from your operation.”

## Page order

1. **Your operation.** Show client collection, warehouse receipt and preparation, dispatch, and recipient delivery. At the 08:30 checkpoint, ask whether this check exists today, who does it, and what information they use. At the choice, ask what their dispatcher would need before acting. Select their preferred path.
2. **With WASEL.** Repeat the same facts. Point out the scheduled wakeup, authorized information requests, confirmed updates and continued follow-up. Change the reply to “both ready by 08:45” to show that waiting can be correct. Change it to “no confirmed estimate” to show retained human ownership.
3. **Your ideas.** Move here directly from With WASEL. Explore one or two real needs. Capture a recent case, current handling and possible authorized access. Export the notes before closing the browser.
4. **Full platform — optional.** Use only if the owner asks about a complete platform or the current system cannot support the selected integration. Explain that this would add operational records, staff interfaces, integrations, migration and ongoing support. It is a broader scope, not a necessary condition for the alongside approach.

## Questions worth leaving with

- Which recurring task requires the most investigation or repeated follow-up? Ask for a concrete recent case.
- What does the existing software already automate well?
- Which records, messages and physical confirmations can an authorized integration access?
- Which actions could be delegated, and which need the dispatcher?
- Who can provide a walkthrough and speak to the software provider about supported access?
- What baseline could measure whether a first pilot helps: handling effort, contacts, unresolved-case age, or supported outcomes?

## Demonstration assumptions

Five synthetic delivery orders are due to depart at 09:00. A–D have warehouse receipts; E is on the collection leg. A–C are ready at 08:20. A closes at 09:40. Travel to A is assumed to take 25 minutes. Other recipients' receiving windows and later-run arrangements are confirmed in the fixture. Estimates are separately confirmed before loading. Orders may contain multiple boxes.

The delayed variant estimates D ready at 09:15 and E at 09:30. A split can keep A–C on the 09:00 route and retain a 10:00 run for D/E; a confirmed second driver can instead depart at 09:35. The early variant confirms all five ready at 08:45, supporting the unchanged route. With no confirmed estimate, unresolved work stays open and owned; an available driver alone cannot justify loading or delivery promises.

The animation is scripted presentation logic. It is not the project's proposed outcome-driven simulator or an operating model runtime. It establishes neither a measured agent advantage nor actual software capability. The ordinary workflow is a competent comparison, not an intentionally delayed baseline. WASEL requests accepted, permitted changes; authoritative software acceptance and physical evidence are different events.

## Authoring

Edit `presentation.template.html`, `presentation.css` and `presentation.js`. Rebuild the standalone file with `python3 scripts/build_wasel_meeting.py` from the project root. Keep company identifiers out of the meeting surface. The previous two-view explainer is preserved separately.

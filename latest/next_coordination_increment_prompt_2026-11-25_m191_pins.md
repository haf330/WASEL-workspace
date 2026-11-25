# Next coordination increment for WhatsApp location pins

Copy the prompt below into a new session.

```text
GOAL
A driver's static WhatsApp pin reaches the right open coordination case with its
exact point and reply context. A pasted Google Maps link still reaches the case
intact. WASEL can use either as evidence of where the driver went or where the
customer intends delivery, as established by the conversation.

START
Read AGENTS.md and latest/team_workflow.md. Start at "M191 pin intake and lookup
evaluation" in latest/team_handoff.md and follow its M191 discussion reference.
Read transcripts.md in the 2026-11-25-m191-ask-where-2-tries folder under
experiments/scorecard/runs/. The evaluation used app 63cbf51 and workspace ae8fcae.
Check both repositories for updates, record the intention, and reserve the increment.

DO
1. Show how a native location and a pasted link travel through the Meta test
   bridge today. Build the smallest test-bridge change that carries a valid
   static location into the existing coordination reply path. Keep the sender,
   message ID, reply reference, and exact coordinates. Render a clickable Maps
   coordinate link in code for the conversation. Follow the existing case
   attribution and deduplication paths. Keep pasted links verbatim.
2. Add offline tests through the signed webhook and into the open case. Cover a
   valid native pin, the same point as a pasted Maps link, missing or invalid
   coordinates, and a duplicate event. With two open orders for the same driver,
   a pin sent as a reply to WASEL's question must attach only to that order. A pin
   with ambiguous order context should use the existing clarification path.
3. Use invented replies to show an old pin the driver followed and a pin the
   customer confirms for the recorded address. Keep the attempted pin and the
   confirmed destination distinct in the evidence. Check who supplied each.
   In any agent replay, separately check that WASEL asks the driver to try the
   customer when the destination is unclear, goes to the merchant only when the
   driver cannot get the answer, and relays the confirmed destination. A confirmed
   different address goes to the Branch Manager. Report any premature fallback
   as its own finding even if the current driver-first check passes.
4. Record what the fixtures prove and what remains to verify with Talabetak.
   Save the offline results and exact messages if a replay is approved. Update
   the handoff and intentions, commit and push the relevant changes, and verify
   the remote refs.

STOP AND ASK BEFORE
Changing any agent prompt or existing story, starting a paid replay, extending
the production Frinzo contract, or adding a Maps lookup tool. For a replay,
propose two tries and give a rough cost before starting.

FOLLOW-ON DECISION
A tool is worth a separate increment if opening an opaque short link can save a
clarification turn while preserving the sender's intended point. Compare against
the simple capture-and-clarify flow using phone-generated short links with known
points. Include a named place, a dropped pin and an unresolvable link. If the
tool is justified, propose a read-only lookup on an attributed case message
using the existing Google connector. Check Place ID precedence and point
accuracy before the agent relies on the lookup.
```

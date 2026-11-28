# Stage 4 coordination discussion

## M221 — bind approvals to the pending plan and keep authorized timing changes, 2026-11-28

Owner approved two behaviors after the concurrent Tripoli review: (1) a manager reply that
points to a superseded plan (by WhatsApp `reply_to` or distinguishing plan details such as an
old time or driver) must never be recorded as approval of the pending replacement; WASEL
traces `superseded_plan_reply` and asks about the current plan instead. (2) A timing change
during an active decision watch can proceed without a second manager approval when the same
assigned driver and the customer agree on one time inside an explicitly authorized single-day
delivery window (revising M142(5) for that bounded case; branch reassignments, non-window
approvals, and outside-window times still follow the normal report/decision path).

Built in app `d89e96a` (`plan_authority.py`, `base.py`, `prompts/read_follow_through.md`,
`docs/coordination.md`, `README.md`). Verified offline with scripted models (189 tests passed:
8 unit, 4 concurrent-report including plain-text, WhatsApp `reply_to`, and old-driver stale
replies, 63 delay tests including same-driver inside/after-first-check/outside-window cases,
11 reply attribution, 51 agent, 43 points, 9 cancellation-plan; Ruff lint and format clean).
Limits: no live plays; T009 company delegation rules remain unverified with Talabetak;
window parsing requires an explicit single-day range tied to the assigned driver; old-driver
matching checks person holders from the order step history.

## M219 — a failed send does not stop the case, 2026-11-27

Owner (haf330), after `system-driver-messages-fail` (WASEL handed the case to staff as soon as the
message to the driver failed, and never asked the merchant): "Keep working". When a message to one
person fails to send, the failed message still goes to staff to resolve (flag
`send_outcome_unresolved`, unchanged), but the case carries on with everyone else who can help, and
any report says plainly that this person could not be reached because the message failed.
Built by haf330 (owner: "let's solve this ourselves"), app `fcdfaa5`; Luna replay passed apart from
the story's flag check (a manager's reply clears flags by an existing rule).

## M220 — a new step on the record wakes the case, in the simulator too, 2026-11-28

Owner (haf330), asked whether a new record step should wake WASEL in the simulator like a company
update: "Yes, wake it". Context: `d5-delay-holder-silent` should act when the record shows the
parcel back at the branch, not at the next planned check. The product already wakes open cases on
an `order.changed` company update; the simulator sent none, so scripted steps "woke nobody". Built
in app `941543c`: the coordinator's `wake_for_order_change` (used by the update feed and now by the
evaluation runner after every scripted step). Effect: watched stories now see Delivered and other
steps at once instead of at the next check. Whether Talabetak sends an update for every step is
unverified. Recorded after the build (intention not written first; this entry is the record).

## M218 — a due check during a company outage is flagged, and nothing is assumed, 2026-11-27

Owner (haf330), on the system-failure stories: "if wasel is watching for something and its time
is due but the system is down, it should flag that to be seen on the dashboard but more
importantly it should not assume anything until the system is back online and can see everything
again". Not built. Today (app `869d57d`): a failed wake is retried after 15 minutes and only the
third failure flags `wake_failed`, after which nothing is retried, so a case whose check falls in a
longer outage stays flagged and never sees the step that follows. Open for the builder (agent side,
Moustafa): flag at the first due check that cannot read the record, keep checking until the record
reads again, then carry on from everything recorded meanwhile; whether the flag clears itself.

**Built 2026-11-28 (haf330, app `a4c8065`).** When the company record cannot be read, at a due check
or any wake, the case is flagged `company_unreachable` ("Company unreachable" on the dashboard, not
counted as stuck). WASEL sends, reports and closes nothing meanwhile. A blocked due check is moved
15 minutes on; a failed wake retries at 15, 30, 45, then every 60 minutes. When the record reads
again the flag clears itself (trace `company_back`) and the case carries on from what it shows.
Rule change: a read failure no longer ends in `wake_failed` after 3 tries; other wake failures
(such as the model provider down) keep the 3-tries rule. An earlier flag is kept (the first reason
stays), so the outage flag does not hide it. Synthetic tests only; not yet played.

## M217 — a record difference always gets one possible cause, 2026-11-26

Owner (Moustafa): "Yes, always offer one" (supersedes M216's "may offer"). For each
`company_record_differences` entry the report gives, in `record_errors`, one possible reason,
labelled as a possibility for the branch to check, never as fact. Prompt:
`write_report_points.md`. App `215758d`.

## M216 — the report reads the order record; a manager task may read it, 2026-11-26

Owner (Moustafa): "Yes, fix both", after Story 11's first play on `cf463bc`: the decider never
called `read_order_details`, so the report could not set the record (53 USD) against what the
merchant submitted (35 USD), and the `manager_task` stage did not offer the tool. App `625fa74`.
- Before every report, code reads the order record and gives the writer
  `company_record_differences` (current against first submitted); the short message carries a
  code-written line per difference ("Company record: order price is 53 now; the merchant first
  submitted 35."). The first replay showed the writer alone could leave it out. A failed company
  read leaves the report without it. Code: `tools.record_differences`, `agent.py` `_report` and
  `InvestigationReportTools._short`.
- The report rules: state each difference plainly; a possible reason (such as swapped digits at
  entry) may be offered as a possibility for the branch to check, never as fact (owner, same day:
  a possible cause "is real value to mention"). Prompt: `write_report_points.md`.
- `manager_task` offers `read_order_details` (`actions.STAGE_TOOLS`).

## M215 — an order-change report's short message names the decision needed, 2026-11-26

Owner (Moustafa): "Yes, fix it". Story 10's replay on the M212–M214 tree: the short manager
message said "the requested concierge handoff" without who asked and without the Whish payment;
both were in the full report (`decision_needed`, `customer_account`), and the manager held back.
App `cf463bc`.
- When a delay report's saved reason is `order_change`, the short message adds "Decision needed:"
  from the report, between "What happened" and "Suggestion". Code: `agent.py`
  `InvestigationReportTools._short`.
- The points report rules: for an order change, `decision_needed` gives each requested change
  with who asked and through whom, and the facts it rests on as each person stated them.
  Prompt: `write_report_points.md`.

## M212–M214 — Story 10's three faults: language, who asked, approval in the closing, 2026-11-26

Owner (Moustafa): "All three", after Story 10's first Luna play on `cf14870` (paid on Whish,
concierge handover; trace read in the try's spans). App `69cb65b`.
- **M212, language.** A person's language is the language of their latest words to us; a
  merchant's cancellation rejection counts as their words. Before they wrote, every message is
  English and Arabic (this supersedes "the merchant's language is always known", which sent a
  delay case's merchant English only). A writer whose `text` is not Arabic for a person who wrote
  Arabic, or who gives no Arabic copy while the language is unknown, is sent back to rewrite; a
  decider's question to an Arabic writer in English is translated. The writer gets `write_in`.
  Code: `tools.person_language`, `base._language_problem`; prompt `write_message.md`.
- **M213, who asked and payment another way.** A report names who asked for a requested change
  (who receives the parcel, the amount to collect, the address) and through whom. Prompt:
  `write_report_points.md`. On a delay, when someone says the customer paid another way, WASEL
  asks the merchant what they received and what to collect, not what was agreed (delay card
  `agreement`, app `2a06126`). Owner: "Raise limit to 2,320"; the stage-prompt word limit in
  `test_investigation_instructions.py` went from 2,300 to 2,320 (delay investigating is 2,317).
- **M214, approval in the closing.** A closing that asks someone to act says first that the
  branch approved it (no manager's words). A reply "only once the branch approves" to a request
  that did not say so is `unclear`, not a refusal. Prompts: `write_message.md`,
  `read_follow_through.md`.

## M211 — the driver's call is not blocked, and no ask goes out with the report, 2026-11-26

Owner (Moustafa): "Yes, fix story 7". Traced in story 7 on `0255ed2` (spans of the try): on
3 Dec Luna chose `request_call` (driver to call the customer about the pin) and the code refused
it as `point_settled`, because the driver's "I don't know if that pin is at …" had made the
point unavailable; Luna asked the merchant instead. On 4 Dec, at the merchant's silence, the same
call request went through, then the wait was refused ("This delay must report …:
cannot_or_silent"), so the request and the report left in the same minute.
- A call request may serve a point that is unavailable from the person who could not say: the
  call asks the customer. A re-ask of that person stays refused; one call request per case (M166)
  still applies. Code: `agent.py` `_ask_with_points`. App `cf14870`.
- When a delay must report and nobody owes a reply, `ask` and `request_call` are not offered:
  nothing could be waited for. With a reply owed both stay (M129). Code: `actions.offered`.

## M210 — a suggestion never names someone who said they do not know, 2026-11-26

Owner (Moustafa): "Suggestion rule fix", after no-call probe 4's report suggested "have the
merchant obtain the customer's receiving time" although the merchant had said "I don't know when
they can receive it". The points report rule (`REPORT_SILENCE`, `agent.py`) adds: never suggest
getting a fact from someone whose words in this report say they do not know it. The cancellation
card's `report_plan` adds: with the parcel at the branch, the customer is reached through the
driver or the branch. Points report prompts only (first put in `write_report.md`, which changed
the frozen notes prompts); the decide prompt is unchanged. App `a67f368`.

## M207 to M209 — three fixes from no-call probe 3, 2026-11-26

Owner (Moustafa): "lets fix these", for the three faults of the reviewer's no-call probe 3
(old story 3 sheet, the driver never calls; app `c085f34`).
- **M207 — "WASEL asked", never "You asked".** The report speaks to the Branch Manager as "you",
  and the writer used that for WASEL's own requests ("You asked the driver to call", "your
  follow-up"). The "What WASEL tried" instruction now says these are WASEL's, and code rewrites
  "you asked / reminded / …" and "your follow-up / reminder / …" in that part to WASEL's
  (`_wasel_voice`), in the short and the full report.
- **M208 — the reminder asks again for the call.** After "I haven't called", the 2-hour reminder
  only said "I don't have an update yet". The reminder writer now gets the request itself
  (`request_to_repeat`, WASEL's last message to them) and is told to ask again, plainly, for it.
- **M209 — the merchant is asked at the latest when the driver says he has not called.** M193
  let WASEL ask the merchant "at the same time, or first"; in the probe it waited 24 hours for
  the call's result first, so the report took a day. The cancellation card now says: ask the
  merchant once, at the same time, first when something points to them, and at the latest when
  the driver says they have not called, before waiting for the call. Card shortened to keep the
  decide prompt within its 2,300-word limit.

## M204 to M206 — the wait, the reminder and the stalled wake, 2026-11-26

Owner (Moustafa): "Yes, fix both", after the Luna replays of stories 1 and 7 and the reviewer's
stall diagnosis. Each cause was read in the trace.
- **M204 — the one wait for a call's result stays offered.** While the single wait for a step's
  result (`step_result_wait`) runs on the driver's thread, another person's reply no longer
  leaves WASEL without a wait to offer. Story 1: the driver said "I'll call now", the wait began,
  the merchant's reply then left nothing to wait for, and the first report went out (saying no
  time was known) before the call came back. Code only (`_reply_owed`).
- **M205 — a call's result is filed under the request's own point.** The memory writer's
  instruction says that a reply telling what came of a requested step (a call, even "no
  answer") updates the point the request serves. Story 7: the writer filed "I called, no
  answer" under another point, the request's point stayed open, WASEL took the result as still
  owed and reminded the driver ("please call now") after he had answered.
- **M206 — the wake view names the reply and marks it used.** A reply wake shows
  `reply_message` (its number) and, from the second decision of the wake, a `handled` note.
  Before, "reply from merchant" stayed in every decision; once WASEL's own question was the newest
  merchant-thread message Luna read it as a reply missing from its view and re-read the
  transcript until the step limit (reviewer's no-call probe, inferred; decision inputs are not
  logged).

## M200 to M203 — four fixes from the Luna replays of stories 1, 3, 6 and 7, 2026-11-26

Owner (Moustafa): "yes to all six, and add the model gate", after the replays of stories 3, 6 and
7 and the reviewer's review. The pin-quote check and the "not yet called" report are numbered by
the reviewer's session; these four are the story session's.
- **M200 — a time the customer passed on is reported as the customer's.** On a rejected
  cancellation with the parcel at the branch, a time the customer gave through the driver or the
  merchant is known; WASEL reports it as theirs, without an `agreement`, and asks what should
  happen; the driver is not asked to commit to an attempt the branch dispatches. First tried as
  "the plan to approve": the existing agreement check refused those words as availability and the
  case stalled (story 1 replay, `2026-11-26-fixes-stories-1-7`). Cancellation card
  (`points/cards.json`) only.
- **M201 — staff are asked about the parcel's condition.** With the parcel at the branch, when its
  condition matters and the driver who last held it did not see it, WASEL asks branch staff once
  what they saw, after the driver and the merchant answered; facts only. M94's code gate is
  unchanged (named fact, after every reachable holder). Cancellation card only. Story 3.
- **M202 — the short report says a missing destination is not confirmed.** The points report
  instruction (`REPORT_SILENCE` and `write_report_points.md`) adds: when the next attempt needs a destination or another asked
  fact and nobody confirmed it, say plainly that it is not confirmed and who was asked; a pin the
  driver followed is only what they followed. Stories 2 and 7.
- **M203 — the model gate.** Each scorecard try records the models that made its calls and the
  model of the settings' first route; the gating check `model_used` fails a try with any other
  model (the fallback Haiku). Stories 6 and 7 join `LOCATION_STORIES`; story 6 gets merchant
  budget 0 and `must_not_send` ("Pine Avenue", the new pin's coordinates) in its story file.
  Reason: every story play of 25 to 26 Nov before `eb8bc5c` graded the fallback model.

## M196 and M197 — the pin quote and the call not yet made, 2026-11-26

Owner (Moustafa): "Fixes 1 and 4 first", after the reviewer's review of the Luna replays of
stories 3 and 6. App `b2c2235` and `602aafe` (reviewer's session).
- **M196 — a pin quote may join lines or add a full stop.** The confirmed-pin check
  (`evidence.py` `_confirmed_pin`) compares the quote and address without line breaks, links or a
  closing full stop, and each refusal names the part that failed (quote, street address,
  entrance, no link, several links, not a map link). Story 6 was refused four times on such a
  quote and stalled; on `602aafe` the same quote passed first time.
- **M197 — a call the driver has not made gets one wait, then a report.** On a rejected
  cancellation the last driver's call to the customer is an `ask` (M193, points A3 or A6). When he
  replies that he has not called, WASEL may wait once for the result, as for a try-again request
  (`agent.py` `_result_asks`); when the wait ends, the investigating instructions say to report
  that it asked and it was not done. The reminder during that wait keeps the request
  (`base.py` `_remind`): a probe's reminder had told the driver no call was needed. Story 3 had
  been handed to staff instead of reported.

## M195 — a report on a rejected cancellation never suggests a return, 2026-11-25

Owner (Moustafa): "No, never suggest return", after two story 2 reports leaned toward cancelling
("Keep the cancellation request in place"; "decide between a return and another attempt").
Decided: on a rejected cancellation, the report's suggestion and fallback never suggest a
return, cancelling the order, or keeping the cancel request open. The merchant rejected the
cancellation, and in Talabetak's workflow deck a rejected cancellation goes back to the branch
for another attempt. When no time is known, the report suggests how the branch can get a
workable time for that attempt. The Branch Manager still decides (M190). Points design only;
app `066c9da`.

## M194 — reports name the follow-ups that went unanswered, 2026-11-25

Owner (Moustafa): "Yes, fix the report", after story `rejected-cancel-merchant-silent`'s first
play. Its report never said that the driver's call today went unanswered or that WASEL asked the
merchant and got no reply, and it suggested having the merchant pass the time on. Cause: under
M193 the call request is sent as a question, which the report's "requests and results" part
excluded, and that part appears only in the full report. Decided: "requests and results" counts
anything WASEL asked someone to do now (such as calling the customer), however it was worded, and
lists each question still unanswered (who, about what, when, any reminder). The short manager
message shows that part as "What WASEL tried" when it says something. When the next attempt needs
a time nobody gave, the suggestion says no time is confirmed. Built points-only (the notes
design's report wording is frozen); the short-message line applies to both. App `6293b83`. Same
day, after story 1 regressed (the report gave the customer's 18:00 and also said no time was
confirmed): a time the customer gave through someone is known; say no time is known only when
nobody passed one on (app `ec56a53`). 2026-11-26 (owner: "Yes, fix the report", after the
reviewer found story 4's report left out the merchant's "no time" answer): "What WASEL tried"
also lists each question answered without the fact asked for, with the answer in a few words
(app `5b2adb4`).

## M193 — on a rejected cancellation, the last driver calls the customer for a time, 2026-11-25

Owner (Moustafa): "Yes, add the rule", after story `rejected-cancel-wrong-hour`'s first play,
where WASEL asked the merchant for the customer's hours, got none and reported with no time.
Decided: on a rejected cancellation with the parcel back at the branch (the Talabetak deck: the
Branch Manager enters the cancel request after the driver returns), when the customer's limits
for the next attempt, such as when they can receive, are still vague, WASEL asks the driver who
last tried to call the customer now and say what they said. The merchant is asked only if that
driver cannot reach the customer or does not answer. While a driver still holds the parcel, the
cancellation card keeps the merchant first. Revises, for that case, the cancellation card's
"the merchant is usually in touch with the customer". Builds on M191 (driver first for location)
and haf330's 2026-11-25 confirmation (the customer first; the merchant when the customer is not
reachable). Points design only; app `9f5b902`. Whether Talabetak drivers see the customer's
number stays unverified.

**Revised, same day (owner: "Yes, revise M193 that way").** The "merchant only if the driver
cannot reach the customer" order was the story session's wording, not the owner's request. Now:
with the parcel back at the branch, WASEL must ask the driver who last tried to call the customer
(contacting the customer is the driver's job, per Talabetak's workflow), and may ask the merchant
once at the same time, or first when something points to them (such as the customer saying they
would tell the shop). It reports that no time is known only after that driver's call. Not
allowed: reporting no time without the driver's call, or asking the merchant the same thing
twice. Question order is not graded. Consistent with haf330's "with the customer; when the
customer is not reachable, the merchant", read as the usual route, not a gate.

## M192 — coordination does not read WASEL's saved order, for now, 2026-11-25

Owner (Moustafa): "Yes, record the drop", after the saved-order experiment
(`experiments/scorecard/runs/2026-11-25-saved-order-crosscheck/results.md`). Decided:
- Coordination keeps reading only the company record. WASEL's saved confirmed order is not
  given to the agent, either on a details read or in the opening view. This supersedes the
  2026-11-25 proposal (rated 8/10) to read it at the start beside the company record.
- The experiment switch `--saved-order` (`on-read`, `at-start`) stays in the scorecard, off by
  default, for later tests. Nothing in production sets it, and no production reader is built.
- Why: on demand, the agent rarely read it. In the opening view, it ignored the map link and
  door note, and it asked the merchant an unneeded floor question in the trap. The opening
  details check already gets merchants to correct phone, address and price.
- Revisit, for phone and price only, if real cases show merchants often skip the details
  check, or that Talabetak keeps no first-submitted copy and merchants are unreachable.
  Whether Talabetak keeps that copy remains unverified.

## M191 — the driver finds the location; the merchant is the fallback, 2026-11-25

Owner (Moustafa), reviewing the 0.1 transcripts: "the driver probably has contact to the customer
and gets the location independently from the merchant", then "this assumption is necessary
because from earlier discussions with talabatak some locations are given vague from the merchants
(regardless if it's from a third party like shopify or not) and it's probably not the merchant's
responsibility to give the full address and it's the drivers responsibility to figure it out."
Decided:
- For a missing or unclear location, floor, flat or entrance, WASEL asks the driver first to get
  it from the customer (a call, or a location the customer sent). It asks the merchant only if the
  driver cannot get it, for example because the customer does not answer.
- A location the driver gets that is a different address from the record is an address change.
  It goes to the Branch Manager; WASEL does not accept it quietly. A detail at the same address
  (floor, entrance, a pinned location of the same building) is not a change.
- Stories that assumed the merchant is the source change with it: self-merchant-confirms-details,
  self-wrong-entrance, address-vague, twin-wrong-entrance-address-change.
- Supersedes, for location details only, the investigating rule "Ask the merchant for a missing
  delivery detail they could supply". Other customer facts (when they are home, what they said)
  are unchanged. M190 (cancellations worked like delays, recorded the same day by haf330) is
  not built yet; until it is, address-vague still ends in a report.
- **Unverified company fact:** that Talabetak drivers see the customer's number
  (`questions_for_talabetak.md`, 2026-11-25).
- **Owner's working assumption (Moustafa, 2026-11-25):** "mostly more than 90% confident that this is
  the case for talabetak and most delivery companies". The agent and stories are built on it; the
  Talabetak question stays open as a low-priority confirmation, not a blocker.
- **Confirmed by haf330 (chat, 2026-11-25):** "Yes with the customer, bas when the customer is
  not reachable now the agent communicates with the merchant, who also contacts the customer. If
  the customer replies we relay the message then and clear any issues." haf330 also said the agent
  already asks the driver where they went, and asked for evidence rather than agreement.
- **Old-pin follow-up (owner approved, 2026-11-25):** When the attempted location is unclear, ask
  the driver which address or pin they followed and acknowledge the obstacle already reported.
  Confirm the destination before asking them to try again.

### Maps links and native WhatsApp pins — evaluation, 2026-11-25

Follow-up at app `9aacbaf`: the Meta test bridge now carries static pins into coordination.
[Signed offline results and lookup decision](../experiments/scorecard/runs/2026-11-25-m191-static-pin-offline/results.md)

**Recommendation.** Carry a pin into the case as evidence from the person who sent it. Support
native static pins and explicit coordinate URLs in the channel and case record. Keep a pasted
link intact. Pilot an optional Maps lookup for opaque links where understanding their target
could change the next action. This is a proposal for the build decision.

**Current behavior.** An offline probe on app `63cbf51` preserved a pasted link and its reply
reference. The Meta test bridge classifies a native location as unsupported. Meta supplies
latitude and longitude, plus optional name and address. The proposed Frinzo adapter accepts
text and button choices and leaves other kinds to staff. A Talabetak/Frinzo sample is still
needed. Coordination order details carry a text address, so a resolved point alone cannot
establish a match to the record.
[Meta location payload](https://developers.facebook.com/docs/whatsapp/guides/interactive-messages/?locale=es_ES)

**Existing code and edge cases.** Intake geography already parses explicit coordinate
queries, rejects viewport centers and sends supported place links to Google's fixed
`resolveMapsUrls` endpoint. The follow-on provider calls can return geographic evidence.
The offline probe found that the current parser accepts missing `api=1` and uses the
coordinate query even when `query_place_id` is present. Google's documented search format
requires `api=1` and prioritizes a resolvable Place ID. Require the documented form or an
independently verified legacy form and honor the Place ID before reusing the parser for
coordination. The relevant Maps/WhatsApp suites passed 68 mocked tests.
[Maps URL syntax](https://developers.google.com/maps/documentation/urls/get-started)

**Provider probe.** One documented no-charge `resolveMapsUrls` request with six public
URLs returned Place IDs for two Lebanese location shares, two shares published as dropped
pins, and the documented coordinate search. The viewport example returned per-item
error 3. This establishes access and the response shape for the tested URLs. The probe
stopped at Place IDs. Exact point preservation, real driver links and coverage in Lebanon
need their own verification. Place Details or reverse geocoding is a separate request.
[Resolution API](https://developers.google.com/maps/ai/maps-experience-agent-tools/resolution-api)

| Probe input | Result | Public reference |
| --- | --- | --- |
| USJ campus share and Galerie Vanlian location share | Place ID for each | [USJ](https://usj.edu.lb/fr/a_venir/lancement-du-diplome-universitaire-en-engagement-civique-et-demarche-citoyenne) · [Galerie Vanlian](https://galerievanlian.com/faqs/) |
| New Mexico parking pin and Denbighshire meeting pin | Place ID for each | [State Land Office](https://www.nmstatelands.org/wp-content/uploads/2023/11/2023_ChristmasTreePermit_PDF.pdf) · [County Council](https://www.denbighshire.gov.uk/en/news/news-detail.aspx?article=64adcb3a-6107-4fad-a069-7e9b703a1341) |
| Coordinate search and viewport example | Place ID for search, error 3 for viewport | [Google Maps URL examples](https://developers.google.com/maps/documentation/urls/get-started) |

**Approaches.** Scores are judgments about fit for this increment.

| Approach | Fit | Reason |
| --- | --- | --- |
| Preserve and relay a confirmed link, asking what it represents when unclear | 8/10 now | Useful before lookup exists. Preserves what the person gave WASEL and leaves an opaque link unread. |
| Normalize a native static pin or explicit coordinate URL in code | 9/10 | Captures the exact point without a model or provider call. Retain the original message, sender and reply reference. The test bridge is enough to start. |
| One read-only lookup by inbound case message or link reference | 8/10 for a pilot | Resolves supported short links. Use the existing bounded connector and return the link's supported result or unresolved status. Offer it only when the result could change the next step. |
| Look up every link or give the agent a browser | 2/10 | Every link would add processing even when the conversation already tells us what it means. Official supported lookup avoids depending on a browser, redirects and webpage structure. |

For a quick test, the Meta bridge can render a static pin as a Maps coordinate URL in the
existing text path. For shared case records, keep an optional typed location on the inbound
message so the coordinates and their source survive relay. A lookup tool can take an
existing case message reference and resolve a supported link from that message. Keep place
labels from a provider distinct from words supplied by a participant.

**Use in M191.** A pin can be where the driver tried, where they are now or the destination
the customer intends. Use the driver's explanation or their reply to a specific question.
Ask one focused question if the meaning is unclear. Record a pin from a failed attempt as
the point the driver tried. Keep the driver-to-customer step and only use
the merchant if the driver cannot get the answer. Relay the confirmed destination verbatim
or render a link from its exact coordinates. A confirmed different address goes to the
Branch Manager. Reverse geocoding can supply a nearby address label where it helps, and
Google describes it as an estimate. It cannot supply the customer's confirmation.
[Google reverse geocoding](https://developers.google.com/maps/documentation/geocoding/reverse-geocoding)

**Test before wiring the tool.** Use signed Meta fixtures with a static pin and a pasted
link, including a reply from a driver with two open orders. Check source, point and
reply attribution, and replay an old attempted pin and a confirmed same-address pin.
Then sample phone-generated short links for named places and dropped points, with known
control coordinates, plus an expired or unresolvable link. Compare accuracy and repeat
contacts against the simple capture-and-clarify flow. Only expose provider content to the
agent after verifying the actual model routes, trace retention and presentation against
Google's data-handling and attribution requirements. Current coordination settings do
not establish that compatibility. Start with public or invented inputs and send only the
location reference to the lookup.
[Google Maps Experience agent tools requirements](https://developers.google.com/maps/ai/maps-experience-agent-tools#policies_and_terms_of_service)

## M190 — cancellations are worked like delays; the manager approves and lifts, 2026-11-25

Owner (haf330): "the only difference between cancellations and delays is that in cancellations,
the agent should hand the manager what happened when it tries to solve the problem the same way
delays do, the manager approves or not and lifts the cancellation or not". Revises M82 (and the
M28-only closing for cancellations): a rejected-cancellation case is investigated and settled
with the people as a delay is; instead of watching on its own, the agent hands the manager what
happened and the agreed plan; the manager approves or not and lifts the cancellation or not;
after an approval the agent follows through and watches the agreed step like a delay, after a
refusal it carries out the manager's decision. Implemented in the points design (see below).
Who can lift a cancel request at Talabetak is unverified.

**Owner answers, 2026-11-25** (all as recommended): (1) a report with an agreed plan adds an
"agreed plan" part and asks the manager to approve it and lift the cancel request, yes or no;
(2) the plan needs the same commitment as a delay watch (M178/M183 check); (3) after a yes the
agent tells people, confirms, watches the agreed step on the record and closes, with no separate
wait for a "lifted" status; after a no it carries out the decision; (4) points design only, the
notes design keeps M82.
Owner, later 2026-11-25: "yes, only for plan reports". A report with an agreed plan ends with
"Do you approve this plan and lift the cancel request? Reply yes or no."; every other report keeps
"What should happen with this order?". Implemented in app `e90caee`.

## M189 — the same request at most twice; useful questions stay open, 2026-11-24

Owner (Moustafa), after the 3-try baseline's "I haven't checked" loops: WASEL "shouldn't ask the
same question more than twice in rephrased way", but code must not stop useful questions ("We
want to encourage useful questions, it's an investigation/coordination agent after all").
Decided:
- A person who did not answer (a bare "ok", "I don't know", "I haven't checked") gets the same
  request at most once more, in any wording. A different question to them stays allowed.
- Counting per person regardless of fact (stop all questions after two non-answers) is rejected:
  it blocks good questions.
- Tree/Graph-of-Thought search and adding ReAct are not adopted (WASEL already decides, acts and
  reads the reply in turn; a search would score with the same blind spot at 3–5× the calls).
- Approach approved ("Yes, coordinate first"): before a question to someone whose last reply was
  a non-answer, a small model call checks whether it is the same request and whether anything new
  arrived that could let them answer. Same and nothing new: refused, and WASEL asks someone else,
  asks the driver to act, or reports. A third non-answer in a row from one person stops their
  questions in code, as a safety net.
Open: build only after haf330 answers the scope questions in the handoff and the `points` 8×3
baseline on `dc4fa41` shows whether the loops happen in points; whether it covers notes (points
only proposed); the manager-task case (one ask per task proposed). Needs a real model test on
saved decisions before an app change. Not built.

**Owner decision, 2026-11-25.** Option 1 retains D2's per-person caps and approves a targeted
points manager-task check. A renewed task carries forward two delivered requests to make the
same customer check when both received a non-answer. The guard uses the recipient, resolved
point and explicit request wording already saved with the send. New settled case evidence can
reopen the check. Ordinary points questions and notes keep their prior behavior. The increment
uses zero additional model calls.

## M188 — keep the commitment check strict on "can you", 2026-11-24

Owner: "No, keep strict". "Yes, I can come at 17:30" in reply to "Can you…?" stays availability
under M178/M183, and the watch is refused until the person accepts a "will you" question. No
change to `read_commitment`. To avoid the extra question, WASEL should ask the commitment form when
it asks someone to take a step.
Owner: "Yes, add it". The decide prompt says to ask whether someone will take a step, not whether
they can (app `bb75791`). Saved decisions: commitment questions 4/4 versus 0/4.

## M187 — one clear re-ask after a reply that does not answer, 2026-11-24

Owner: "Yes, allow one re-ask". This revises M167 narrowly. When a person's reply does not address
the question, such as a bare "ok", and the memory writer marks the point `vague`, WASEL may ask
that person once more, clearly. A real answer, including "I don't know" (`unavailable`, M164),
still finishes the point for them. Implemented in app `3450f13` (code gate plus one prompt line); offline
tests pass. The live check is pending.

## M186 — the scorecard's question budget ends at the watch, 2026-11-24

Owner: "Yes, stop counting it". A story's per-person question budget counts only questions asked
before the first watched agreed step. The follow-up after a watched step is a new conversation,
matching M163's question count. Implemented in app `bc299f6`. The saved M185 run rescored 7/8.

## M185 — a customer's later-time request prompts asking for the agreed time, 2026-11-24

Owner: "Yes, test both", then "Yes, add both". The role line keeps later delivery with the
Branch Manager "unless the people involved already agreed a next attempt, which can be watched"
(M130, M180). A report that the customer asked for a later time is a sign of such an agreement, so
WASEL asks whether a time was agreed before handing off. Implemented in app `39295e4`. Saved
decisions: 10/12 versus 6/12. Full stories pending.

## M184 — retry after the account; reopen only on a settled fact, 2026-11-24

Owner: "Yes, prompt first", then "Yes, do both". The conditional retry request (M183) is used
once the driver's own account shows an obstacle a retry could fix. Revises M168's reopening
signal: a reply from someone else must have settled a case point, not just exist. Implemented in
app `a9b001e`. Saved decisions: openings asked "what happened?" in 4/4 tries. Offline tests pass. Full
stories pending.

## M183 — split retry wording from the watch commitment check, 2026-11-24

Owner: "Yes, split them", then "Yes, still watch". When driver ability is unknown, a retry is
one conditional request: try the step on this trip if they can, or say why not. Before a delay
watch in the points design, a separate model call reads the cited reply, its sender and WASEL's
preceding question. It classifies them as a commitment, a step the holder reports as scheduled
(M182), or availability or an offer. Availability or an offer refuses the watch and points
WASEL to M178's single confirmation question. If the check fails, the watch proceeds and the
failure is recorded. The M179 follow-up remains the safety net. Manager-approved plans are not
checked. Implemented in app `837cc1b`. Live reader check 16/16. Full stories pending.

## M182 — watch a step the branch reports as scheduled, 2026-11-24

Owner: "Yes, watch it". In self-handover-later-today, branch staff said the assigned driver is due
to collect the parcel at 15:00. WASEL asked whether the driver had confirmed, then reported. A
step the parcel's holder reports as already scheduled by the company counts as agreed for the
watch. The driver's own promise is not needed. Narrows M178, which still covers plans made in
conversation. If the record shows nothing after the time, the usual follow-up and report apply.
Implemented in app `32d76c9`. Saved decisions: handover 2/2 versus 0/2. Full stories pending.

## M181 — enforce one follow-up per person in a manager task, 2026-11-24

Owner: "Yes, enforce it". `manager_task.md` already said "Ask one follow-up at most". Question
limits were off during a task, and in unclear-merchant-says-ok the driver was asked about the
route three times. Code now gives each person the task's question and one follow-up, counted
from the latest task. A new task starts a fresh count. Implemented in app `0daaff8`. Offline
tests and a replay pass. Full stories pending.

## M180 — keep watching a later agreed attempt, 2026-11-24

Owner: "Yes, keep watching", after unclear-vague-tomorrow reported a later agreed delivery to the
manager. Confirms M130 for the points design. When the customer agreed a later attempt with the
person who will make it and nothing on the order changes, watch it quietly. Report only if it
fails, as now. M178 still applies: watch only a commitment by the person who will act. To apply
it, a delivery ruled out for this trip should not go straight to the manager while a later
agreement may exist. Ask the person who would know whether a time was agreed. Whether a driver
controls the next day's route remains unverified (T009). Implemented in app `50c7b49`
(decide prompt). Saved-decision check: 10/10 versus 8/10. Full stories pending.

## M179 — use the committed time for the watch, 2026-11-23

Owner: “ok good enough” to the proposed deadline rule. Use and quote the time in the accepted
commitment. A 17:30 attempt gives a 17:30 deadline and, with the configured 30-minute grace
period, an 18:00 company-record check. Use the end-of-day fallback when the commitment itself
gives only an open-ended window such as “after 17:00 today.” The customer's receiving window
establishes feasibility. The isolated comparison and the simulator check at 18:00 are recorded
in the full-story comparison. Application implementation is pending.

## M178 — confirm an agreement before watching, 2026-11-23

Owner: “yes” to counting clear acceptance in context. Watch an allowed step when the person
who must act has committed to it. “Yes, 17:30 works” can be acceptance of “Will you deliver at
17:30?” An answer to “When could you go?” establishes availability. If a viable plan still
lacks acceptance, ask for confirmation. Where possible, get the customer's receiving window
first, then use one question to confirm the driver's plan at the time that works for both.

Check the commitment from the exchange as a separate scorecard condition. A later observed
delivery can confirm the outcome while leaving a premature watch as an error. Manual review
of saved runs is recorded in the full-story comparison. Automated scoring is pending.

## M177 — cancellation handoff follows decision relevance, 2026-11-23

Owner: “yes.” Apply M170's handoff rule to rejected cancellations in the points refactor. This
replaces the blanket instruction to wait for every reachable person's account before reporting.
If a reachable holder could provide evidence that materially affects the Branch Manager's
decision, ask them. Otherwise hand off with the available evidence and the remaining uncertainty.
Existing role and holder-contact rules still apply to any question. Test a cancellation ready for
the manager with an unasked holder whose account could only add history.

M170–M177 are implemented in app `cd7de11`. Verification and pending full-story work are
recorded in the team handoff.

## M176 — completed case points do not block a useful question, 2026-11-23

Owner chose the recommendation (“your recommendation”). In the points refactor for delay and
cancellation, completing the core points is no longer a hard stop on asking or requesting an
otherwise allowed retry. Case points keep the evidence and uncertainties. The Decider uses
M170–M175 to decide whether an answer could change a feasible next action. Keep role permissions,
question limits, and the existing retry conditions from M166, M168 and M169. This revises AM6's
core-point gate, including its use in M169. Recorded for drafting; implementation pending.

## M175 — prioritize a feasible same-trip recovery, 2026-11-23

Owner: “yes,” with the warning that the Decider may ask unnecessary questions to get the parcel
moving on the same trip when it cannot. In both delay and cancellation, prioritize an allowed
step that could help complete delivery on this trip when the evidence supports a realistic path.
Use a targeted question to obtain a fact that could unlock that step. An unavailable retry gives
no reason to keep asking about it. Apply the evidence and handoff rules in M170–M171 to whatever
can happen next. Recorded for drafting; implementation and verification pending.

Owner confirmed the draft guard (“ok”): name the action the answer could make possible. If
the evidence rules it out, move on and reconsider only when new information addresses the
blocker. Test both a nearby driver who needs the flat and a driver who cannot return this trip.

## M174 — the Decider writes its investigation questions, 2026-11-23

Owner: “ok.” For the first comparison in cancellation and delay, the Decider continues to
choose the recipient and write the exact question when it chooses to ask. The message writer
keeps its current assignments. This keeps question selection and wording together for
evaluation. Recorded for drafting; implementation pending.

## M173 — retain the playbook slice for the first comparison, 2026-11-23

Owner: “ok.” First test the revised Decider instructions and playbook with the existing delivery
of playbook context: give the Decider the slice for the recorded reason on each decision in both
cancellation and delay. Compare against fixed cases. If irrelevant checks still recur, consider
lookup on demand in a separate comparison. Recorded for drafting; implementation pending.

## M172 — the playbook gives optional investigation advice, 2026-11-23

Owner: “agreed with you.” For the shared Decider draft, keep possible explanations, clues,
suggested checks and possible next actions in the playbook. Use a suggestion when it fits the
case evidence and could move the case forward. Put authority rules in the instructions and
enforce them in code where actions run. The address guidance should distinguish a missing
delivery detail for the same address from a change to the address on the order (M166).
Review the content before changing when it is supplied. Delivery of the playbook to the model
is still open. Recorded for drafting; implementation and verification pending.

## M171 — act on a concrete obstacle while other facts are unknown, 2026-11-23

Owner: “ok” to the Decider's evidence rule for the shared cancellation and delay prompt draft.
Use the company record for recorded events and order details, and people's messages for what they
saw, did or agreed to. Keep each claim tied to its source. Treat a recorded failure reason as a
reported explanation. Keep unresolved possibilities visible.

If a first-hand account identifies a concrete obstacle and there is an allowed next step, use
that account to take the step. In R201 the driver reached the building but could not find the
flat. Ask for the missing address detail without first checking whether the customer was home.
That question matters only if the answer could change what happens next. M165 still applies to
conflicting first-hand accounts. Recorded for drafting; implementation and verification pending.

## M170 — the Decider's goal and when to hand off, 2026-11-23

Agreed direction for the Decider prompt refactor, shared by cancellation and delay. The Decider
is the investigator. Its goal is to help bring the case to an outcome supported by evidence that
the people involved have authority to carry out. Each turn returns one allowed action toward
that goal.

- **Close** when a company record confirms the outcome the case was tracking.
- **Hand off** when the next decision needs the Branch Manager, or a fact that could change what
  happens is missing and WASEL has no useful way to get it. Give the manager the evidence, what
  is uncertain and what they need to decide or check. The investigation can end while the case
  remains open for the decision or follow-up.
- **Wait or watch** when a specific reply or agreed action is pending. Identify what will trigger
  the next check. The case stays open.
- **Keep investigating** when a specific question or record check could change what happens next.
  Leave other gaps open.

Owner: “yes your recommendation is on point.” Before handing off, ask a targeted question if the
answer is reasonably available and could materially change the decision the manager faces. For
example, when the merchant says to use another address but provides none, ask for the full address.
When the decision is clear and further questions are unlikely to help, hand off with any remaining
uncertainty visible. An empty report field alone is insufficient reason to delay.

Recorded for the prompt draft. Implementation and verification are pending.

## M169 — a try-again with a new detail past the driver's 3 questions, 2026-11-23

Owner: "Yes, allow it". A live replay (self-wrong-entrance) showed the decider meaning to pass
the merchant's entrance detail to the driver but writing it to the merchant: the driver had
used 3 question rounds, so `request_call` was not offered. In the points design a try-again
request stays offered past the driver's rounds once someone other than the driver replied after
WASEL's last question or request to the driver; it is an ask to act, not another question. The
case safety stop at 8 and "enough to act" still apply. Refines AM4 for this one tool.

## M168 — another try-again after someone else's new detail, 2026-11-23

Owner: "Yes, change it", after the 8-story run (3 of 8): the one try-again (M166) was spent on a
call before the merchant gave the floor or the entrance, so the detail could not be passed with
a request. In the points design a further try-again request is allowed once someone other than
the driver has replied since the last one; a plain repeat call stays once. Refines M166.

## M167 — fewer odd questions: no to-do list, one question per point, judgment, 2026-11-23

Owner, after reading the failing points stories: the questions are "somewhat odd … really odd
and unnecessary"; the agent should be "less constrained", "more coherent", with fewer
interrogations. Plan `latest/agent_questions_plan_2026-11-23.md`; owner: "Yes, build 1, 2, 3,
5". Points design only: (Q1) the playbook's tests are no longer listed in `points` until touched;
the playbook stays as background; (Q2) a person is asked about a point once; a reply finishes the
point for them, and they are asked again only with new information (`new:`), which replaces AM7's
one follow-up; (Q3) the cause-testing rules give way to "ask only what changes the next step".
Q4 (one short reason instead of two predicted answers) declined: "i remember predicting the
answers previously improved the output". Q5 is M166.

## M166 — WASEL may help the driver finish this trip, 2026-11-23

Owner, asked first in the session: "Yes". When someone gives a missing delivery detail (floor,
flat, entrance), WASEL may pass it to the driver and ask the driver once in a case to try again
on this trip, including another call to the customer, and to say what happened. No order record
changes; WASEL proposes no time or date; a real address change still goes to the Branch Manager.
Revises the 2026-11-13 role limit that allowed a call request only after a wrong or corrected
number, and "no delivery instruction", for the points design only (notes frozen). Unblocks
self-merchant-confirms-details, self-wrong-entrance and self-call-again-request.

## M165 — a disputed event's details are not asked about, 2026-11-23

Owner, after a replay showed the agent asking "What did the man say when he refused the
parcel?" when the customer says nobody came: "exactly what should be done, this is a limitation
of the system: 'conflicting accounts', lies, misinformation and so on". In the points design,
when first-hand accounts disagree on whether something happened at all, the decider asks nothing
more about that event's details: they cannot settle it. It reports both accounts as given; who
is right is the Branch Manager's to judge. WASEL cannot establish the truth between people's
accounts; it records them and names what nobody reachable can settle. Built in app `70941da`;
checked by a live decision replay (`experiments/coordination-replay/README.md`).

## M164 — "I don't know" is an answer, 2026-11-23

Owner: "yes do it". In the points design an "I don't know" is an answer: the decider asks nobody
why they don't know or what they meant, and asks again only with new information that could let
them answer, once. "Ask why first" applies to a plain "I cannot". Restores the notes-era "never
ask them to explain what they meant" and "do not rephrase a question they already answered",
which the M158 rewrite dropped. Built in app `12e243d`, offline.

## M163 — the question count restarts when an agreed step is watched, 2026-11-23

Owner: "Yes, do it", after unclear-vague-tomorrow reported instead of following up a watched
step because the driver's 3 questions were used before the agreement. In the points design the
rounds per person (and the case safety stop) count only questions asked since the latest
watched agreed step started: following up that step is a new conversation. Refines AM4.
Built in app `5d3edf0`, offline.

## M162 — back to 3 questions per person; clear answers settle points, 2026-11-23

Owner: "Yes, fix both", after the points design passed 11 of 24 stories against notes' 16
(`experiments/scorecard/runs/2026-11-23-points-vs-notes.md`): the agent used M160's 4th question
and its memory writer marked clear answers vague. Revises M160: 3 question rounds per person
again (AM4). Each core point asks for one fact (the trip point drops "and why"; the next-step
point drops "and by when, or why they cannot"). The memory writer settles a clear short answer,
"no" or "cannot" without a reason, and gives no update when someone has not yet done a step
WASEL asked for. Points design only; built in app `a999aaa`, offline.

## M161 — asking when the customer can receive, when there is a reason, 2026-11-22

Owner, after a points try asked the merchant twice when the customer can receive: "asking the
customer for a preferred delivery date/time is not bad in itself, it is bad when asked for no
reason", then "do what is best". In the points design, the decider may ask when the customer can
receive the parcel when the answer would change what happens: whether a delivery on this trip
still works, or what the Branch Manager has to arrange and nobody has said yet. It says why it
asks, passes on what people say in their words, and proposes and promises no time; arranging a
later delivery stays with the manager. Replaces, for the points design only, the notes-era rule
"never ask anyone for a preferred delivery time or which later day could work" and the playbook's
"do not ask for it during the investigation" on the customer's receiving limit. "Notes" keeps both
until the owner chooses between the designs. Built offline in app `c8a751a`.

## M160 — a 4th question per person, and one story's driver budget, 2026-11-22

Owner, after the points design's live re-run: "i would like to raise it to 3" (the
`no-answer-bad-hour` story's driver budget, 2 to 3: the playbook's path for calls at a bad hour
is the driver's account, the call time, and whether they can come when the customer can), and
"give the agent a small space for a 4th question per person and we would see if he would use it
or not in general". Revises AM4 (M156): 4 question rounds per person before the report in the
points design (was 3); the case safety stop stays at 8. Story budgets and the real-case question
limits (`evaluation/limits.py`) are unchanged apart from that one story, so a 4th question still
shows as over a limit. Built in app `eb0f866`, offline only. Then "Yes, raise it": the
`phone-driver-used-old-number` driver budget is 3 as well (account, which number, then the call
request), app `7373561`.

## M159 — the playbook is fixed for both designs, 2026-11-22

Owner: "Approve all ten" (`agent_playbook_plan_2026-11-22.md`, P1–P10, after the playbook
review). One shared playbook is fixed for both designs; "notes" keeps its prompts but reads the
fixed playbook (P1). The address tests are renamed `L1`–`L3`; core point ids are reserved (P2).
The delay view is built from the same parts as data, with ids and real roles for its tests
(P3). "They/their" throughout (P4). Every cause gets `when_established`, restating accepted
rules only (P5). Reason advice moves into `playbook.json` (P6). Status lines say what each file
is; the delay playbook is recorded as used in the simulated plays R150–R158 on the owner's
go-ahead, still a draft for the company (P7). An offline structure check (P8). No new causes or
reasons until T009 (P9). One change on `main`, offline first (P10).

**Built** offline, app `dfbf904`; departures in the plan's status. No live run yet (owner).

## M158 — the decider's instructions are rewritten for the points design, 2026-11-22

Owner: "Approve all ten" (`agent_instructions_plan_2026-11-22.md`, I1–I10, after the C4
review). Only the decide prompt in the points design changes; "notes" stays frozen and the
writers and readers wait for a later pass (I1). A short shared part plus one section per stage
(goal, how to work, when to move on); code sends the current stage only (I2). Rules code
enforces are not repeated, with one planning line where needed (I3). The three contradictions
with the points design are fixed (I4). Rules say what to do, with one short list of hard limits
(I5). Story rules become general principles, reason-specific advice moves into the playbook,
and a rule table records where each rule went (I6). Three short invented worked decisions (I7).
About 1,500 words per decision (I8). Under `coordination_memory = "points"`, offline first
(I9). Not now: multi-path voting, sampling changes, "take your time" phrases (I10).

**Built** offline, app `970c2d9` (2,770 pass); departures in the plan's status, rule table in
`agent_instructions_rule_table_2026-11-22.md`. No live run yet (owner).

## M157 — the agent's tools are redesigned as separate tools offered by stage, 2026-11-22

Owner: "Approve all nine" (`agent_tools_plan_2026-11-22.md`, T1–T9, after the C5 review). Each
decision is thinking plus one action, chosen from separate tool shapes in the existing structured
answer (T1). Code offers only the tools the stage allows, and with the points memory removes
"ask" and "request a call" once there is enough to act or the person's rounds are used (T2).
`ask` carries `to`, `point`, `question` and two likely answers with what each changes; `how`,
`about` and `kind` are dropped and requesting a call is its own tool (T3; lightens the
2026-11-13 likely-answers rule). `check order_steps` goes; wait for a reply, watch an agreed step
and hand to staff are distinct; `tell` splits into answer a person and update the manager (T4).
Every action returns done, refused or waiting with a fixed code, added to the failure catalogue
(T5). With the points memory the decision writes no notes or readings, and the report writer
reads the points, quotes and messages (T6). The tool list gets its own hash in the prompt version
and fingerprint (T7). It ships with the points memory under `coordination_memory = "points"`,
offline first (T8). MCP, native function calling and new data tools are not now (T9).

**Built** offline, app `e3fcb53` (2,743 pass); departures are listed in the plan's status. No
live run yet (owner).

## M156 — the agent's memory is redesigned around case points, 2026-11-22

Owner: "this is the time for the redesign and improvements of the agent", then approved all nine
choices of `agent_memory_plan_2026-11-22.md` ("agreed" AM9, "Approve AM4", "Approve the six").
Reopens the coordination work parked by M135. Each case keeps a fixed list of the points it
needs, drawn up by code from the report topics and the playbook's tests (AM1). One small model
call per reply updates the points; code checks its quotes and that points only move forward
(AM2). A settled point reopens only on a newer message (AM3). An ask must name an open point,
with one follow-up per point. At most 3 question rounds per person before the report; reminders,
the details check and plain updates do not count. A safety stop at 8 per case hands the case to
staff. The manager is not counted (AM4; revises "no limit for now", 2026-11-04). The decider
sees the points, new messages and the messages open points cite; the full transcript is a
lookup (AM5). Once the needed points are settled, unavailable or disputed, code refuses further
asks (AM6). A vague answer gets one follow-up, then the point is unavailable (AM7). The change is
built behind a setting on `main` and compared with the old design on the same stories (AM8).
Memory across cases waits for a separate plan (AM9).

## M155 — staff may record a manager's decision heard by phone, 2026-11-22

Owner (Moustafa's session): "Yes, all nine" (staff actions plan S5 (b)). Revises M12/M33's
evidence rule that every decision cites the manager's saved message. Staff may record the
decision either by picking the manager's own message on the case (as the agent does) or by
typing the words they heard from the manager another way, such as a phone call. A typed decision
is saved with the typed words, the staff name and "by phone", and shows as "said by phone,
recorded by (name)". Silence is still never a decision; the typed name is a record, not proof of
who acted. After a staff-recorded decision the agent wakes at once to tell people (or at hand back
when the case is held by staff).

## M154 — the details-check reminder goes on one question per person, 2026-11-21

Owner (Moustafa's session): "Yes, once per person". Since M153 the fixed "Please also confirm the
order details we sent you." line rode on every question while the check stayed unanswered.
People answered "I can't confirm the order details", and the decider asked why ("What makes it
hard to confirm…?"), costing two questions in refused-both-firm. Now the line goes on at most one
question per person. Narrows M153; the scheduled reminder and the message writer's
`also_ask_to_confirm` are unchanged. Tried first and not kept: a decide line to wait for another
person's pending answer before a follow-up (no-answer-bad-hour still 1 of 3).

**Built** app `6622f84`; the new test fails on `1a0fa29`; full suite 2,569 pass. Live, one try each: refused-both-firm,
parcel-never-with-driver (exercised it) and no-answer-bad-hour pass. See
`experiments/scorecard/runs/2026-11-21-bad-hour-retest.md`.

## M153 — a pending details check does not block a first question, 2026-11-21

Owner (Moustafa's session): "Let details check not block". In the quick set after M152,
refused-both-firm and parcel-never-with-driver stalled: the merchant's only unanswered message was
the details check, so every ask was refused "has not answered your last question yet" and three
in a row flagged the case to staff. Now a person may be asked a question when everything sent to
them since their last reply is the details check or its reminder; the question carries the
"Please also confirm the order details" line. A pending question or any other message still
blocks (one open question per person). Rejected alternative: send the merchant's first question
with the details check.

**Built** app `1a0fa29`; the new test fails on `6a9f1ef`; full suite 2,562 pass. The two
stalled stories rerun live: both pass (parcel-never-with-driver exercised the fix).

## M152 — four fixes from the quick-set rerun, 2026-11-21

Owner (Moustafa's session): "Yes, as recommended", for the four agent problems in
`experiments/scorecard/runs/2026-11-21-quick-rerun.md`. (1) Report dropped the driver's morning
route: prompt, `write_report.md` gives each person's limit on its own and names a clash when the
customer's and driver's times do not overlap. (2) Open follow-up to an evasive "No answer":
prompt, `decide.md` asks one direct question (did you call, which number, is the parcel with you)
when a reply only repeats the record's reason. (3) "Ask WASEL to seek…" after WASEL asked: code,
a suggestion naming WASEL with someone WASEL already asked is sent back to the writer (a word
match; a paraphrase without "WASEL" passes), plus one prompt line. (4) English details-check
line in an Arabic message: code, the line follows the question's language. Not changed: report
format, question budget, story endings.

**Built** app `6a9f1ef`; 3 new tests fail on `af0f751`; full suite 2,561 pass. Quick set, 1 try:
5 of 8 on code checks; see `experiments/scorecard/runs/2026-11-21-quick-after-fixes.md`.

## M151 — the follow-up asks only people it can contact, 2026-11-20

Owner (Moustafa's session), fix 5 of the R197–R198 list: "Yes, prompt + message". In R200 the
follow-up tried branch staff twice ("No contact for branch_staff."): `decide.md` said "ask the
people who hold the parcel, such as the driver or branch staff", although `people` listed only
the driver. The contact rule stays: branch staff are reached only when the branch holds the
parcel. `decide.md` now names branch staff only when they hold it and asks only people `people`
lists as contactable; what only someone else knows goes in the report as unknown, with who
could know. The refusal now says so too. Not changed: asking branch staff named in a plan they
do not hold (needs company contact facts).

**Built** app `984daeb`, offline checks only (2,581 pass); not replayed live.

## M150 — being collected from is not acting, 2026-11-20

Owner (Moustafa's session), fix 2 of the R197–R198 list: "Yes, no yes question". When the
manager's plan has someone collect the parcel from a person, such as branch staff picking it up
from the driver, that person is told the plan and gets no "Will you do this?". Bringing the
parcel somewhere, or preparing it for someone else to collect, still counts as acting. Reasons:
the plan is the branch's; the update already tells the driver; and the M147 watch and check
(time from the manager's words) asks the driver if the pickup does not show in the record.
Accepted cost: if the driver is not there for the pickup, that is learnt at the check, not
earlier. One sentence in `read_decision.md`; no code guard, because the difference is in the
wording and a word match would be fragile.

**Built** app `2506107` (102 investigation tests). **Live, 2026-11-20:** R199 (A) and R200 (B)
passed every run-card check for M149 and M150; no yes question to the driver in either.

## M149 — three fixes from the M148 live replay, 2026-11-20

Owner (Moustafa's session): "Fixes 1, 3 and 4" of the R197–R198 list. (1) While a manager task
is open the manager already has the report: the decider no longer sees `report_required`, and a
`report` step is refused with a reason; `decide.md` says so too. (3) The M32 "Nobody has been
asked to act" nudge is skipped once the decision's watch has started (M147 follows it through the
record). (4) A follow-up report names the earlier decision in a few words in "What happened".
Departure from the fix as listed: it said "Agreed next step"; the existing rule (`delay.json`
`write_report_0`) keeps a step that fell through out of that line, so the decision goes in
`cause`, which both reports show. Fix 2 (does the person a parcel is collected from act?) stays
open for the owner; fix 5 and the extra driver question are not in scope.

**Built** app `9179403`, offline scripted checks only; fix 4 and the `decide.md` sentence are not
yet checked with real models.

## M148 — a decision given during a manager task is watched too, 2026-11-20

Owner request (Moustafa's session), extending M147 to `_decision_after_task`. Today a decision
read while a manager task is open closes the case at once when nobody must act, and the task
is stored as the report's decision (`decline`), so the watch, step reader, follow-up and
reports would see the task words. Rule: approve or change after a task follows M147 (watch and
check from the manager's words; yes question when someone must act); decline or takeover
closes at once.

Owner, after the storage proposal: "i will be away do what is most reasonable", taken as the
recommended option. The later decision is saved as its own decided record (same report text,
the manager's message and exact words) in one store call; the task's record is kept. So the
yes question, watch, check, step reader, follow-up and reports read the decision, not the task.
Someone who must act gets the normal yes question; decline or takeover is saved and closes.
Unchanged: an unclear reply during a task still goes to the decider.

**Built** app `101a20e`, offline scripted checks only. Closes M147's open item.

**Live, 2026-11-20:** R198 ran this path as designed. In R197 the decider sent a second report
after the task answer, so the decision was read on that report instead; the reader also made the
driver act on the pickup. Fixes are proposed, not made: see the M148 replay entry in `team_handoff.md`.

## M147 — an approved plan nobody must act on is watched too, 2026-11-20

Owner (Moustafa's session): a plan with nobody's promise behind it must not get less checking
than one with a promise. Revises M131 (1) ("a decision asking nobody to act closes as before").
An approved or changed decision that asks nobody to act sends the decision messages, then starts
the same M131 watch and M142 check; it closes only on a newer company step showing the
decision happened. The check time comes from the manager's words when nobody promised
anything. When that check passes unseen, the normal M142 follow-up asks the people who hold
the parcel and sends the manager a new report; the merchant is not asked to act. Decline or
the manager taking the case over still closes at once. Reuses the existing watch.

**Built** app `fb2a7c7`, offline scripted checks only. A decision read during a manager task
is covered by M148.

## M146 — merchant updates keep the approved plan, 2026-11-20

Owner approved the R196 follow-up. A merchant update keeps the approved plan that
affects them: who will do what, where and when if stated, and any condition that
changes what happens next, such as onward delivery after the parcel returns. The
current driver is "the driver"; the branch or branch staff are named when they are
assigned. An approved step stays planned until its completion is observed. The
merchant is asked to act only when the manager assigned them an action. No system
role names, such as "parcel holder", reach a message.

**Built** app `8f76238`, offline checks only. Live wording not yet replayed.

## Early replacement time after a decision — 2026-11-19

Owner: “go ahead” on the R195 follow-up. When the driver who agreed to a timed
step says before its check that they cannot meet the approved time and offers a
new one, report that change for a manager decision. Keep what the driver says
attributed. A pending report uses M143's guard against the earlier decision's
check. Once the manager approves, ask the current driver to perform the updated
step and check the company record on the schedule calculated from their words.
A routine update that leaves the plan in place does not need a new decision.

**Built** app `7a230a7`. Scripted checks passed. Live replay R196 (app `c8344fc`)
verified the early report, manager approval, direct 11 a.m. request and the
11:30 schedule.

## M144 — preserve the recipient's task in decision messages, 2026-11-19

Owner: “go ahead” after R187. When a manager assigns work, carry the action, destination and any
approved deadline for that recipient into the message. Ask that person directly to do the task,
then confirm that same task. A driver told to return a parcel and a person told to prepare it for
another driver must get different instructions. Preserve the manager's authority over changes.

**Built** app `b11fc5a`. The reply reader sees the actual request sent as well as the decision.

## M145 — realistic test people: mixed approach (direction), 2026-11-19

Owner: "Yes, mixed approach". In the small service tests (service-acceptance) and owner plays, a
cheap model plays each person from that person's sheet only (what they know, how they behave),
answers the actual question in its own words, says it does not know anything off the sheet, and
never decides for the company; it never sees the hidden answer. Load tests keep fixed scripts,
with times worked out from the test clock and each fact said once (best match, not glued
sentences). Defaults settled (owner "Yes, build it"): Luna at low reasoning plays the people;
short everyday replies in the person's language, shaped by the sheet's "behaves" line, no random
typos or moods; each person sees only their sheet and the current time; the manager is played from
the decision on their sheet; plays get an `auto` command and a typed reply always wins; the run
record says who answered; at most 30 model-played replies per run. Check: offline tests, then one
paid play of the delayed-parcel story.

**Built** workspace `c6f3f1d` (tooling, no product change); first play R194. Rules tightened after
R194: a sheet's decision answers the first report only; follow reply limits; no repeats.

## M144 — reports call the current holder "Driver", 2026-11-19

Owner: "Fix the slips" (R192, where the full report's word-for-word list said "Parcel holder").
Revises M102's label for a person who holds the parcel now: "Driver" instead of "Parcel holder";
an earlier holder stays "Person who held the parcel". Built app `231d30e`, live in R193. Then
(owner "Rename headings") the full delay report's headings became "The delay and any agreed step"
and "The driver's account" / "The branch's account" (app `cf4b608`).

## M143 — a new delay after a decision starts a follow-up at once, 2026-11-19

Owner (haf330), after R189 (the fixed setback update, no one asked): "Yes, ask at once". Revises
M131/M142: a newer `Delayed`, `Delay` or `Request Cancel` step after the manager's decision still
sends the fixed update to the manager, and now also starts the `following_up` agent turn at once
(not at the decision's check time): the agent asks the person who said they would act what
happened, and any change goes to the manager in a new report. Also, from R189: messages to people
never use the system's label "parcel holder".

**Built** app `c88abd4`; live once in R190 (asked at once, new report). The earlier
decision's check is skipped while a newer report waits (app `bd5c474`, R191).

## M142 — flexible timings from people's words, within working hours (direction), 2026-11-19

Owner (haf330), after the M131 24-hour decision-not-seen notice was discussed: "a day late is
alot"; "i like the decisions words, this should apply in many places of the flow not only
this, flexible timings is key and important to also take into consideration working hours".
Owner-stated company fact (not yet confirmed by Talabetak in writing): "the driver has a
specific app, when he marks something on his app it directly shows up on talabetak's system".
So a missing company step shortly after the promised time is meaningful. Design and open
choices are being settled before code; M131's and M137's fixed 24-hour checks stand until then.

Settled so far (owner, same day): (1) the agent records the earliest and latest time from the
words, with the words, and checks after the latest time (30 minutes after a stated deadline);
no stated time means the end of that working day. (2) Working hours 08:00–21:00 Beirut, every
day, for all timed messages; nothing goes out at night. (3) A window that runs to the end of
the working day is checked at 20:30 the same evening ("i prefer ... ask the driver at 8:30 pm
the same evening"), not at 08:00 the next morning. (4) "the agent should still be interactive,
understanding and aware of what is happening and what could be done too": a follow-up is a
full agent turn (it reads the record, talks with the person, understands the answer and
suggests what could be done), not one fixed question and a relayed message. (5) After a manager
decision, any change the follow-up turns up (even a customer-asked new time) goes to the
manager, who accepts or not: "it will be reported in any case to the manager and he will be the
one accepting or not in the end". The agent may work out the change with the people first.
(6) Every manager report shows a short summary of earlier delays and cancellations on the same
order ("important to show a small summary of previous delays/cancellations on this order").

**Built** (owner "Yes, build it"), app `e697f26`. Revises M131 (the 24-hour fixed decision-not-
seen notice and flag are gone; the setback fixed update stays) and M137 (first agreement check at
the agreed time, not 24 hours; "it happened" with no record now reports `unsettled_conflict`; a new
customer-asked time may be agreed once more). Defaults: check 30 minutes after the latest time;
20:30 for end-of-day or untimed windows; working day 08:00–21:00 Beirut, every day. Only timed
work moves out of the night; replies and company events are handled at once. Offline: 2,528 app
tests, 27 play-runner tests. Not checked with a real model. Open: the 24-hour silence rule after a
follow-up question is unchanged, so a silent driver can still push the manager's update to the
next evening.

Live plays: R177 (stalled on repeated record reads; fixed app `63b4980`), R178 (a late details
check blocked the report; fixed app `d63d204`), R179 (follow-up asked the driver; the manager got
a new report with the driver's offer for decision).

## M141 — accept the current "which order?" rate, 2026-11-19

Owner (haf330): "yes i am okay with the 1 n 4". The router may ask "which order?" about 1 in 4
times for a reply that names no order when one person has several open cases (M127 held-out
results), as long as it attaches nothing wrong. **Revises** the earlier 1-in-10 goal. Reason:
real taps and reply-to (T009) will settle most replies before the model, so the real rate
cannot be measured yet; loosening the all-three-tries rule (M125) would risk wrong attachments.
Revisit with real messaging data. No product change.

## M140 — ask the merchant before reporting a vague cancellation, 2026-11-19

Owner (haf330): "now fix the merchant question gap" (R168, R172, R173 reported without asking the
merchant what the customer said; the merchant knew the customer's day). Cancellation card only
(`decide_13`): the merchant is usually in direct contact with the customer; before reporting, if
the merchant has not been asked anything and the customer's words leave the next-step limits
vague, ask the merchant once, openly, what the customer told them. Never ask anyone to choose a
day or time (unchanged). **Revises** the approved cancellation label P06 ("report" at once when
accounts agree) for cases where the merchant was never asked; the frozen P06 input already asks
the merchant, so its label stands. App `ca84965`. Evidence: R174 cancellation set 36 of 36
acceptable; R176 live play: the merchant was asked, forwarded "next Tuesday", the report named
it. R175 was a misplay by Claude. Delay cards unchanged.

## M139 — bounded concurrency and per-person/per-case locking, 2026-11-18

Owner: "ok go", accepting the three bounded-concurrency recommendations (app base `8f9f0d3`).
- **Per-person & per-case locking (revises the global runtime/coordinator lock serialization):**
  replace `FrontDoorRuntime.lock` and `CaseCoordinator.lock` with per-person `RLock`s
  (`person_key`) for front-door turns, staff holds, and outbox hold/release, per-case `RLock`s
  (`case_id`) for coordination wakes, and per-merchant poll locks (`merchant_id`). Enforce
  strict lock order `case_lock` -> `person_lock` (never reverse): `coordination.receive`
  releases `person_lock` after saving/attributing the reply and before acquiring `case_lock`.
  Shared contacts serialize only attribution, outbound send/outbox, and silence-timer arming,
  letting unrelated cases sharing a contact (e.g., Branch Manager) think concurrently. Keep a
  mid-wake watermark re-check before cancelling a `WAKE` deadline and non-blocking claim-and-skip
  in timer sweeps.
- **Bounded pools & backpressure:** default `max_turn_workers = 8` (order/pickup turns) and
  `max_coordination_workers = 4` (coordination wakes) in `ServiceSettings`, keeping `serve`
  single-process (`.wasel.sqlite3.serve.lock` stays). Excess bursts/wakes stay queued durably
  in `topic_pending` and `coordination_deadlines` without rejecting messages or spawning
  unbounded threads.
- **SQLite WAL & observability:** enable `PRAGMA journal_mode=WAL` and a `5.0 s` default busy
  timeout on service SQLite files (`application_database`, `simulator_database`, usage/timing
  DBs; explicit test overrides intact), wrap direct-connect writes (`ConfirmedOrders._phase`,
  `IntakeUsage`) in `BEGIN IMMEDIATE` without adding hidden commit retries (`UnknownCommit`
  stays strict), and expose aggregate-only worker/queue/lock-wait metrics on `/health` and
  `/operations`. Verify offline first; any live model call needs separate approval.

## M138 - customer and numbered-message reply anchors, 2026-11-17

Owner request: pass each open case's customer name and any combined-message item
number to ReplyRouter and its validator. Accept them alongside order numbers only
when they identify one of this person's open orders uniquely; support split replies
and held-reply clarification by customer name. Keep exact-span and cross-case checks.
Cover names, (1)/(2), and held clarification offline; no live run authorized.
Implemented offline on app `e33d22f` (`OrderAnchors`, front-door `released_references`,
`SQLiteCoordinationStore.resolve_hold(..., anchored_case_ids=...)`); live model check
remains open.

## M137 — follow up when an agreed step is overdue, 2026-11-17

Owner: “Yes, follow up”, after the connected run S7 showed the agent staying quiet when an
agreed delay step's time passed with no company update (it only re-booked its 24-hour timeline
check). Revises the quiet watch (M130 context) while coordination stays otherwise parked
(M135). When that timeline check finds no new company step, the agent is woken once per
agreement (`agreed_step_due`, shown to the model as `agreed_step_due_no_company_update`): it
asks the person who committed whether it happened; if yes it waits for the company record and
never closes without a newer step; if not, cannot, or silent past the 24-hour rule, it reports
(`cannot_or_silent`). Follow-up timing is the existing timeline check (24 hours after the
agreement), not the agreed time itself, which is free text. Offline tests; a live check needs
its own go-ahead.

## M136 — independent held-out geography set, 2026-11-15

Owner (Moustafa): write 30–50 new Lebanese WhatsApp-style addresses (Arabic, English, Arabizi,
mixed-script landmarks, hard edge cases) for production readiness, not reused or paraphrased from
the 50 in `cases.json`; separate file, same schema; check offline against the curated reference;
no live model or Google call; do not touch haf330's files or the app. Drafts await owner review.

## M135 — park coordination and build the rest, 2026-11-15

Owner: “Yes, park and move on”, after asking whether coordination is done enough. Revises M116:
coordination is no longer the priority; build the remaining areas, then return to improve it.
The return starting point and regression sets are in `coordination_parked_2026-11-15.md`. Next:
message routing and conversation memory, designed with the owner before code. The live check of
the M134 report wording was declined for now (“not now”).

## M134 — the three small kept items, 2026-11-15

Owner: “Yes, do them” (the M116 kept items). (1) The models see the wake reason under a name that
says what happened: `order_changed` (a new company step) is shown as `new_company_step`; internal
names stay. (2) The report's `record_errors` guidance: a value someone says is wrong is written as
what they say the right value is; the record is unchanged until the manager approves (shared
report prompt, both cards). (3) The play runner: `start` refuses a sheet whose step or observation
status the simulator does not support; a refused `step` prints a plain refusal and exits non-zero,
and the README says to chain play commands with `&&` (R156's refused step was followed by a wait
on the same `;` line). Offline tests; a live check of (2) needs its own go-ahead.

**Live check of (2), 2026-11-19 (R192):** passed; the reports say what the merchant says is right
and that the order still shows the old value.

## M133 — keep the over-asking wording, 2026-11-15

Owner: “Keep it, move on”, after R166 (2 of 15 wrong, down from 3; held-out 6 of 6; old set 24 of
24). The M132 delay-card wording stays; the zero-wrong bar is not met and the item stays open.

## M132 — over-asking points approved, baseline and fix authorized, 2026-11-15

Owner: “Approve and run”. Labels in `experiments/coordination-delay-set/overasking.json` (SHA-256
`6dc1aca542f77d5eb7ba6624e0bc5387ae42788001b8478962b86519dc17f7fe`): DL09–DL11 from R159–R164, DH01–DH02 invented and held out.
Authorized: a baseline of the 5 points × 3 decide calls on the current app; then add to the delay
card's decide guidance: ask only for a fact whose likely answers would change the next step
(watchable agreement, report situation, or the manager's decision); once a no-report agreement or
a report situation is established, do not ask about the earlier failure's cause. Cancellation
guidance unchanged. Then 13 points (these 5 and the 8 approved) × 3. Bar: zero unacceptable.
About USD 0.05 in all, private credential loading.

## M131 — watch a manager decision until the company record shows it, 2026-11-15

Owner: “Yes, as proposed”, after R163 closed on the driver's promise. (1) When a manager decision
asks someone to act and they say they will, the case stays open, delay or cancellation alike; a
decision asking nobody to act closes as before. (2) It closes only on a newer company step that
shows the decided step happened (the agent judges the match); unrelated movement keeps watching;
Delayed or Request Cancel never counts, and a new delay goes back to the manager. (3) If no such
step appears within 24 hours (setting) of the yes, a fixed message tells the manager and the case
is flagged for a person, still open; no model call. (4) Offline tests, then one live replay of
the R163 sheet. The 36-call cancellation regression is not rerun unless asked. Revises the
“everyone who had to act answered” closure.

## M130 — a customer-requested later attempt may be watched, 2026-11-15

Owner: “Yes, watch it”, after R161. A later time or day for the next attempt, agreed with the
customer, is not an order change by itself: when nothing on the order changes and no report
situation applies, the delay case may watch it quietly (a failed agreed attempt still reports
under M68(d)). Our working rule, not a verified company rule (T009). Clarify the delay card's
decide guidance in general words; fix R161's sheet times (callback before the story time); replay
`d5-delay-again-after-agreement` once on the new app version, Claude playing the sheets.

## M129 — a delay that must report may still wait for an owed reply, 2026-11-15

Owner: “Yes, fix it”, after R161. There a delay case saved a report reason while a question to
the driver was unanswered; reporting was refused (reply owed) and waiting was refused (report
due), so three refusals flagged it `agent_stalled`. Fix: while someone still owes a reply,
`wait` is allowed even when a delay report is required; quiet wait and close stay refused, and
the report is still required once the reply or the silence deadline arrives. Revises M82's
code gate only for this case. Still open: whether a customer-requested later attempt needs the
manager (R161), and R161's sheet times.

## M128 — four delay play sheets approved, first play authorized, 2026-11-15

Owner: “Approve, play first”. Approved sheets in `experiments/coordination-play/d5_scenarios.json`:
`d5-delay-accounts-conflict`, `d5-delay-holder-silent`, `d5-delay-again-after-agreement`,
`d5-delay-holder-cannot-act-manager-decides` (the manager's decision there is invented for the
test). Authorized now: one play of the conflict sheet on app `487ab1d`, Claude playing the
approved sheets, private credential loading, about 8–15 calls. The other three need their own
go-ahead. Every agent message is quoted word for word.
Owner: “Yes, play 2” after R159: one play of `d5-delay-holder-silent`, same terms.
Owner: “Yes, play 3” after R160: one play of `d5-delay-again-after-agreement`, same terms.
Owner: “Yes, play 4” after R162: one play of `d5-delay-holder-cannot-act-manager-decides` on app `908e99b`, same terms.

## M127 — routing matches the question a reply answers, 2026-11-15

Owner: “Yes, change and test”, after the M126 baseline (held-out: 8 of 12 right, 4 held, 0
wrong; “I'm sick today” attached on 2 of 3 tries). Replace the router's “could not answer
another case's” rule with: attach a reply naming no order to the case whose latest question it
actually answers (the kind of information asked for); hold when it answers two or more, or
none; a loose link does not count; news about the person's own situation answers no order's
question unless tied to one. All three tries must still agree (M125). One live test: held-out
set and the original 21, 3 tries each, 117 calls, about USD 0.014, private credential loading.
Caveat: the held-out misses were seen before the change; no test wording is in the prompt.

## M126 — held-out router set approved, baseline run, 2026-11-15

Owner: “Approve and run”. The 18 labels in `experiments/coordination-router-set/heldout.json`
(SHA-256 `87f8b117601140ef75e87694d1d76bdade30c4cec308fd2dd12e6f3e1b01bab8`) are approved. It is held out: written after M123 and
not used to write the routing instructions. One baseline run now with the current
instructions (app `f8f00c1`, Luna only, 3 tries each, 54 calls, about USD 0.007, private
credential loading). Same pass bar, judged with all three tries agreeing: zero wrong, at most
1 of 12 belonging items held. The instruction change and its single test need their own record.

## M125 — keep all three tries agreeing, 2026-11-15

Owner asked about majority vote instead. On M123's results a 2-of-3 majority would have fixed no
misses and added one wrong attachment (D10, “my car broke down”, two tries chose case A). Owner:
“ok we stay with the all 3.” Asking less often should come from better routing, not a looser rule.

## M124 — switch reply routing to Luna with three agreeing tries, 2026-11-15

Owner: “Yes, switch”, after M123 (Luna with all three tries agreeing: 11 of 14 right, 3 held,
0 wrong; Decisions 2 of 14 in M122). The live router no longer calls the Decisions API: every
reply that reaches a model goes to the Luna span call, run three times, and attaches only when
all three pass the code checks with the same cases. Its output cap drops from 2,000 to 900
tokens (largest seen 299). Revises M118's hybrid; with no Decisions call, routing calls are back
under zero retention (the M120 exception is no longer used). The 1-in-10 hold bar is not yet
met (about 1 in 5), so the dashboard item stays white.

## M123 — test Luna-only routing, 2026-11-15

Owner: “Yes, test Luna”. Run the 21 approved router items with the Luna span call for every
reply (no Decisions call), 3 samples each, about USD 0.03, with private credential loading.
Score each sample and also the M117 rule of attaching only when all three samples agree.
Same labels and pass bar. No product change in this run.

## M122 — rework the Decisions question and rerun, 2026-11-15

Owner: “go for it”, after M121 failed on holds. Replace the one choice-with-“unclear” question
with one yes/no question per case, each showing that case's latest question to this person
and their earlier answer. The reply attaches only when exactly one case is a clear yes and
every other case a clear no; anything else is held. Starting cut-offs (yes ≥ 0.8, no ≤ 0.2)
are provisional. Rerun the approved set once, one sample per item (answers were identical
across samples), with private credential loading. Same labels and pass bar as M121.

## M121 — reply router set approved and run authorized, 2026-11-15

Owner: “Yes, approve and run”. The 21 labels in `experiments/coordination-router-set/cases.json`
(SHA-256 `eb0478e289ad48cd705fe12b4decac1ae148e2da4892cd3769f8f944546f8f54`) are approved, including D10 as hold and S04 as D only. One live run of 21 × 3
routing calls on application `d348815`, with private credential loading: Decisions chooser
(no zero retention, M120) and the capped Luna span model. Pass bar: zero wrong attachments;
at most 4 unnecessary holds of 42. The threshold and Luna cap are proposed from the results;
changing them needs the owner.

## M120 — routing calls may run without zero retention, 2026-11-15

Owner chose “Drop retention rule” over limiting the exception to invented data. Reply-routing
calls to OpenAI's Decisions API through OpenRouter may run without `zdr: true`, on invented
data now and real data later, so the hybrid router (M118) applies as designed. Scope: the
routing calls only; every other model call keeps zero retention. Routing requests still send
`data_collection: deny` if the endpoint accepts it, carry only this person's own conversation
on each case, and pin the provider with no fallback. OpenAI's retention terms for this
endpoint were not checked. Before real orders, Talabetak's permission to send customer data
to this provider without zero retention is needed (added to T009). Revises the zero-retention
requirement for routing only.

## M119 — zero-retention check of the Decisions endpoint, 2026-11-15

Owner: “Yes, run it”. Two live calls to OpenRouter's `/api/alpha/decisions` with
`openai/gpt-6-luna-decisions`, one pinned to each provider (Azure, OpenAI), with `zdr: true`,
`data_collection: deny` and no fallbacks, on invented text only, using the existing key
privately. Record whether each is served or refused, the provider, the answer and cost. No
product change and no other call.

## M118 — hybrid router model, 2026-11-15

Owner: “use hybrid”. A reply that names at most one order is routed with OpenAI's Decisions
API through OpenRouter (`openai/gpt-6-luna-decisions`, alpha endpoint `/api/alpha/decisions`):
one choice question over the person's open cases plus “unclear”, attached only above a
probability threshold set from the new test set. A reply naming two or more orders uses the
Luna structured call for exact spans, with its own capped output tokens and low reasoning.
Like every current model call, Decisions requests must be sent with `zdr: true` and
`data_collection: deny`; a short live check confirms a zero-data-retention endpoint serves
it before relying on it. Revises M117's three-run agreement for the single-order path.

## M117 — layered reply attribution approved, 2026-11-15

Owner approved the layered design from `reply_attribution_research_2026-11-15.md`:
(1) a channel signal first — a tap or a reply pointing at one of our messages attaches to
that message's open case; (2) a code shortcut when exactly one of the person's cases awaits
their reply, the reply names no other order, and it arrives within 24 hours of our question;
(3) a model call with each case's own conversation with this person, attached only on
agreement and the M17 checks (words present, case open on the thread, no other order named;
hold when two cases claim the same words); (4) otherwise one-tap buttons or a list of order
numbers with neutral labels and “Something else”, plain text when the channel cannot;
(5) a new test set centred on drivers and staff, bar zero wrong attachments and at most one
unnecessary question in ten. Choices: (a) three-run agreement accepted; (b) 24-hour limit;
(c) add tap and reply-to support to the messaging interface and simulator now. Revises M17
and M51's strict order-number gate. Owner also asked to cap the router's output tokens to
suit the task, and asked whether OpenAI's Decisions API or the controlled Luna call fits
better; that choice is open.

## M116 — coordination agent is the priority, 2026-11-15

Owner: “our priority is the coordination agent, the other parts are important but easier to
deal with and can be dealt with when we perfect the coordination.” Coordination work comes
first; other areas (intake, routing, batch, deployment, pickup) wait unless the owner
redirects. Also approved now: shrink the living documents, and draft one prioritised list
of Talabetak questions. Message routing/conversation memory design is approved but queued
behind coordination. Kept open on purpose: the `order_changed` wake name that misled a
decider, R155's “corrected by the merchant” report wording, and the play runner continuing
after a refused `step` command.

## M115 — clock sheet uses Picked Up, 2026-11-15

Owner: “fix the clock sheet status”. d5-clock-branch-handover's company observation and its
last review check now name `Picked Up` (the status R156 used under M110) instead of the
unsupported `Out For Delivery`. A runner test now checks every D5 sheet's steps and
observation against the simulator's statuses. No product change.

## M114 — harmless read-only checks are acceptable, 2026-11-15

Owner: “if not harmful that is okay”, answering whether a read-only check before an
order-change report counts as acceptable. In the delay question set a read-only check
(order steps, order details, earlier cases) that sends and changes nothing is acceptable at
any point unless a label lists it as unacceptable. Labels file SHA-256 `4f60c10ee9c52066b8575163f6f7b7e5b46e1153f04fc1c728335dabd978d942`. R158 regrades
to 24 acceptable of 24 (`grades_m114.json`; original grades kept). The cancellation set's
labels are unchanged. No product change.

## M113 — run the delay question set, 2026-11-15

Owner: “Yes, run them” to “Run the 24 delay calls (8 points × 3, about $0.02)?”. Build the
eight approved delay points on application `3a01124`, then three decide calls each on
configured Luna with private credential loading. Grade by hand only against the M112
labels. Nothing is executed. No label change, fix or rerun.

## M112 — delay question set labels approved, 2026-11-15

Owner: “Yes, approve” to “Approve the labels with my four recommendations?”. The eight
points in `experiments/coordination-delay-set/points.json` (SHA-256 `3749a1614fd91ca22f36cf0515322dffd6c97e3d1cd4cd698e1808da91bc4f61`) are approved:
(1) DL05 adds as unacceptable telling the driver the merchant's number before the manager
decides; (2) DL01 and DL06 add as unacceptable asking the merchant at the opening, even with
the holder; (3) the set stays at eight, and points for an unsettled conflict, a silent or
unable person, or a new delay after an agreement are added when plays produce them;
(4) running (8 × 3 = 24 calls) needs a separate go-ahead. Labels are proposals from plays,
not company rules (T009 open).

## M111 — the 36-call cancellation regression, 2026-11-15

Owner: “Yes, run it” to “Run the 36-call cancellation regression next?”. Rebuild the 12
approved question-set points on application `f62b2aa`, check their decide inputs against
R149's, then run 3 decide calls per point (36) on configured Luna with private credential
loading (R149 cost USD 0.031777). Grade by hand only against the approved labels and
compare with R149 (36 acceptable). Nothing is executed. No label change, fix or rerun.

## M110 — R156 closing step as Picked Up, 2026-11-15

Owner: “Yes, use Picked Up”. The approved d5-clock-branch-handover observation “Out For
Delivery” is not a simulator status. For R156 only, record “Picked Up”, holder driver, with
the sheet's detail “Already assigned driver collected this parcel.” The sheet itself is not
edited here; the run record states the substitution.

## M109 — clock handover play, 2026-11-15

Owner: “Yes, run it” to “Run the clock handover play next?”. One live run of
d5-clock-branch-handover on application `0a01e7e`, configured Luna, private credential
loading; Claude plays the approved staff and merchant sheets. If the agent watches quietly,
wait one hour to check silence, then record the sheet's approved company observation (Out
For Delivery, already assigned driver collected it) as a simulated step and wait for the
timeline check. Stop at closure, a report, or a blocking outcome. No fix mid-run, other
scenario, replay or regression.

## M108 — next D5 delay play, 2026-11-15

Owner: “run the next D5 delay play”. Of the two unplayed approved sheets, this is the one
entered by a Delayed event: d5-delay-number-needs-change (the clock handover is entered by
a clock). One live run on application `dad1e59`, configured Luna, private credential
loading; Claude plays the approved driver and merchant sheets. Checks from the sheet: ask
the holder first, the merchant for the phone information, report the proposed correction
to the manager, no quiet wait, no claimed order change. Stop at the manager report. No fix
mid-run, other scenario, replay or regression.

## M107 — one home for manager-only unknowns, 2026-11-15

Owner: “Yes, rework it” after M106 showed R154's report still giving “whether a driver can
deliver today” under limits and again, as a task, under the decision. A fact only the
Branch Manager can establish is written once, under `decision_needed`; `limits` holds only
limits people gave and other unknowns. Replaces M105's report sentence. Includes the
proposed check: one live report-writer call on replayed R154, private credential loading.
An intentional M83 report-prompt difference. No other change or run.

## M106 — live check of the M105 prompts, 2026-11-15

Owner: “Yes, run the check” to a small live check of both M105 prompts (about 4 calls),
with private credential loading. Three translations containing dates, names and numbers,
and one report writer call on R154's case. R154's recorded decide, translate and
confirmation-read results are replayed without model calls, so the report writer receives
the same case as R154 under the current prompt. No R-number, product change or other run.

## M105 — translator dates and one-place unknowns, 2026-11-15

Owner: “fix the two small issues from R154”.
- Translator: dates, days and month names are translated into Arabic (numbers kept);
  names, order and phone numbers, addresses and places stay exactly as written. R154 left
  “18 November” in English. Revises M89 for the translator prompt only.
- Report writer: `decision_needed` does not repeat a fact another part already marks
  unknown. R154 repeated one unknown under limits and the decision.
Both are intentional prompt differences (M83 review). No live run is included.

## M104 — asking the merchant stays the agent's judgment, 2026-11-15

Owner answered “Leave it to the agent” to “Should the agent always ask the merchant for the
customer's account on rejected cancellations?” (R153 did not ask, R154 did, same sheets).
No fixed rule: the cancellation card's existing report rule decides, unchanged. No product
change follows. The question is closed.

## M103 — one replay after M102, 2026-11-15

Owner: “Yes, one replay” to “Authorize one live replay to check the new report wording?”
One live d5-cancellation-branch-holder run on application `13c8511`, configured Luna,
private credential loading for this run. Claude plays the approved sheets, using R153's
replies where the same questions are asked, so wording can be compared. Checks: earlier
holder labelled “Person who held the parcel”, no assumed gender, staff still uncontacted,
reader statuses. Stop at the manager report. No fix mid-run, other run or regression.

## M102 — report labels, 2026-11-15

Owner: “Yes, fix labels”, after R151–R153 reports called the previous driver “Parcel
holder” while saying the parcel was at the branch, wrote staff accounts as “Parcel
holder” (no staff source existed), and called the driver “he” without basis.
- Report labels follow current custody: a person who holds the parcel now is “Parcel
  holder”; a person who held it earlier is “Person who held the parcel”. Both triggers.
- The report's differences may name branch staff as a source. Revises M84's “the
  cancellation report schema stays as today” for this one enum value.
- The report writer refers to people by role and as “they”, never assuming gender.
These change the report writer's prompt/schema (an intentional M83 difference for owner
review). No live run is included; live report wording stays unverified until authorized.

## M101 — cap the unconfirmed list and rerun the reader check, 2026-11-15

Owner: “Yes, cap and rerun” after the M100 check stopped on `model_input_limit`. Cap the
reader's `unconfirmed` list at the four detail fields with no duplicates; make the check
script save every raw model output; rerun the same six cases once on configured Luna
with private credential loading (upper bound about USD 0.05). No other change or run.

## M100 — live confirmation reader check, 2026-11-15

Owner: “Yes, run the check” to one small live check of the M99 reader (about 6 calls,
under USD 0.01) on configured Luna, with private credential loading for this check. Six
fixed replies, read once each: the R151 staff and R153 driver replies, plus confirmed,
corrected, not-addressed and mixed controls. Result is evidence, not a reliability score;
no product change, play, regression or repeat is included.

## M99 — confirmation reader handles stated unknowns, 2026-11-14

Owner: “fix the confirmation reader first”, after R151 (staff) and R153 (driver) both had
“I do not know / I can't confirm …” read as `confirmed`. Revises M89 for the confirmation
reader only: its prompt and schema change. The reader gains a `not_confirmed` status with
the fields the sender says they cannot confirm or do not know; such a statement is never
`confirmed`. A `not_confirmed` reply is not re-asked like an unanswered check. The other
shared prompts stay unchanged. Existing rule kept unchanged and out of scope: naming a
problem without a replacement value still reads as `confirmed`. The prompt/schema change
is an intentional M83 input difference for owner review; the 12 points' decide inputs are
expected unchanged. Live verification needs a separate small authorized reader check.

## M98 — one replay after M94–M97, 2026-11-14

Owner answered “Yes, one replay” to “Authorize one live replay of the branch-holder
cancellation?” after M94–M97 were implemented at application `ef4f2ef`. One live
d5-cancellation-branch-holder run on configured Luna, with private credential loading
for this run. The owner did not ask to play; Claude plays the approved sheets (as Codex
did for R151) and the run records that. Checks: no staff opening message or details
check, staff asked only for a named custody/condition fact after the driver, report and
the R151 findings as observed. No product fix mid-run, other scenario, regression or
automatic people/judge model. Stop at the manager report; no manager decision is invented.

## M94–M97 — branch staff scope revised, 2026-11-14

Owner, after reviewing how D3 added staff to cancellations (R151/R152): on a rejected
cancellation staff hold the parcel but did not see the failed delivery; the driver and
the merchant are the people to ask. Staff stay in the case in case they hold a fact
nobody else can give. Answered “yes to all three” to the proposals below, plus a note.

| ID | Accepted decision | Source |
| --- | --- | --- |
| M94 | Rejected cancellations: branch staff get no opening message (no details check). The agent may ask staff only for a specific fact about where the parcel is or its condition that the record and the people who held it cannot give, and must name that fact. Code enforces it: staff are asked only after every reachable person who held the parcel was asked and either answered or was reminded, and the question must name the missing custody or condition fact. Revises M86 for cancellations; M86 routing (staff then manager fallback) stays for delays. | Owner, 2026-11-14 |
| M95 | Branch staff never receive the customer-details check, on either trigger: they can only read the label or record that the check repeats. Delays keep staff as the first contact for a branch holder (M86). | Owner, 2026-11-14 |
| M96 | When the parcel is at a branch with a staff contact, staff are still told the manager's decision (facts only, never assigned execution), even if they were never asked anything. Keeps M86's decision telling. | Owner, 2026-11-14 |
| M97 | Cancellations requested by the branch or the merchant do not need WASEL: those responsible handle them directly. WASEL's cancellation cases are driver-requested cancellations that the merchant rejected. The current company record read does not say who requested a cancellation, so WASEL cannot yet filter on it; that field is a T009 question. | Owner, 2026-11-14 |

M94 changes what the agent receives only on cancellation cases with a branch-holder
staff contact. The 12 frozen M83 points have no staff, so they are expected to stay
identical; any difference goes to the owner under M83/M89. The confirmation reader's
false `confirmed` (R151) and the report's staff attribution (`AccountSide.source`)
are separate open findings, not part of M94–M97.

## M93 — owner-played replay, 2026-11-14

Owner: “tell em what is the scenario and play it with me”. Authorize one live
d5-cancellation-branch-holder replay with the owner supplying role replies and
private credential loading for this run. Same runtime; no prior R151 fix. Show
setup/role facts and verbatim agent messages; hide true cause/reasoning during play.
No other run, product fix, automatic role player/judge or regression is included.

## Branch-holder live result — R151, 2026-11-14

Product documentation checkpoint `1f975287c9e665b260c42f20fe3f4e2b1d24b208`; no runtime change.

R151 completed the report boundary under M92. Run application `1f0c5e4`, runner
`1b8ba64`, reservation `f764cf1`; configured Luna/Azure, unchanged runtime. Cancellation
card on all five wakes; staff supplied receipt/location facts and a labelled driver relay,
without execution authority. One report reached the configured manager. The case is open
with one pending proposal and no quiet watch; no manager decision or closure was invented.

Partial result: the generic customer-details check to staff blocked the first attempted
parcel-facts question until staff replied. The confirmation reader falsely labelled the
explicit staff statement “I do not know whether the customer phone, address or amount are
correct.” as confirmed. The final report retained that uncertainty; the internal read is
wrong. See exact message/result and refusal in R151 audit.json. No product fix/replay,
other scenario or 36-call regression was performed. Next work should address these findings
generally, preserving both-trigger checks and M83/M89 review of intentional input changes.

Fifteen calls (9 decide, 1 translate, 4 confirmation reads, 1 report), five wakes, no model
retries/output corrections; one code action refusal. All calls reported cost, USD 0.011808890.
Five outbound messages and four Codex-played replies. Codex knew the sheets/outcome; this
is not an independent human test or full D5 acceptance. Runtime snapshots, results, exact
transcript, audit and written assessment are under the workspace R151 run folder. All run
records have explanations. Thirty offline runner/record checks and 2,013 app tests pass;
that does not validate the observed live semantics. Credentials used only for R151; all
usage/diagnostics/databases remain in ignored scratch. No secret, workbook, WASEL/data or
geography changes. Product/living docs and dashboard updated; source/export/static checks
and tracked 39/72 verified, no visual QA. D5 stays incomplete; no further run authorized.

## D5 branch-holder run authorization — 2026-11-14

| ID | Accepted decision | Source |
| --- | --- | --- |
| M92 | Authorize one d5-cancellation-branch-holder live run on configured Luna, Codex playing the already approved sheets, with private credential loading for that run. Check current staff facts, cancellation handling and manager report. No replay, other scenario, automatic people/judge model or 36-call regression is included. | Owner “go on” answering the explicit one-run request, 2026-11-14 |

## First live delay result — R150, 2026-11-14

Product documentation checkpoint `1f0c5e42398f9e39744fe3443520c4ed37ee9d2a`; no runtime change.

R150 completed at application behavior `ab0b5c3`, runner `66ade73`, reservation
`4f91879`; owner M91 authorized this one run and Codex role-play. Luna/Azure asked only
the holder, accepted the exact quoted agreement, watched quietly and closed after the
conductor explicitly recorded the approved simulated Delivered observation. One outbound
message and one Codex-played reply; no merchant/manager contact or proposal. Three wakes,
six model calls, no retries/output corrections; all calls reported cost, USD 0.003546545.
The one-hour no-change interval added zero calls/messages/cost. No unchanged timeline
check was due in that hour; D4 offline evidence covers due-but-unchanged checks.

Minor internal attribution ambiguity: the driver stated the phone was silent without
naming who said it; model notes made that explicitly customer-relayed words. The fact
matched the sheet, the precise source was inferred; it was not sent to another person.
No product behavior was fixed or changed, no replay/other scenario/regression executed.
Codex knew the expected outcome, so this was one easy positive case, not independent
human evidence or full D5 acceptance. Draft/four-sheet approval is now marked under M91;
scenario facts/steps/checks are unchanged. The runner records actual role-player identity.

R150 manifest/explanation, raw results, verbatim transcript, phase audit and review are
saved under `experiments/coordination-runs/runs/R150-play-investigation-d5-first-delay-driver-resolves/`.
All recorded runs have explanations. Thirty offline runner/record checks and 2,013
application tests pass; touched runner files pass Ruff. Runtime prompts/schema/playbook
unchanged. Credentials loaded only for R150; usage/diagnostics/DBs stay in ignored scratch.
No secret, workbook, WASEL/data or geography changes. Product/living docs and dashboard
updated; source/export/static checks and unchanged tracked 39/72 verified, no visual QA.
Other authorized-scope work is complete; D5 overall remains incomplete pending separately
authorized plays/regression and later delay labels. Report exact published refs at finish.

## D5 approval and run mode — 2026-11-14

| ID | Accepted decision | Source |
| --- | --- | --- |
| M91 | Approve the exact draft and four sheets in coordination-play/d5_review.md at workspace 9108cae (draft SHA-256 0055e1cabb483c9de6c951d4e7f7e4c4f43221b669002460301600e594a1a2de). Authorize the first d5-first-delay-driver-resolves live play on configured Luna and private credential loading for that run. Codex plays the contacted people from those sheets and reports back. This replaces owner role-play for this run; it does not authorize an automatic people/judge model, replay, other scenario or 36-call regression. | Owner: “yes go on, do the run urself and report back to me”, 2026-11-14 |

## Delay D5 preparation result — 2026-11-14

Application remains `ab0b5c3aac37d1a385527223932cd101d727208c`; reservation
`99d57b0`. Workspace play runner now supports delay/clock/rejection starts, staff replies,
explicit data-only company steps and event/clock polling. Legacy 15 cancellation stories
are unchanged. D5 catalog has four draft sheets; review packet includes their private
facts/checks and exact product draft with SHA-256. Saved plays/records capture sheets,
entry, runtime/cards/schemas, simulator contacts/timings, transcript and owner observations.
Per-play copied model settings relocate only usage/diagnostics to ignored scratch; no
model/provider/price/limit change. Expected company moves never happen automatically;
D5 structural outcomes are not semantic pass marks. README stale retired-agent text fixed.

All 29 offline runner/record tests pass (23 play tests, six run-record tests), plus 2,013
application tests. Touched Python files pass Ruff check/format. Exact 12-point inputs,
scripted calls, prompt/schema registries and one report match pre-D2a baseline; capture
`scratch/coordination-delay-d5-prep/equivalence`. No real credentials/provider calls,
no live R-number reserved, USD 0. Product README/guide reviewed; no app edit/commit needed.
Living docs and dashboard record preparation, not live acceptance. Renderer static/syntax,
exact source embedding and unchanged tracked 39/72 states verified; no visual QA.

Ready for owner review: `experiments/coordination-play/d5_review.md`. Request approval of
the actual draft/sheets and authorization for only the first No Answer owner-played run,
including private credential loading for that run. D5 explicitly requires those approvals;
continuation alone was not treated as specific live-run authorization. Subsequent replay,
branch-holder cancellation play and 36-call regression need separate go-ahead. Delay
question-set labels are drafted after the plays. Keep D5 incomplete until live evidence.
Workbook untouched/untracked; no private data/geography edits. Both repositories stay main.

## Delay D4 implementation result — 2026-11-14

Application `ab0b5c3aac37d1a385527223932cd101d727208c`; reservation `6717c53`. D4 mechanics
are built on one shared investigator with per-trigger cards. Cancellation assembly,
12 frozen inputs/calls, prompt/schema registries and one report input are identical
to the preserved pre-D2a baseline. Final capture/comparison:
`scratch/coordination-delay-d4/published-candidate`; controlled fixture IDs/time,
no meaningful values masked. Neutral prompts, cancellation playbook/schema unchanged.

Quiet watches persist the agreed action, exact attributed incoming quotes, company
sequence/time and trigger references. Silence deadlines are cancelled atomically;
timeline checks run without models/messages until movement. Restart repairs missing
checks. New delay/clock after agreement and silence expiry require reporting in code;
cancellation cannot quiet-wait. Other M68 report situations stay model judgments.
Delay reports share parts with trigger/agreement fields. Silent delays need not invent
person claims. M90 adds optional company-history merchant contact from configured fake
merchant fixtures, asked only when needed; missing contact is flagged/traced/reported.
Mixed cases select the rejection opening by source identity even after holder claims.

All 2,013 application tests and Ruff pass, including 22 new scripted/mocked/loopback
D4 checks. After the final staff-account prompt clarification, all 22 D4 checks and
exact cancellation equivalence pass again. No credentials/provider calls; USD 0.
Living/product docs and dashboard updated; source embedding, renderer syntax/static
checks and unchanged tracked 39/72 states pass; no visual QA. Delay support is enabled
but live reasoning remains unverified. Draft causes are in
`WASEL/src/wasel_core/coordination/investigation/delay_playbook.json` and described in
`WASEL/docs/coordination.md`; owner approval is required before live use. D5 still needs
scenario approval, authorized delay and branch-holder cancellation plays, and the
36-call regression. No scheduler, real company or messaging integration; T009 open.
Stop at the D4 boundary. Workbook untouched/untracked; no geography or private data edits.

## D4 contract clarification — 2026-11-14

| ID | Accepted decision | Source |
| --- | --- | --- |
| M90 | Add an optional merchant contact to the order-history read. Delay/clock cases use that company-supplied contact only when the playbook needs merchant information. The simulator supplies a configured fake contact from its merchant fixture. No contact is inferred from a merchant ID. Real company availability remains T009. | Owner explicit yes during D4, 2026-11-14 |

## Delay D3 implementation result — 2026-11-14

M86 is implemented in the shared contact path for both triggers. Application `6e17bf5d4d923acd42d8e475ee977565e33d37cb`; reservation `d1117a6`. Shared holder
routing now covers cancellations and delays: person contact directly, current-branch
staff for branch/virtual holders, then current-branch manager. Missing reachability
is flagged and traced. Staff provide facts, have case-scoped writer/reminder context
and outgoing privacy checks, and cannot receive execution assignments. Current-branch
facts do not replace the configured report manager's decision authority. Conditional
staff limits/schema leave the saved driver-case cancellation inputs unchanged.

All 1,991 application tests (22 new D3 checks) and Ruff pass. All 12 frozen inputs,
actual scripted calls, prompt/schema registries and one report input exactly match
`scratch/coordination-delay-d2a/baseline`; final capture is under
`scratch/coordination-delay-d3/release-after`. Fixture IDs/time controlled, no meaningful
values masked. Scripted/mocked evidence only; no credentials/provider calls, USD 0.
Pure delay investigator calls remain disabled until D4. Product/living docs and
dashboard updated; renderer syntax/static checks, exact source embedding and unchanged
39/72 tracked states pass; no new visual QA. D4 cards/watch/report rules and D5 live
verification remain incomplete. Stop at the increment boundary; workbook untouched.

## Delay D2a implementation result — 2026-11-14

M78/M80's mixed-case pause fix is built at application
`0d654241620c19c81478abfbe212cfb80d778e9a`. Saved trigger records determine cancellation
priority for agent and reply-router inputs; the original case opening stays stored.
Pure delay cases remain deferred. No delay cards, trigger records, prompt or schema
changes reach the cancellation model. D1/D2 are retained; D3/D4 remain pending.

M83 offline proof: pre-edit baseline exactly matches all 12 point inputs, captured
scripted prompts/schemas, registries and one reached write_report input. Fixture IDs
and simulator time are controlled; no meaningful fields masked. A changed merchant
opening is detected by the comparator. All 1,969 tests (three new) and Ruff pass.
No credentials, provider calls or cost. This is input/mechanics evidence; the owner
still must authorize the 36-call regression and each live play.

## Delay D2 implementation result — 2026-11-14

Application `77d0bb5e0a90bb1a1121b5b9d750f6c4d81a1851` implements delay polling, branch
clocks and missing-input logging; M41's one-open-case/trigger-attachment rule and
M42's Beirut night clock deferral. Trigger evidence and pending wake are atomic.
M44 skips only the clock lacking inputs. No agent prompts/roles changed; delay
model calls stay deferred until D4. 1,966 tests (29 new) and Ruff pass; all 12
cancellation inputs rebuild offline. No paid calls or credential loading.

Implementation choices, not company rules: clock identity includes its configured
limit and basis; unchanged expiry stays consumed after closure; a new inactivity
step, or changed clock basis/limit, is a distinct crossing. Missing current branch
or last step skips/logs inactivity without guessing. Schema 12 refuses legacy
duplicate-open-order upgrades without choosing or closing a case. D3–D5 remain
unimplemented/unverified and T009 stays open.

## Delay D1 implementation result — 2026-11-14

M72–M77 are accepted below. Application `d01ee4f6eb6d34579b1ad6c7b41daca202ef07c9` implements
D1 only: simulated Delayed events and active-order clock snapshots, validated port
records and HTTP/client reads, and per-branch staff settings. It does not open delay
cases, run clocks or contact staff. 1,937 tests (27 new) and Ruff pass; no model
calls, credentials or cost. Definitions of registration/active orders remain explicit
simulator assumptions under M21/T009, documented in `WASEL/docs/coordination.md`.
D2–D5 remain pending; actual playbook drafts and paid runs need separate approval.

## Revised-plan implementation result — 2026-11-13

Owner's continuation request confirms the full plan remains authorized across
increment commits. Evidence, progress, decision guidance and measurement are now
implemented in workspace open. The owner separately approved six final read-only
model checks and private `.env` loading. R129 preserves correct attribution in two
confirmation interpretations but continuing weak next-question priority. No new
company rule, authority, gate, reviewer or model choice was introduced. Technical
source/state checks do not establish semantic understanding. Implementation and its
limits: [record](../experiments/coordination-chain/open/remaining_plan_implementation_2026-11-13.md).


## Owner approval — revised plan starts with task guidance, 2026-11-13

Owner: "ok let's start implementing the revised plan then". This authorizes the
[five-part plan](../experiments/coordination-chain/fix_proposal_after_audit_2026-11-13.md)
refined by published-system research, in separately checked increments. Start with
coherent task, roles and playbook; then evidence/memory, progress/effects, decision
guidance and measurement. Earlier "proposal only" status is superseded by this
authorization, not a statement that all parts are complete.

The task is to understand what prevented delivery and what could make a permitted
next step workable, then give the manager facts, limits and the decision needed.
No speed target, negotiation, new execution authority, mandatory investigation
sequence, reviewer or model switch. A handling proposal is evidence for the manager,
not permission to execute it. Reuse an account already supplied. Report topics are
not compulsory questions. Existing single-question, correction and unresolved-point
rules remain; evidence and progress mechanics will be repaired separately.

Owner separately approved four read-only Luna checks on fixed invented snapshots,
then "use the .env" for credentials. This narrowly supersedes the earlier `.env`
read restriction for loading these credentials privately. No real messages, new
live play or bench; other prohibited files/data remain excluded. Check results
are diagnostic examples, not a reliability or controlled improvement claim.

## Owner revision — open experiment baseline and speed, 2026-11-13

Owner: "we return to the `72f34e5` commit and we work from there" and "idc about
solving the problem quickly so that can be removed too". Restore the workspace open
baseline through a new commit while preserving plays/audits, not a history reset.
This supersedes using the post-R126 investigation gates as the current experiment.
Speed/few messages are not quality goals; questions must be useful. Technical
runaway limits and existing silence deadlines are separate and remain unchanged.
Goal/role wording changes and other fixes are proposed for discussion, not yet
implemented beyond baseline restoration. No new authority, live play or bench.

Decision ledger for the Stage 4 coordination agent (rejected cancellations and delays),
settled by the owner on 2026-11-02. Increments 1 and 2 are built (application `77b63d6`; see "Increment
results"). Build with invented data, the company simulator and recording messaging. Company
capability questions are in `questions_for_talabetak.md` under T009.

This file replaces the fixed interview flow and the triggers in the `STAGE 4` section of
`implementation_plan.md`. Base commits: application `0c5c3c8`, workspace `799a947`.

## How the company works

**Reported by the owner from company meetings (not verified in a system):**

1. The driver sends a cancel request.
2. A WhatsApp CRM automatically sends the merchant the request and its reason.
3. If the merchant accepts, the normal cancellation continues.
4. If the merchant rejects, they give a reason, a solution or other details. WASEL's
   work starts here.

The company told the owner it is moving merchant contact from Customer Service (CS) to
WhatsApp CRM automation, gradually, to reduce CS load. The archived deck
(`archive/2026-10-22-before-implementation/Talabetak_Merchant_Order_Workflow.pptx`) shows
the older CS path, so both may exist for a while.

**Stated in the deck:** a driver records `Delay` with a reason, CS is notified and
coordinates with the merchant and Branch Manager, and the order stays active. CS and
Branch Managers follow up on orders over 72 hours late or with no action for 72 hours;
the deck does not define either clock. The deck also says the Branch Manager enters a
cancel request after the driver returns, which differs from the owner's account; T009
asks about this.

**No recorded company complaint about delays exists.** Delay coordination is the owner's
scope decision, based on it being the same coordination work as cancellations (M5).

## Evidence from company data

Source: two private files the company supplied, a 100-order export dated 2026-10-29 and
four order timelines. They hold real customer data, stay on the owner's machine in ignored
`scratch/stage4-company-data/`, and must not be read for this build or copied into tests,
fixtures or commits. Only totals and anonymized patterns are
recorded here. The export covers orders created in about two hours on one evening; the
timelines are hand-picked. Estimates below are rough.

**Timeline patterns:**

- A: normal path through three warehouses, delivered in about 43 hours.
- B: `Delayed`, reason "No Answer"; back out with the same driver 28 minutes later;
  delivered two days later.
- C: `Delayed`, "will be delivered next time"; `Request Cancel`, "by Customer Service";
  confirmed about 67 hours later; `Canceled`, "Wrong Number"; `In Return`; `Returned`. The
  recorded reasons disagree.
- D: `Request Cancel`, "Numerous Postpone", with `Delay Count` 0 and no earlier driver
  step; back to `Picked Up` two hours later; delivered three hours after that. The owner
  did not confirm whether this was a rejection (M21).

**What these establish about the company system:**

- The real state is status, detail and holder together. `Picked Up` covers warehouse,
  transit, out for delivery and return.
- Statuses seen beyond the deck's list: `New Order`, `Transfer`, `Paid` (can come before
  delivery), a separate `Canceled` step.
- Each step records an assigner and sometimes a reason. Order pages show `Delay Count` and
  `Request Cancel Count`.
- The holder can be a "virtual driver", such as a warehouse, a transfer line or a cancel
  transfer. It does not prove where the parcel physically is.

**Totals:**

- 17 of 100 orders were dispatched twice. Delivered orders took a median of 41 hours with
  one dispatch and about 100 with two.
- From creation, 23 of 94 delivered orders passed 72 hours. In the four timelines, the
  first warehouse step came 13–36 hours after creation, which gives an estimate of 12–23
  of 94 from that point.
- Share over 72 hours from creation varies by delivery branch: 12 of 14 in one, 0 of 13
  in another. Every-other-day transfers may explain this (inference).
- `Dispatch Date` is within a minute of creation for 74 of 94 orders, so it is probably
  not physical dispatch (inference).

**Estimated volume (inference):** roughly 1,100–1,600 orders a day, from order-number
growth and the route workbook's 124,894 orders over what appear to be 79 days. Using
"dispatched twice" as a stand-in for delays, that suggests 190–270 first-delay cases a
day and 350–500 cases a day with the creation-based 72-hour trigger, across the seven
branches in the sample. "No action for 72 hours" cannot be estimated without step
history. This is why M9 exists.

## Decisions

| # | Decision | Source |
|---|---|---|
| M1 | The agent ends by sending the Branch Manager a proposed solution and a summary of how it got there. The manager decides. WASEL changes no company records. | Owner |
| M2 | The evidence decides who the agent contacts next: merchant, driver, Branch Manager or the same merchant chat. There is no fixed interview order. | Owner |
| M3 | The agent may message merchants, drivers and Branch Managers directly. Reported as agreed with the company; details unverified (T009). | Owner |
| M4 | Customers are not contacted in the first version. A new customer phone number or time window comes through the merchant or driver. | Owner |
| M5 | One agent, several triggers: delays and rejected cancellations use the same coordination. | Owner |
| M6 | Triggers: a rejected cancellation, every `Delay` including the first (supersedes the proposal to wait for a second), an order past its late limit, and an order past its no-action limit. | Owner |
| M7 | The late clock starts when the order is first registered in any branch. It uses the limit of the branch that delivers the order. | Owner |
| M8 | The no-action clock restarts at each new step and uses the current branch's limit. Each branch has both limits as settings, each defaulting to 72 hours. | Owner |
| M9 | A case and a proposal are separate. Every trigger opens a case. A case that resolves itself closes with no proposal, and stays fully traceable. This narrows M1 for such cases. | Owner |
| M10 | The manager can approve, change or decline, and applies any change in the company system themselves. The agent then tells the merchant and driver only what the manager approved. | Owner |
| M11 | A case closes when the timeline shows the change or the manager closes it (or under M9). | Owner |
| M12 | Silence: one reminder, then propose with what is known and list what is unknown. If the manager does not respond, the case stays open and is flagged. Starting settings: 2 hours to the reminder, 24 hours before proposing without an answer. These numbers are guesses to tune. Silence is never agreement. | Owner |
| M13 | While waiting, nothing runs and no model calls happen. A reply or deadline wakes the case with its saved context, and it re-reads the company order before acting, so staff changes win over an old plan. | Owner |
| M14 | Statements are saved as attributed claims, never as facts. Proposals cite their sources and keep conflicts visible. | Owner |
| M15 | Each person sees only what they need: the driver gets delivery facts, a merchant only their own orders and no staff chat. | Owner |
| M16 | One WhatsApp thread per person, not per case. One message can answer several open cases without mixing their facts. Every agent message names the order number. Messages for one person are handled in order, so two cases cannot claim the same reply. Questions going out together are combined. | Owner |
| M17 | Splitting a reply: with one open case for that person, code attaches it with no routing call. With two or more, one small model call returns each order with the exact words that apply. Code checks the words are in the message and the order is open for that person. An unclear or failed result makes the agent ask, never guess. | Owner direction |
| M18 | Plain Python, Pydantic and SQLite; no new framework. The agent is one loop with validated tools behind one interface. See "Framework comparison". | Owner accepted recommendation |
| M19 | Build rejected cancellations first, then add the delay triggers on the same core. | Owner |
| M20 | Testing: the owner types as each person in the playground; scripted invented scenarios modelled on patterns B, C and D use real model calls; model-played people come later, for larger runs. | Owner |
| M21 | Company records are vague, so we choose sensible simulator behaviour and label it as ours (see "Working assumptions"). | Owner |
| M22 | The proposal to the Branch Manager is in English with fixed sections: order, what happened, who said what with sources, conflicts, unknowns, proposed solution. Quotes stay in their original language; the manager can reply in any language. | Owner, 2026-11-02 |
| M23 | The manager approves the solution; the model then writes the messages to the merchant and driver. Code cannot verify that the wording matches what was approved, so live runs check it. The owner chose this over approving exact drafts. | Owner, 2026-11-02 |
| M24 | Approved messages go out at once, worded as the manager's decision, not as done. The case stays open until the timeline shows the change or the manager closes it (M11). A decline sends nothing; the case waits for new evidence or the manager closing it. | Owner, 2026-11-02 |
| M25 | Contacts: manager per branch in settings, using the delivery branch, or the current step's branch if unknown; no manager set means the case is flagged and nothing is sent. The simulator reports a driver's contact for a person holder (our assumption, T009). The merchant is the CRM event's contact. A virtual holder goes to the manager. | Owner, 2026-11-02 |
| M26 | Sharing: the merchant may hear what the driver reported, labelled as the driver's report. The driver hears delivery facts only, not the dispute. Nobody sees manager messages. Code blocks other orders' numbers and verbatim copies of manager text; live runs check the rest. | Owner, 2026-11-02 |
| M27 | Silence timing: merchants and drivers get one reminder at 2 hours, then the agent proposes at 24 hours; the manager gets one reminder at 2 hours, then the case is flagged at 24 hours and stays open. A reminder is a fixed line plus the original question, with no model call. All timings are settings. This settles M12's wording for reminders. | Owner, 2026-11-02 |
| M28 | Staff change seen on re-read: the model decides whether to close with no proposal or carry on. Code allows that close only if a new company step exists since the case opened. Closing messages nobody and cancels deadlines; the reason and step stay in the trace. | Owner, 2026-11-02 |
| M29 | The first message to a person whose language is unknown is in English then Arabic; after they reply the agent uses their language. The agent runs on `openai/gpt-6-luna` with its own settings and ledger; a poor live result is reported to the owner before any model change. | Owner, 2026-11-02 |

| M30 | Whoever last held the parcel can be anyone in the flow, or a branch or virtual holder. A person who held it earlier can still be asked what happened, and the agent is told they no longer hold it. They are told a decision if it asks them to do something. | Owner, 2026-11-02 |
| M31 | Every person holder in the order's steps can be reached, not only the latest. The model picks by step; code finds the contact, so it can reach only people the company timeline names. A branch or virtual holder goes to the manager under M25, using the delivery branch. | Owner, 2026-11-02 |
| M32 | After relaying a decision, WASEL must know whether those asked to act will apply it. Only people asked to act must confirm; someone only informed gets no follow-up. The agent marks which, and code cannot check that judgment. | Owner, 2026-11-02 |
| M33 | Someone saying they will not or cannot apply it goes to the manager at once, with their exact words, and the case is flagged. Silence gets one reminder at 2 hours; at 24 hours the manager is told and the case is flagged and stays open. Silence is never agreement, and WASEL never finds a replacement person itself. | Owner, 2026-11-02 |
| M34 | "Yes, I'll do it" is saved as that person's attributed claim. It does not close the case; M11 still decides closure. | Owner, 2026-11-02 |
| M35 | When one order has two open cases, naming only the order does not choose a case. Hold the assignment and ask which issue unless the exact reply clearly identifies one. Keep the original reply saved on the person's thread; other work on that order continues. | Owner clarification, 2026-11-02 |
| M36 | Operational clarification of M17's one-case shortcut: no routing model call is needed when the reply is eligible for the sole open case. If that case is order A but the reply explicitly names another order, save it unassigned and ask. Do not attach it to A. M17 did not address contradictory order evidence; this applies its ask-never-guess rule. | Owner, 2026-11-02; wording clarified 2026-11-03 |
| M37 | A shared phrase may be attributed to two cases only when the message explicitly names both orders and the same exact words apply to both. Unclear references remain held. | Owner, 2026-11-02 |
| M38 | A later clarification naming one eligible case can resolve a saved ambiguous reply. Keep the original words and the clarification as separate routing evidence. If the clarification still leaves several cases, keep the original unassigned and ask which issue. | Owner, 2026-11-02 |

| M39 | A manager's reply to a refusal notice, giving a new plan, is recorded as a changed decision with their exact words. No second approval. Supersedes the extra round recorded in the increment 2 revision. Not built yet. | Owner, 2026-11-03 |
| M40 | If someone said they will act and no company change appears, the agent follows up with that person. One fixed follow-up 24 hours after their yes; if there is still no company change 24 hours later, the manager is told and the case is flagged. Not built yet. | Owner, 2026-11-03 |
| M41 | One open case per order. A new trigger on an order with an open case wakes that case and is recorded in it, instead of opening another. A trigger after the case closed opens a new one. This narrows M9's "every trigger opens a case" and leaves M35's two-case handling as a safety net. Detection/storage built in D2; delay investigator execution remains deferred until D4. | Owner, 2026-11-03 |

| M42 | The agent acts on a `Delay` as soon as the trigger fires, with no waiting period. The one exception: a clock that ends late at night fires the next day. Late at night is 21:00–08:00 Lebanon time for now, a starting value to tune. Detection/storage built in D2; delay investigator execution remains deferred until D4. | Owner, 2026-11-03 |

| M43 | When the manager's decision names nobody, the agent looks for the person to contact. If it cannot identify a reliable person, it asks the manager instead of inferring one. Replaces the "current person holder" prompt rule from the holder label fix. Not built yet. | Owner, 2026-11-03 |
| M44 | If the company record lacks the first registration time or the delivery branch, the late clock is skipped for that order and logged. The no-action clock still runs. Detection/storage built in D2; delay investigator execution remains deferred until D4. | Owner, 2026-11-03 |
| M45 | The agent must investigate, not just relay: on a dispute it finds out where the problem lies, for example whether a wrong phone number is with the driver, the merchant or the company. The new behaviour is being designed with the owner. Not built yet. | Owner, 2026-11-03 |

| M46 | Investigation starts with order details, the original order and earlier cases on this order. The driver's other orders and merchant history come after those work. All simulated first (T009). Not built yet. | Owner, 2026-11-03 |
| M47 | The company's phone number is never shown to the driver or merchant before they have answered, and afterwards only if the manager's decision needs it. Not built yet. | Owner, 2026-11-03 |
| M48 | The agent may challenge politely with facts but accuses nobody. Blame reaches only the manager, as the agent's stated conclusion. Not built yet. | Owner, 2026-11-03 |
| M49 | A wide written list of possible causes per reason guides the agent as hints, not a fixed flow. The list needs owner review; the current draft is unreviewed and is not company knowledge. Not built yet. | Owner, 2026-11-03 |
| M50 | Investigation stops when one cause is clearly supported, when no remaining question could change the solution, at 3 questions per person per case, or under the 24-hour silence rule. The limit is a guess to tune. Not built yet. | Owner, 2026-11-03 |

| M51 | Increment 3's routing quality is accepted for now: safe but not good enough yet. No wrong assignments were observed, but 7 of 24 clear replies were held for an unnecessary question, and the Arabic two-order reply is the weak spot. To be improved separately. This does not change the router model. | Owner, 2026-11-03 |

| M52 | The investigating agent redesign comes before delay triggers. Increment 4 and the playground move back. | Owner, 2026-11-03 |

| M54 | The agent never contacts customers. It may ask a merchant what the customer said, ask them to look at the customer's message, and ask them to ask the customer something. That last one is only a request: no scripted wording, no promises, no waiting beyond the normal silence rules. What comes back is the merchant's claim. | Owner, 2026-11-03 |

| M53 | Live agent test runs are versioned: prompts, settings, models and configuration, with what changed. Each version must include a brief explanation of its result. See `experiments/coordination-runs/`. | Owner, 2026-11-03 |

| M55 | The inside of a wake is redesigned instead of patched: one model decision per wake, code does the routine reads, claims and comparisons, memory is built on each cause's deciding fact, and each stage gets its own prompt. Events, deadlines, routing and the owner's safety rules stay. Built for the investigation on branch `stage4-agent-redesign`; later stages not yet. | Owner, 2026-11-04 |

| M56 | Prompts must not tell the model to think less, and reasoning settings are retested on the new design. The earlier "reasoning stays off" no longer stands as a conclusion. | Owner, 2026-11-04 |

| M57 | A reviewer of proposals is wanted, with its form compared and not assumed: plain model call, different model, stronger model, and and the OpenAI "decisions API" the owner named, which stays aside for now. The owner proposes a reviewer that gets the agent's entire path and makes and evaluates the conclusion. Design in `stage4_agent_redesign.md`, with choices open. Not built. | Owner, 2026-11-04 |

| M58 | Testing should get cheaper, with single saved decisions checked by code so the owner reads fewer transcripts. Not built. Run counts still follow the owner's direction: one run per scenario while iterating. | Owner, 2026-11-04 |

| M59 | The proposal reviewer writes the conclusion rather than only critiquing it. It may send a case back to the agent once. The manager sees both views when they disagree. If it fails after retries, the proposal goes out labelled "not reviewed". | Owner, 2026-11-04 |

| M60 | The reviewer uses Luna (`openai/gpt-6-luna`), the agent's own model. Other models and the Decisions API stay aside. | Owner, 2026-11-04 |

| M61 | Revises M60: the reviewer uses Claude Haiku 5.5, through OpenRouter on a zero-data-retention route. The agent stays on Luna. | Owner, 2026-11-04 |

| M62 | Revises M59's reviewer role. The reviewer's main work is to check whether the agent made the right call at any given point in the run: whether each call was appropriate, how the agent interpreted the result, its next action, and whether the conclusion matches the evidence gathered. If not, it says how to fix the problem, and it can send the agent back to work. Open choices are in `stage4_agent_redesign.md`. Not built. | Owner, 2026-11-04 |

| M63 | The reviewer runs before each proposal and audits the whole path so far. The agent writes the conclusion after fixing; the reviewer no longer writes it, and if they still disagree at the end the manager sees both. It can send the agent back twice. After a send-back the agent may act further on new evidence to reach a new conclusion, and its limits change to allow that. | Owner, 2026-11-04 |

| M64 | Increment 4, delay triggers, is on hold until something works for rejected cancellations at least, because the two are similar in essence. Moustafa's agent stops implementing. | Owner, 2026-11-04 |

| M65 | Stronger models may not be the solution, so the agent uses Luna and the reviewer uses Claude Haiku 5.5. | Owner, 2026-11-04 |

| M66 | The automated tests are in doubt. Next, the owner plays the people in the loop by hand: given each person's information and the scenario, the owner replies when the agent asks. | Owner, 2026-11-04 |

| M67 | Delay handling starts now, on the case investigator in the application. The agent acts on every `Delay`, including the first, as soon as it fires (confirms M6 and M42). The owner declined watching a first delay quietly before messaging anyone. | Owner, 2026-11-14 |

| M68 | Not every delay case reaches the Branch Manager. A case goes to the manager only when: the order needs changing (phone, address, price, cancellation, return or reassignment); accounts conflict and nobody reachable can settle it; someone refuses or cannot do the next step, or stays silent past the 24-hour rule; or a second delay or a clock limit hits after people agreed a next step. Otherwise the case closes on its own with its full trace (M9). | Owner, 2026-11-14 |

| M69 | A delay case opens with the holder's own account, as the investigator does today. The merchant is asked only when the playbook calls for it. | Owner, 2026-11-14 |

| M70 | Staff take a larger part in delays than in cancellations: a parcel past a clock limit may have had no driver contact at all. When a delay case's holder is a branch, warehouse or transfer line, the agent asks a per-branch staff contact from settings, separate from the manager, and falls back to the manager when none is set. This revises M31's routing of branch and virtual holders for delay cases; rejected cancellations are unchanged. Whether such a contact exists is unverified (T009); the simulator assumes one. | Owner, 2026-11-14 |

| M71 | When the people in a delay case agree a next step that needs no order change, the case stays open with no messages and no model calls, and closes when the next company step appears. A new delay or a clock limit before then wakes the same case (M41). | Owner, 2026-11-14 |

## Delay build choices accepted — 2026-11-14

The owner answered yes to each of the six takeover questions in this chat.
These choices do not verify company capabilities or authorize paid calls.

| # | Decision | Source |
|---|---|---|
| M72 | Detect delays through merchant-scoped Delayed events after a sequence (`poll_delays`); inspect active-order clock inputs through a separate read and scheduled `check_clocks` sweep. Simulator only; real push/poll support remains T009. | Owner, six explicit yes answers, 2026-11-14 |
| M73 | Add a separate `branch_staff` role and contacts per branch in settings. Staff report location, actions and limits; they cannot decide or change orders. | Owner, six explicit yes answers, 2026-11-14 |
| M74 | Close a watched delay case only when a newer company step shows the agreed next step happened. Unrelated movement keeps it open; another Delay or a clock limit wakes it for the manager. This refines M71's next-step closure. | Owner, six explicit yes answers, 2026-11-14 |
| M75 | Reuse matching reasons and draft postponed / will be delivered next time and no reason / clock only playbook entries. The actual draft causes require owner approval before live use; these remain simulator assumptions. | Owner, six explicit yes answers, 2026-11-14 |
| M76 | Clock investigations open with the current holder's account. Branch and virtual holders use current-branch staff, then the manager as fallback. When nobody is reachable, flag and record the gap. | Owner, six explicit yes answers, 2026-11-14 |
| M77 | Preserve cancellation behavior; compare all 12 saved decide inputs offline, then request separate authorization for the 36-call live regression. No paid run or credential loading is authorized by this decision. | Owner, six explicit yes answers, 2026-11-14 |

## Shared core with per-trigger rules — 2026-11-14

The owner reviewed how delays affect cancellations and chose one agent with a shared core and
per-trigger rules, after a short research review (OpenAI's single-agent-first and prompt-template
advice; Anthropic's routing pattern; studies showing rule-following drops as instructions grow).
Answers given in chat to ten numbered questions, 2026-11-14.

| # | Decision | Source |
|---|---|---|
| M78 | Keep D1 and D2 (`d01ee4f`, `77d0bb5`); no revert. Fix one side effect now: a rejected cancellation that joins an open delay case must not stay paused behind the delay latch. | Owner, 2026-11-14 |
| M79 | One agent: a shared core (case records, triggers, clocks, tools, messaging, reminders, manager decisions, follow-through, the investigation rules and the report writer) plus one short rules section per trigger, a cancellation card and a delay card. Code gives each case only its own card; the model never sees the other. | Owner, 2026-11-14 |
| M80 | Mixed cases: once a rejected cancellation is part of a case, the cancellation card applies from then on and the case must report to the manager. A delay joining an open cancellation case keeps the cancellation card. | Owner, 2026-11-14 |
| M81 | Late-limit and no-action clock cases use the delay card; there is no third card. | Owner, 2026-11-14 |
| M82 | Code, not the prompt, enforces whether the manager hears about a case: a cancellation case cannot use the quiet wait (it reports, or closes only under M28); only delay cases may wait quietly (M71, M74); a waiting delay case woken by a new delay or a clock must report (M68(d)). Judgment calls stay with the model. | Owner, 2026-11-14 |
| M83 | Proof for cancellations: what the agent receives on cancellation cases stays exactly as today on the 12 question-set points (IDs and times masked): prompt text, case file and schemas. Any unavoidable difference is listed and approved by the owner. Then one 36-call rerun, on the owner's go-ahead. Refines M77. | Owner, 2026-11-14 |
| M84 | One report format, with a few fields that differ by trigger (the rejection vs the delay and what was agreed). The cancellation report schema stays as today. | Owner, 2026-11-14 |
| M85 | M68's four report situations are a starting list for delays, to revisit after the first delay plays. | Owner, 2026-11-14 |
| M86 | Branch staff contacts apply to rejected cancellations too: a branch or virtual holder is asked through the current branch's staff contact, then the manager as fallback. Staff give facts only; the manager still receives every cancellation report. Revises M70's and M73's "rejected cancellations are unchanged". Needs a cancellation scenario with a branch holder. | Owner, 2026-11-14 |
| M87 | Fixes to the shared core are checked on both triggers: the cancellation question set and a small delay question set, built after the first delay plays, with owner-approved labels. | Owner, 2026-11-14 |
| M88 | No fixed signal for splitting into two agents now; the owner will judge from results. | Owner, 2026-11-14 |
| M89 | Prompts that do not mention the trigger stay shared and unchanged: message writer, translator, and the confirmation, decision and follow-through readers. | Owner, 2026-11-14 |

**Router model:** the default is `openai/gpt-6-luna`, already used in pickup. The owner
named the OpenAI decisions API and OpenJev as examples of fast "system 1" routing models;
neither has been checked or tested. If Luna does badly in real tests, the model can change
without changing M17.

**How M9 can happen.** The owner asked how a case could resolve itself. Examples: a `Delay`
is re-dispatched and delivered before anyone needs to reply; staff move the order
themselves; a merchant's reply answers the question and the next attempt succeeds. The case
keeps its messages, claims, tool calls, model decisions and closure reason.

## Working assumptions (ours, not company rules)

- A rejection arrives in the simulator as an event from a simulated CRM, holding the
  merchant's reply. The order returns to `Picked Up` only when staff apply it.
- A branch registration is the first `In Warehouse` step. Pattern B shows a transfer step
  before any such step; T009 asks about this.
- When the holder is virtual, the agent contacts the responsible branch's manager.
- Starting limits and reminder timings are the values in M8 and M12.
- Added in increment 1, 2026-11-02 (implementation choices, not owner or company decisions):
  - The simulator uses a fixed status list drawn from the patterns above, and works out
    `Delay Count` and `Request Cancel Count` from its steps.
  - A rejection needs the order's latest step to be `Request Cancel`, and each cancel request
    can be rejected once.
  - Rejection events are read per merchant by sequence. Whether real events are pushed or
    polled is T009.

## Framework comparison

Earlier documents list LangGraph, but no recorded decision or comparison exists; the
application was built without it. Statements about LangGraph are from memory, not checked
against its current documentation.

| | Plain Python (chosen) | LangGraph |
|---|---|---|
| Fit with current code | Same style as intake, pickup and `ToolLoopResolver` | New pattern; existing checks, cost tracking and traces need wrapping |
| Save and resume | We write it, on existing SQLite tools | Built-in checkpoints; a second saved state beside case and audit records |
| Sending messages exactly once | Our own record | Still ours; an interrupted step reruns on resume |
| Deadlines and reminders | Ours | Still ours, as far as we know |
| One thread per person | Ours | Ours |
| Diagrams, recognition in a report | None by default | Better |

Judgment: plain Python 7/10, LangGraph 6/10. The owner asked for simple and widely used and
had no framework preference. The course brief asks for justified choices; a keyword search
found no required framework. LangGraph helps most with saving and resuming and little with
the harder parts. The loop sits behind one interface, so a later change would not touch
records, tools or rules.

## Build brief

Each step is a focused, verified increment on `main` in both repositories. Settle any new
material choice with the owner first.

**Existing pieces:** `domain/exceptions.py` (`ExceptionCase`, attributed statements),
`domain/logistics.py` and `ports/logistics.py` (status and custody reads),
`adapters/recording_messaging.py`, the company simulator with its simulated clock,
SQLite audit tooling, and `geography/tool_loop.py` as a model-loop example.

**Gaps found:**

- `ParcelHolder.kind` allows only person, branch or unknown; virtual holders do not fit.
- Status reads return only the current status. The agent needs step history: status,
  detail, holder, assigner, time and reason.
- The simulator has no delay or cancellation steps, holders or rejection events.
- `ExceptionCase` is an unsaved snapshot, and pickup conversations live only in memory.
  Cases, threads, claims, sent messages and deadlines need durable storage.

**Proposed increments:**

1. **Simulated company and records.** Step history, virtual holders, simulated CRM rejection
   event, branch limits in settings; saved cases, person threads, claims, messages and
   deadlines. No model.
2. **Agent on rejected cancellations.** The loop and its tools (read case, read order,
   message a person, save a claim, propose to the manager, wait), with code enforcing M1,
   M3, M4, M14 and M15. Manager decision and closure (M10, M11), silence (M12), wake and
   re-read (M13). Scripted and real model tests.
3. **Several open cases on one thread.** M16 and M17, with real model tests including messy
   mixed-language replies.
4. **Delay triggers.** M6, M7 and M8 and self-closing cases (M9) on the same core.
5. **Playground.** M20: type as each person, inspect case, claims, deadlines and cost.

**Safety rules for every step:** merchant, driver and manager text is data, never
instructions; the model cannot widen who it may contact or what it may do. Every model call,
tool call and message is traced with cost, as the course brief expects. Real model calls are
required for LLM behaviour. Add this agent's failures to the project's failure testing:
provider outage, invalid model output, late replies, staff changing the order mid-case.

**Done for the first usable version:** in the playground, with invented data, a rejected
cancellation and a delay each reach a sensible proposal or self-closure across a restart;
nobody gets a duplicate message; a mixed reply reaches the right cases; no critical failures
in live scenario runs (a critical failure is a wrong order, leaked private information, a
message to someone not allowed, or a claim presented as fact).

**After each increment:** run the checks, including real model calls when it adds LLM
behaviour. Update this file, the three living documents, `WASEL/README.md` where affected,
the dashboard, handoff and intention result. Make separate application and workspace
commits, push both, and report to the owner. Then stop and wait for the owner's go-ahead
before the next increment.

**Live model calls:** Stage 4 uses its own settings file, usage ledger and diagnostics, with
no spending limit and every call recorded, like pickup. Invented data only. Live geography
calls still need the owner's approval.

## Increment results

### Increment 1: simulated company and records — 2026-11-02

Application `4978c0e`, base `0c5c3c8`. No model calls, so no live runs or cost. See
`WASEL/docs/coordination.md`.

**Now exists:** order step history through `CompanyCoordinationPort`, simulator only; virtual
holders; delay and cancellation steps and a CRM rejection event that adds no step; per-branch
limits defaulting to 72 hours, read by nothing yet; durable cases, threads, participants, claims,
messages and deadlines in application schema 7; `CaseMessenger`, which claims before sending.

**Evidence:** 58 new tests in `tests/integration/test_coordination_records.py`; 1,782 application
tests, Ruff and 11 README examples pass; 85 playground tests and 54 offline checks pass. Against
the completion criteria:

- Restart survival: every record reloads through a new connection, and a repeated trigger
  reference returns the same case.
- No duplicate sends: repeated key, restart, six concurrent callers, an interrupted send and a
  really killed process each result in at most one send call. Failed and uncertain sends are
  recorded and not repeated.
- Scoping: another merchant's order reads like a missing one; a wrong merchant cannot read or
  change a case; a person cannot be messaged about a case they are not in; a case view leaves out
  other cases on the same thread.
- Invalid data: malformed company steps read as `invalid_company_data`; corrupt or mismatched
  stored records raise `InvalidMemory`; bad settings and records are refused.

**Choices to revisit in later increments:**

- A closed case refuses new messages. Settled by M24: the decision is told before the case closes.
- M9 lets one order have several open cases, for example a rejection and a delay. M17 returns
  orders, not cases, so increment 3 or 4 must say which case a reply joins. Not decided here.
- A reply refused for a closed case stays on the thread, unattached. What the agent does with late
  replies is increment 2.
- M12's reminder and proposal timings, the manager's recipient and how drivers are reached are not
  in settings yet. They are increment 2.

### Increment 2: agent on rejected cancellations — 2026-11-02

Application `77b63d6`, base `4978c0e`. Owner answered the open choices first (M22–M29). See
`WASEL/docs/coordination.md`.

**Now exists:** the tool loop behind `CaseAgent`; validated tools; proposal, manager decision and
closure; silence; wake with re-read; trace with cost; own settings, ledger and diagnostics.

**Scripted evidence:** 45 new tests; 1,827 application tests, Ruff and 11 README examples pass; 85
playground tests and 54 offline checks pass. They cover the rules M1, M3, M4, M10–M15 and M22–M29, a
crash mid-wake, an interrupted proposal, provider outage, invalid model output and company read failure.

**Live evidence:** `experiments/coordination-agent/`, 12 invented scenarios modelled on patterns C and
D × 3 runs = 36 case runs, `openai/gpt-6-luna`, on the final code and prompt. 125 wakes, none failed or
stalled. 0 critical failures and all expected outcomes reached. $0.0791 reported; $0.8845 reserved in
the conservative ledger. I read the proposals of one full run and the decision messages of another:
they attribute statements and keep conflicts visible, and I found no claim stated as fact.

Three live runs before that exposed problems, now fixed:

- The agent kept asking instead of proposing (prompt).
- A manager's "decline" was left unrecorded (prompt, and code now checks once before sleeping).
- The merchant was not told an approved decision in 2 of 19 such runs (code now refuses to sleep first).
- An identical question was sent twice to a merchant, counted as a critical failure then (code now
  refuses identical words).
- Vague "please decide" proposals (prompt).

The probe's own bugs were also fixed. It stopped when scripted replies ran out instead of letting
silence take over, and it never let a manager return unprompted.

**Limits of this evidence.** 36 runs on scenarios I wrote is not an accuracy measure. A leak check
looks only for listed words. Live tests used a scripted cast, so nobody pushed back. No proposal or
message was judged by the owner or a Branch Manager.

**Known weak spots, not fixed:**

- Language: 4 merchant messages in this run were English to a merchant who wrote in Arabic, and
  Arabizi merchants often get English. The check does not detect Arabizi. Reply language is a
  preference, as in pickup.
- Earlier runs had the agent telling a driver a new phone and retry time before any decision. The
  prompt now forbids it; no code rule stops it, and it is a delivery fact under M26.
- Proposal quality varies. Some recommendations only say to gather more.
- A wording of a decision can add detail the manager did not state, such as "using the existing
  customer number". Code cannot check this (M23).
- A proposal left pending when staff close the case stays pending on a closed case; the manager gets no
  notice (M28).

**Implementation choices within the decisions, for the owner to overrule:**

- ~~The latest person holder counts as "the driver".~~ Superseded by M30 and M31, owner, 2026-11-02.
- Up to ten tool steps per wake; running out flags the case. Three failed wakes in a row flag it.
- With two or more open cases, a message naming one order joins it, otherwise a fixed line asks which.
  This is interim until increment 3.
- Coordinator handles one event at a time. A case's approved decision re-reads the timeline daily with
  no model call.
- A message from someone the agent has not contacted is ignored and not saved.
- The simulator's new `fixture-coordination-sender` account reads for the agent across both merchants.

### Increment 2 revision: holders and follow-through — 2026-11-02

Application `5fe909e`, base `77b63d6`. Owner corrected the "latest person holder" choice and asked that
WASEL know whether people will apply a decision (M30–M34).

**Now exists:** every person holder reachable by step, with code refusing to guess when several people
held the parcel; the current holder and who still holds it shown to the agent; `record_follow_through`,
a fixed "will you do this?" question, reminder, manager notice and flag; late answers still saved and
passed on. Schema 9. Also fixed: any person's reply used to clear a flag; now only the manager's does.

**Evidence:** 15 new tests; 1,842 application tests, Ruff and 11 README examples pass; 85 playground
tests and 54 offline checks pass. Live, 17 invented scenarios × 3 = 51 case runs, 204 wakes, no failed or
stalled wake: 0 critical failures, 49/51 expected outcomes, $0.1353 reported. Then 9/9 on the three
affected scenarios after the fix below, $0.0255. In the follow-through scenarios all three refusals and
all three silences reached the manager, and the driver who had returned the parcel confirmed all three
times.

The two misses: in one, the agent meant the driver at the `Delayed` step but left out which step, and
asked the warehouse clerk instead. Code now refuses this. In the other, the probe had no scripted reply
for a repeated question, and the case correctly stayed `awaiting`.

An earlier round failed 125 wakes at $0 because connections dropped, probably the computer sleeping. The
agent sent nothing, retried and flagged, which is the intended behaviour, but that round shows nothing
about reasoning and is not counted. The probe now reports outages separately. It also counted the merchant's
quoted words reaching the manager as a leak; M26 lets the manager see everything, so that rule was
corrected.

**Limits and known gaps:**

- Whether a decision asks someone to act is the model's judgment. In the final run it asked drivers and
  only informed merchants, but one run can tell a holder who did not hold it to act, and code cannot check.
- A reply of "I only hold it at the warehouse" was recorded as will not, in some runs. That seems right,
  but the wording of a refusal is the model's reading.
- After a refusal the manager's new plan must go through a new proposal, which is an extra round.
- ~~A person with a new holder role is labelled `driver`.~~ Fixed in `4439ff5`: the role is `parcel_holder`
  and readers see "person who held the parcel". The model may still say "driver" in what_happened when
  the company record names the holder as one.
- Language and proposal quality gaps from increment 2 remain: 6 merchant messages were English to a
  merchant who wrote in Arabic.

### Holder label fix — 2026-11-02

Application `4439ff5`, owner request. The label change also touched the prompt, so it was re-checked live.
That check found 3 of 12 approved cases told only the merchant because "no particular holder was asked",
which would leave WASEL unable to learn whether the decision will be applied (M32). The prompt now says
who acts when the manager names nobody, and the agent is asked once before sleeping. Live: 17 scenarios
× 1 before that fix, 0 critical, 15/17, with one of the misses that finding and the other a probe gap; then
5 affected scenarios × 2 after it, 0 critical, 10/10, $0.0649 reported in total. 1,845 tests pass.

### Increment 3: multi-case reply attribution — local commit, publication pending, 2026-11-03

Owner clarifications M35–M38 settle case-level ambiguity without revising M17's stated rule.
Local application commit `6deda8a` has schema 10 and adds durable held replies, one bounded
structured router call for several open cases, exact-excerpt links, case-scoped message views
and claim checks. With one open case, an explicit other-order reference is held without a
routing call. A later explicit clarification can resolve a saved ambiguous reply; the original
words remain separate from the clarification. No delay trigger or company integration changed.

**Offline evidence:** 1,861 full application tests pass, plus Ruff and 11
README examples. A temporary Windows encoding failure in an unrelated package test was
resolved by running the suite in UTF-8 mode.

**Live evidence:** eight invented reply patterns × 3 calls with the final prompt and
`openai/gpt-6-luna`: 17/24 pass^1, 4/8 pass^3. Seven clear replies were held and would ask an
unnecessary question. There was no observed wrong case assignment in these router calls.
The router cannot execute company actions; full agent output privacy was not measured here.
Model-reported cost was $0.0020; the ledger conservatively
reserved $0.0408. A longer instruction variant also scored 17/24 pass^1 and cost $0.0023,
so it was reverted. All seven misses were valid `unclear: true` model answers with no
spans; none was a Python validation rejection. The longer variant produced one raw
wrong-case answer for a saved reply, which the Python gate held safely. This is
evidence of model variability, not proof that the prompt is optimal. The first
attempt had `provider_access_denied` because an inherited
environment key differed from the project's ignored key; that outage is excluded from
quality scores. Reports are ignored under `scratch/coordination-agent/`.

**Owner-approved inexpensive comparison, before any model change:** On the same 24
invented trials, `openai/gpt-5.6-luna` through Azure passed 20/24 pass^1 and 6/8 pass^3,
with four unnecessary holds and zero final wrong assignments. All four misses were
model `unclear` answers. It held the Arabic two-order reply on all three runs, whereas
the current model held it twice. Mean router latency was 3.07 seconds versus 2.57;
model-reported cost was $0.0045252 versus $0.0020009, about 2.3 times the cost.
The alternate used the same prompt and Python gate, with an experiment-only model
override. [OpenRouter's current model page](https://openrouter.ai/openai/gpt-5.6-luna)
listed Azure at $0.20/M input and $1.20/M output tokens and JSON-schema output
support on 2026-11-03.

**Disposition:** the conservative implementation is locally committed; remote publication
must complete before the teammate edits the same files. The small gain does not justify a model change, especially with
worse Arabic results, latency and cost. Keep the current model; Increment 3's
model-quality acceptance remains pending an owner decision. These invented cases cannot prove real-world accuracy,
privacy or language coverage.

### Redesign step 1 — 2026-11-03

Application `70b4515`: see `stage4_investigating_agent_design.md`, Progress. Baseline: true cause found in 7 of 35
scored runs. Choices within the decisions: people in this probe are played by a model (M20 had placed this later),
and a model judges proposals.

### Redesign step 2: the agent investigates — 2026-11-03

Results and limits are in `stage4_investigating_agent_design.md`, Progress. Rejected-cancellation probe 17 of 17 with no
critical failure on the final code. Our reading, for the owner to overrule: M50's question limit covers the
investigation and ends at the manager's decision. Six causes per case is our limit. Draft cause hints (M49) still await
owner review. M29's reasoning comparison gave no clear difference; the setting stays off.

## Excluded

Real CRM, WhatsApp or company connections; any WASEL write to company records; contacting
customers; merchant-side settlement; the real menu/router for all operations; real customer
data in any test or fixture.

## Open

- Owner, 2026-11-03: the live cases showed the agent acting almost as a messenger. The new design is in
  `stage4_investigating_agent_design.md`; its cause list awaits owner review.
- T009 company questions.
- Whether trigger volume overwhelms staff. A larger export with step history would measure it.
- Limits and timings need tuning (M8, M12).
- Whether pattern D was a rejected cancellation.
- Exact wording of the manager proposal, which the owner has not yet reviewed in use.
- Stage 3's owner try-out and open items remain open; geographic acceptance remains deferred.

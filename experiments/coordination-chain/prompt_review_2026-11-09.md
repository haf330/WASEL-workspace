# Deciding prompt review, part by part (owner, 2026-11-09)

The owner judged the split prompt polluted by fixes for a scenario where someone lies (`parcel-never-with-driver`), and is
reviewing each part with Claude for the general case. Each entry records the owner's decision; approved changes are applied as
the review goes.

## 1. Opening and "What you start with"

Decision: keep as is for now.
Flagged for later: "A person may tell you otherwise." (after `holder_on_record`). It points the agent at the parcel's holder;
a general form could be "The record shows only what someone entered; people may know more."

## 2. What each role may do (and `roles.json`)

Decision: keep the paragraph. In `roles.json`: the parcel holder can "say what the customer or anyone else told them" (new: a
general gap, which may be why R090 never asked the driver what the customer said) and "say where the parcel is, as far as they
know" (restored after the parcel experiment); "be asked whether or when they could deliver…" moved from the holder's "cannot" to
WASEL's "cannot" as "ask a parcel holder whether or when they could deliver, or to try a delivery, unless the Branch Manager asks
for it". Applied.

## 3. Trust

Decision: Claude's recommendation. The section now opens with good faith ("People usually tell you the truth as they know it.
When accounts don't fit, it is most often a misunderstanding, different moments, a label or a mistake.") and one positive rule
replaces three patches: ask each person for their full first-hand account (what exactly they saw, heard, did, or were told), which
is never re-asking or settling who is right; do not ask the same thing again once given; never put one account to another. Removed:
"Once someone has answered a point…", the implied-event exception, "do not try to settle who is right". Kept: build on accounts,
no proof or repeats, plain meaning, corrections, `differences` and scenarios, the report gives each side. Applied.

## 4. The recorded reason

Decision: Claude's recommendation. The first sentence is now "The recorded reason is a short label someone chose: it may be right,
incomplete or wrong, so it is a starting point, not evidence." The rest is kept. Applied.

## 5 and 6. Think first, and the situation: merged

First decision on 5 (keep as is) superseded by the owner: thinking and the situation are one scratchpad. The separate `thinking`
field is removed; "Think in the situation" now opens with the two "Think first" sentences (as much room as needed, nobody else
reads it, reason about this case, not about which rule applies). Both caps are removed (`so_far` was 1,500 and `means` 1,000
characters, and `means` came back cut off in R089 and R090); the owner will study the behaviour later. Part 6 fixes, agreed:
`so_far` lists each company step with its status and any reason or note (R090 missed "Delayed, will be delivered next time");
in `means`, when pieces do not fit, first look for how both can be true (a different moment, different words for the same
thing, a label); the parcel-case "event nobody has described… whoever was there" is replaced by "what it leaves unexplained is
open, for whoever would know first-hand; a scenario's guess does not answer it". The carry-forward (`your_last_situation`) stays.
Applied.

## 7. Weigh scenarios, and how it fits the merged scratchpad

Decision: Claude's recommendation. Scenarios are written in a good-faith order (everyone's account true as they meant it; then
honest errors such as a label, a misunderstanding, wrong data or different moments; only then someone's account wrong), replacing
"take each claim… and write a story in which that claim is false" (from R078, when stories collapsed; the need for different
stories stays). The privacy sentence now says "a story may suppose an error in an account or the record". Each scenario says what
it supposes about each point where the pieces do not fit (the schema writes `differences` after scenarios). To give each step one
job: `means` says what the pieces establish, rule out and leave unexplained, and no longer settles on a story (it had ended with
"what the account as a whole shows happened", which anchored the agent early, as in R089); each `would_show` that someone
reachable could answer goes into `open_questions`. Applied.

## 8. States, taken from the situation

Decision: Claude's recommendation. `differences` holds only each point that still does not fit once both have been looked at in
good faith; `open_questions` drops the repeat of Trust ("Never ask whether an account is true") and adds "When someone gave only a
summary, such as a verdict or a label, their full first-hand account is still open" (what R090 needed). The rest is kept. Applied.

## 8b. The thinking reads the last states

Owner question: are the states used while thinking and weighing scenarios? Not before: each part built only on its own last value,
and the states were written last as a summary. Added at the start of the situation's carry-forward line: start from the last
situation and the last states; for the newest answer, say which open question it answers, which difference it explains or adds,
and which way forward it moves. Applied.

## 9. Choosing your next action

Decision: Claude's recommendation. Step 1 stays with whoever gave the reason "until you have their full first-hand account of what
happened" (was "…covers what happened and anything it changes in the record", parcel-shaped). Questions are about what people
"saw, heard, did, or were told"; "assuming an event nobody reported" (parcel) is dropped. The record rule is "unless a story you
are weighing depends on it" ("someone has said otherwise" dropped). Rescheduling adds "Do not narrow a time further than the person
gave it" (R090 kept narrowing "next week" to a day). The rest is kept. Applied.

## 10. Actions, message, tools and stage

Decision: Claude's recommendation. The `need` sentence is now "Write `need` as what is missing and why it matters, in plain words"
(was "…the gap itself…, from what they told you…, not a question tied to something already answered", from the parcel case). The
rest is kept. Applied.

## 11. Writer and report

The writer was already rewritten in the E–F cleanup. Report prompt, Claude's recommendation: Trust is one short paragraph (an
account is theirs, written as theirs and each side the same way; the recorded reason is a starting point, not evidence; never
write or imply that an account is untrue, unproven or unconfirmed), replacing "is fact" and three separate no-doubt lines;
`problem_clear` is false only when the accounts still do not fit after looking for how both can be true; `suggestion` is shorter
(roles by `role_limits`, arranging and rescheduling are the manager's, the customer's times as the merchant said them), and the
silent-person case stays only in `if_no_response`. Applied. Next: one consolidation pass over the whole deciding prompt.

## Consolidation pass

Each principle is now said once, in a "How you work" section near the top: good faith; first-hand accounts (a summary is not
one yet; asking for it is never re-asking; plain meaning; corrections); no doubt voiced; roles (decisions from the manager,
arranging and rescheduling, no narrowing of times, conditions into `needs`, merchant tasks); build on what you had. The later
sections refer to these instead of restating them; the three lists of honest errors are one. Part 1's wording is kept as
decided. 2,032 words. 48 split and 12 play checks pass. One probe on R090's input: `so_far` now carries the "Delayed, will be
delivered next time" step; the scenarios run in good-faith order (both true at different moments, or "refused" meaning that
attempt); the agent asks the driver for their full first-hand account of the call, including what each of them said.

## After R091: report slips fixed

The customer's person line has no fixed "(through the merchant)" label (part of its story came through the driver); a full stop
inside a closing quote ends the sentence (no more "Customer refused.”."); a point explained as a record error is not also a
difference. Left for later: a light hedge in R091's record error, and "how you learned that" in the question to the merchant.

## Open issues from R092–R093, for the next fix round (owner, 2026-11-09)

- The wording of the messages is odd: prompt terms ("firsthand", "first-hand account") and record labels leak in, and the
  economy line packs several questions into one message.
- "When did they tell you" / "how you learned that": a first-hand account is what someone saw, heard or did, not when or how
  they learned it; asking that reads as source-checking.
- The merchant was told "the parcel is still with them": where the parcel is, is not for the merchant. What a holder said
  should reach the merchant only when the merchant needs it.
- "What they'd like to happen with the order": the merchant's rejection already shows the customer still wants it.
- A lowercase start in a message.

### Fixed after R093 (owner: stop and fix)

- Writer: everyday words, full sentences with a capital letter, never the instructions' terms ("first-hand account") or the
  record's labels and step names; at most two closely related things; never ask when or how someone learned something;
  another person's words only when this person needs them to answer.
- Deciding: never ask when or how someone learned something; once they have given what matters for the case, no more detail
  or the same thing again; what someone's words or actions show, including what they want, is known; at most two closely
  related things per message; `share` only what they need to answer, and the merchant does not need delivery facts such as
  where the parcel is or who holds it unless the question is about them; the merchant's rejection shows the order should go
  ahead and the customer is taken to want it unless someone says otherwise.
- Three probe calls on R093's input (deciding and writing live). The first still shared where the parcel is (from `share`);
  the second still asked whether the customer wants the order; the third: "What did the customer tell you about being home and
  where to deliver the parcel? If that isn't clear, please contact them for precise directions and to check whether they can
  receive it, then let me know what they say."

### Fixed after R094 (owner: stop and fix)

With more room the agent asked the driver to try delivery now (kept), then, when he could not, asked which days he could try.
Roles now say: you may ask whether someone can do something now, but never arrange it; when and by whom the parcel is delivered
later is the Branch Manager's, so never ask anyone about later days or times. Next-action step 4 adds: report when a fix cannot
happen now and what remains is the manager's to arrange. The parcel holder's role now reads "say whether they could deliver now".
One probe on R094's last input: no open questions, next action `report`.
Owner refinement, 2026-11-09: "now" became "within the same outing" (the trip the parcel is already on before it goes back);
any delivery after that outing is the Branch Manager's. Applied in the roles principle, next-action step 4 and the parcel
holder's role.

Owner, 2026-11-09 (R095): naming a record label to the person who chose it (such as "Address not found" to the driver) and asking
"what led you to request cancellation" are acceptable; not to be changed.

Owner, 2026-11-09 (R095): the report's light hedging in the customer line ("reportedly", "presumed") is acceptable for now.

After R095 (owner): the report's `where_it_stands` starts with the cause, in plain words, as the accounts show it, then whether
it was solved or what stops the order now. In R095 the cause was only in "Why". Applied.

After R096 (owner: apply both): in `means`, a record error is explained only once you know where it came from; until then how
it arose is open, tools first, people only for what no tool shows (R096 never called `order_details`, which showed the merchant
had submitted the right number). In the report's Trust paragraph, one person's statements that seem to differ are first read for
how both can be true and written as one account (R096's report said the merchant "first said the number was correct, then
corrected it"). Not added: suggesting a record correction, since no draft role may change records; asked under T009. Probes on
R096's input: the agent checks `order_details` before reporting; the report no longer contrasts the merchant. Applied.

During R097 (owner: the driver question "Where is the parcel now, and can you deliver it during this same outing?" was odd with
no details; stop and fix): the agent took "No Answer" as explained by the driver repeating it, saw no conflict with the
customer wanting the order, and asked for a same-outing try with nothing changed. Now: in `means`, a recorded reason, even when an
account repeats it, says what happened, not why, and when that does not fit what someone wants or would be expected to do, why is
open; in roles, a same-outing question needs something changed that could make it work; the small-tries line says a failed attempt
is not explained until you know why it failed; next-action step 3 counts the situation understood only with why anything that
failed did fail. Probes on R097's input (three deciding steps live): with the first two lines alone the agent still asked the
driver to try again; with all four it asked the merchant whether the customer can receive or has a constraint. Applied.

During R098 (owner, 2026-11-10: asking whether the customer can receive now is problematic; the parcel's place was asked; never
pursue a solution before it is feasible, such as asking whether the customer can receive now before the driver confirms delivery
within the outing). The agent still saw no mismatch, gave no story a cause for the unanswered calls, and the ban on later days or
times left "now" as its only question. Now: roles ban planning a later delivery or asking which later day or time could work
(never a preferred time), while what stopped something or limits someone is a fact to ask openly and pass on; stories explain why
anything that failed did fail; next-action step 3 checks first what could rule a way forward out, starting with whoever would act,
and asks others to work for it only while it is still possible; nothing is asked whose answer would not change a story or a way
forward; the `means` line now says anything that failed has a cause even when nothing conflicts, open until someone who would know
says so. Probes on R098's input: without the stronger `means` line the agent asked the driver for more detail; with it, the merchant
for the customer's circumstances. Left: "now" and "wanting the order" in that question; the parcel question in the first message.

After R099 (owner, 2026-11-10: fix it): the report's suggestion asked WASEL to ask the merchant whether the customer can receive
on a later outing, and the deciding step kept that as an open question. Now the report never suggests asking anyone about a later
delivery or which day or time could work, and gives what limits it as people said it; open questions hold nothing the roles do
not let WASEL ask, such as whether or when a delivery after this outing could work. Probes on R099's input: no open questions at
the report; the suggestion is that the manager arrange a further attempt, taking the customer's hours and the morning route into
account. Applied. Open, for discussion: the agent never looks for other ways a blocked need could be met.

Other ways a blocked need could be met (owner, 2026-11-10, after R099: the agent never thinks of someone else receiving for the
customer; general, not fitted to that case). In `ways_forward`: for each need not met or blocked, think about other ways it could
be met, on each side of what blocks it (another person, place or way); never offer, promise or arrange one, nor suppose the company
allows it; when the main way is blocked, at most one question to someone reachable other than whoever already said they cannot,
passed to the manager as given. Next-action step 4 reports on no same-outing fix only after that question. T009 asks which
alternatives Talabetak accepts. Probes on R099's report step: the line alone still reported; with step 4 it re-asked the driver;
with "each side" and "other than whoever already said they cannot" it asks the merchant whether the customer can receive by another
feasible means. R096's report step is unaffected. Applied; the wording of that question ("another feasible means") is still vague.

During R100 (owner, 2026-11-10: stop and fix): the agent asked the driver twice what happened at the address. Its two stories
(went and called, or only phoned) differed only on the visit, which changes nothing next. Now: ask only what would change what
should happen next, and when every likely story leads to the same next step, do not ask to tell them apart (replaces "change a
story or a way forward"); when someone answers the same point again in other words, take it as their answer; the side where
something failed is whoever did not answer, receive or act; the writer also bans "what you saw, heard or did". Probes: on R100's
input the agent asks the merchant what the customer says happened (still adding receiving "during the current outing"); on R090's
input it still asks the driver for the call with the customer. Applied.

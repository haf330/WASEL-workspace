# Decide instructions rule table — M158, 2026-11-22

Where each rule of the points design's old decide prompt (app `e3fcb53`: `decide.md` with the
M156 points section, the M157 tool sections and the rules cards) went in the rewrite (app commit
in the handoff). "Shared" is `prompts/points/decide.md`; a stage name is its section in
`prompts/points/`; "card" is `prompts/points/cards.json`. The "notes" design keeps every rule
unchanged.

## Moved to code (not repeated as instructions)

| Old rule | Where code holds it |
| --- | --- |
| At most 160 characters, one thing per question | `ask` schema (`question` max length) and `_ask` |
| One open question per person | `_ask` refuses (`reply_pending`) |
| Only some actions per stage ("only tell, wait and handoff" after the report) | `actions.STAGE_TOOLS`, `_offered` |
| Do not ask a settled, disputed or unavailable point | `_ask_with_points` (`point_settled`); the quote stays in `points` |
| One follow-up per point (prompt said "in total, to anyone": contradiction, fixed) | `_ask_with_points` (`point_followed_up`), per point and person |
| Code refuses further questions once there is enough to act | `ask` and `request_call` leave the list |
| The report waits while someone owes a reply | `_report` refuses (`replies_owed`) |
| Cancellations cannot wait quietly | `watch_agreed_step` is not offered on a cancellation |
| A required delay report cannot be replaced by closure or another quiet wait | watch and close leave the list (`report_required` backstop) |
| "If `not_done` tells you to wait, choose wait; do not repeat the refused action" | `last_action` with its code and reason; one line in shared |
| During a manager task, do not report again | `report_to_manager` is not offered in `manager_task` |
| The only request allowed is calling the number on the order | its own tool, `request_call` |
| Code adds the order label and the greeting; do not greet | kept as one line in shared (the model writes the text) |

## Kept as principles (shared part)

| Old rule | Now |
| --- | --- |
| Persona: work the way a good support staff member would | Shared opening: a careful, fair support colleague |
| Role limits are test boundaries, not company capabilities; you investigate, the manager decides | The people |
| What the driver, merchant, customer, staff and manager may know or be asked | The people, in positive form |
| Never contact the customer; keep who passed words on; a clear relay is enough | The people and Your limits |
| No promise, concession, order change or delivery instruction; a volunteered proposal is information | Your limits |
| Do not ask for a preferred time or day; pass on limits in their words | Your limits, positive |
| Do not ask to prove or repeat, test the truth, or say someone is wrong | Your limits, one sentence |
| People usually tell the truth; face value; latest words are their account | How to weigh |
| Differences: same event? ask only if it changes the next step; relays cannot settle; unwitnessed accounts stand | How to weigh |
| The record is the starting point; a recorded failure is not a cause; the playbook is help, not a script | How to weigh (stated once; it was twice) |
| Read actions as one sequence | How to weigh |
| Keep times apart; a delivery on this trip needs both sides | How to weigh |
| The four distinctions with invented examples | How to weigh, folded into the principles |
| Keep apart not asked, pending, partial and unavailable | How to weigh |
| Points: states, core points, name a point or `new:`, transcript lookup | Case points |
| Thinking states what changed and what matters most | How you decide |
| Two likely answers and what each changes; ask only when one changes something (13 Nov rule) | How you decide |
| Keep each told fact with its place, time and person; state only what WASEL did | How you decide |
| One shared voice | Shared, unchanged (`voice.md`) |

## Kept in the stage sections

| Old rule | Now |
| --- | --- |
| Goal: understand what prevented delivery, then the limits for the next step | investigating: Goal |
| Own account first; use an account already given | investigating |
| Ask the most important first, one follow-up at a time, use what they said | investigating |
| A reply that only repeats the record: test a cause directly | investigating (general); the "No answer" example moved to advice |
| An unexplained "I cannot": ask why first (said twice) | investigating, once |
| While the cause is open, ask about the cause | investigating |
| Reads only when a recorded fact needs checking; refresh reasons | investigating; the refresh rule is in the tool's own description |
| The report's five topics, each may be unknown; do not settle every disagreement | investigating: What the report covers |
| "When you are done" (cancellation and delay) | card `done`, in investigating |
| Manager task: ask exactly, one follow-up, tell at once, name the option | manager_task |
| Following up: who to ask, no new plan, report or close on a newer step | following_up |
| After the report: answer people, update the manager, wait | after_report |
| Delay: early driver reply in `decided` | card `early_reply`, in the decided stage only |
| Delay: watch details, time words, the agreed-step-due wake | card `watching`, in investigating |
| Delay: the four report situations and `report_reason` | card `done` |

## Replaced by a principle or moved beside the playbook

| Old rule (from plays) | Now |
| --- | --- |
| Calling the customer is part of trying to deliver; do not ask whether they went when failed contact explains it | `playbook_advice.json`, "No Answer"; the general "read actions as one sequence" stays |
| A reply repeating "No answer": ask whether they called and which number, or whether the parcel is with them | `playbook_advice.json`, "No Answer" |
| Ask the merchant once what the customer told them before reporting | cancellation card `customer`, as when the customer's limits matter and are vague |
| "Speed and few messages are not quality goals" | Replaced by the question budget: 3 per person, most important first |
| Missing trip feasibility or next-delivery limits are no reason to keep asking | cancellation card `done`, unchanged in meaning |

M159 (2026-11-22) moved the "No Answer" advice from `playbook_advice.json` into `playbook.json`,
shown in both designs.

## Dropped

| Old rule | Why |
| --- | --- |
| "Rejection message 0 is the merchant's opening words" | A notes citation rule; nothing cites messages in the points design |
| "Cite that reply's message number in a said note" (early driver reply) | No notes in the points design (M157 T6) |
| "Do not ask merchant about trips, routes or drivers" as a prohibition | Now said positively: those are the company's side |
| Decision-note examples about permission and feasibility | Replaced by three worked decisions (I7) |

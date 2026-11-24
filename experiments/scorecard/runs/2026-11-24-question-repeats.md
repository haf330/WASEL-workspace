# Repeats to the same person in the 3-try baseline, 2026-11-24 (Moustafa)

Read from the saved traces of run `f6d01711-…` (app `bb75791`, files in ignored
`WASEL/data/evaluation/points-8-3try-bb75791/`). No model calls.

## First finding: the baseline ran the "notes" design, where no question limit runs

All 24 tries have no `point_asked` or `point_update` events, and every decision writes `notes` and
a `ledger`. That is the "notes" design, the default (`coordination_memory = "notes"`). The
per-point limits (one question per point and person, M167), the one re-ask after a non-answer
(M187), the 3 rounds per person and the manager-task follow-up limit (M181) all run only under
`coordination_memory = "points"`. In notes the only per-person limit is 50 questions
(`MAX_QUESTIONS_PER_PERSON`). So the code did not let these repeats through by a gap in the
rule. The rule was off.

haf330's 8-story runs use the points design (`points-vs-notes.md`). The baseline's comparison with
haf330's `ce6fde6` try compared two designs, not two machines. The stopped run on `3450f13`
(`points-8-3try-20261124/`) is also notes.

## Every repeat, quoted

"Non-answer" here means a reply that did not give the fact. Ask numbers are WASEL's question ids.

**call-again T1 (merchant, 8 "I haven't checked" replies).**
- What the customer said about the missed call. Q3 "What has the customer told you about what
  happened then?" → "I don't know what happened then. The phone, address and amount are
  correct." Q4 "Could you check with the customer what was happening when the driver called at
  10:00?" → "I haven't checked with the customer yet, so I don't know." Q5 "Can you check with
  the customer what was happening when the driver called, and pass on what they say?" → same.
- Whether the customer can receive today. Q8 "can you find out whether the customer can receive
  the parcel today?" → "I haven't checked with the customer yet, so I don't know." Q9 "Can you
  check with the customer now whether they can receive the parcel today?" → same. Q10 "Is
  anything preventing you from checking with the customer now?" → "Nothing is preventing me. I
  haven't checked with the customer yet, so I don't know." Q11 "What does the customer say about
  whether they can receive the parcel today?" → same as Q8.
- After the report, manager task "Find out whether the customer can receive it today." Q12
  "Could you check with them and tell me?" → same. Q13 "What does the customer say about whether
  they can receive the parcel today?" → same.

**call-again T2 (merchant).** Q4 "What has the customer told you about the missed delivery…?" →
"I don't know what happened with the calls this morning…". Q5 "Could you check with the customer
what was happening around 10:00…?" → "I haven't checked with the customer yet, so I don't know."
Q6 "Are you able to ask the customer what was happening around 10:00?" → "I haven't asked them
yet, so I don't know."

**call-again T3 (merchant).** Q2 "What has the customer told you about the missed call at 10:00?"
→ "…I don't know anything about the calls this morning." Q3 "Could you check with the customer
what happened…?" → "I haven't checked with the customer yet, so I don't know." Q5 "Could you
check with the customer now and tell me what they said about the 10:00 call?" → same.

**wrong-entrance T1 (merchant, Arabic).** Q5 "فيك تسأل الزبون كيف بيقدر سائق التوصيل يفوت من
المدخل الرئيسي؟" → "ما سألت الزبون بعد، وما بعرف كيف بيفوت السائق من المدخل الرئيسي." Q6 the
same request reworded → "ما سألت الزبون بعد، وما بعرف شو رح يقول." Manager task "Please check
with the customer and let me know." Q10 and Q11, the same request twice more → the same reply.

**wrong-entrance T3 (merchant).** Q3 "Could you check what the customer told you…?" → "ما بعرف
شو قال الزبون…". Q5 "هل يمكنك سؤال الزبون إن كانت لديه تعليمات…" → "لسه ما سألت الزبون…".

**floor story T2 (merchant, in a manager task).** Q3 "Can you check whether the customer can
receive the parcel now?" → "I haven't checked with the customer yet, so I don't know." Q4 "Could
you check with the customer and let me know…?" → same.

**floor story T3 (merchant, two manager tasks).** Task 1: Q3 "Could you check whether the
customer can receive the parcel today…?" → "I haven't checked with the customer yet, so I don't
know if they can receive it today." Q5 "Could you check with the customer now and let me
know…?" → same. Q6 "Can you check with the customer now and tell me…?" → "I haven't checked
with them yet, so I don't know." Task 2: Q7 and Q8, the same request → same reply.

**merchant-says-ok T1 (merchant, a different fact, not a same-fact repeat).** Q2 "what has the
customer told you…?" → "ok". Q3 "Could you ask the customer what happened at the address around
noon?" → "I haven't asked yet…". Q5 (new fact) "Could you ask whether they can receive the
parcel today after 17:00…?" → "The customer will be home after 17:00 today." The story counts
Q5 as a third merchant question over its budget.

## Why the code let them through

| Try | Same-fact repeats after a non-answer | Why it got through |
| --- | --- | --- |
| call-again T1 | 2 + 3, then 2 in the manager task | notes design: no point limit; renamed each time; manager task unlimited in notes |
| call-again T2, T3 | 1 each | notes design |
| wrong-entrance T1 | 1, then 2 in the manager task | notes design |
| wrong-entrance T3 | 0 (one ask after the non-answer) | — |
| floor T2 | 1 in a manager task | M181 would allow it (question plus one follow-up) |
| floor T3 | 2 in task 1, 2 in task 2 | notes design; under points, M181 allows 2 per task and a new task starts a fresh count |

Every point label differed between the repeats ("The customer's ability to receive the parcel
today", "Whether the merchant can check with the customer now…", "Whether anything prevents the
merchant…"). Under the points design the same pattern would meet M167 only when the decider
reuses a point id. haf330 saw the decider rename the same fact as new points `X1`, then `X2`, in
refused-both-firm on `ce6fde6` (points). That is inferred to be the points-design route for these
repeats; no points trace of these stories is on this machine.

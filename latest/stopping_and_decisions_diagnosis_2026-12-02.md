# Why WASEL re-asks and sends routine to the manager — 2026-12-02 (haf330)

Owner: "pull the agents' thoughts from the runs, analyze our instructions and code and figure out
what is going south". Read from the failed plays of run `eea5ffd6` (the agent's tool calls, notes,
code refusals and the second reader's verdicts), the charter and guides, and `gates.py` /
`case_file.py` at app `dcc0a41`. No model calls. Proposals below are not implemented; the agent is
frozen at `3ddaefb` unless the owner decides otherwise.

## One cause under all of it

WASEL decides again from scratch at every wake (5 to 15 wakes a case). "Stop asking", "keep
watching" and "this is routine" live only in the instructions, so each wake must re-judge them
right. At 90% per wake, six wakes in a row come out right only about half the time. Code holds
the limits, but every limit has a reset that the run triggers.

## Re-asking the same people

What the agent did (`phone-label-wrong-nobody-answers` try 2): the manager wrote "I need to know
why nobody answered first". WASEL asked the merchant, who said "I don't know why she missed the
call, and I haven't asked her". It saved that as a fact and asked again in new words, three times
in two minutes, then the driver three more times.

Why code did not stop it:
1. **The no-new-fact limit is reset by the agent itself.** Code counts replies "no fact was saved
   from". WASEL saved each "I don't know" as a fact ("The merchant says they do not know…"), so the
   count never reached two.
2. **The repeat check compares wording** (85% text similarity). "Could you ask her now…" and "Could
   you ask her after 14:00…" are different enough to pass.
3. **A manager decline resets every limit.** Counts restart "when the manager decides", and a
   refusal ("I can't approve… yet") is saved as a decision.
4. **The second reader pushes rewording, not stopping.** It rejected "ask her now" as not fitting
   her 14:00 waking time; WASEL reworded to "after 14:00" and sent it.
5. **The instruction pulls toward asking.** "For a question nobody answered yet, ask the person who
   could find out" has no end when the manager keeps the condition open; "I haven't asked her"
   reads as "not tried yet", not as "cannot".

## The driver's own round sent to the manager (fourth time)

What the agent did (`delay-postponed-again-until-payday` try 2): Rami said "Yes, Gemmayzeh is on my
Saturday afternoon round after 14:00, if the branch gives me the parcel." WASEL did the right thing
first: saved it and set `watch_promise` for Saturday. Then, unprompted, it asked branch staff where
the parcel was. Staff did not reply. Its own note: "If staff cannot confirm where it is after this
reminder, report a plan to the Branch Manager." When the record showed the parcel back at the
branch, it reported "Approve releasing the parcel from Beirut Main branch to Rami".

Why the earlier fixes (routine paragraph, "the driver's yes is enough", rewording) did not hold:
1. **Nothing in code holds the watch.** `report_plan` is allowed while an agreed step is being
   watched and is not yet due. Every new event (the parcel back at the branch overnight) wakes the
   agent and it re-decides.
2. **"If the branch gives me the parcel" reads as an action someone must arrange.** The routine
   paragraph says parcels go back at night and out on the next round, but never says the branch
   handing a driver his parcel for his round is that routine.
3. **A report trigger fits literally.** The charter reports "when the person who must act stays
   silent past one reminder and branch staff, asked by you, cannot say where the parcel is". The
   agent asked staff a question it did not need (the delay guide says to ask staff while the parcel
   is at a branch), staff were silent, and the trigger matched.
4. **The reader agrees with the doubt.** It rejected "The branch can hand him the parcel" as
   unsupported.

Each fix was words; the next wake reads the words against a literal trigger and a doubting reader.

## The smaller faults are the same problem

- Messaging the driver while watching a transfer (3 of 3): the watch has no lock either.
- Asking the manager to have a delivery recorded (1 of 3): a record that lags is not a manager
  decision; nothing tells code "WASEL changes no record, so wait for it".
- Side note: most refused watch times in the postponed play were the model writing year 2020 for
  a 2026 case date; a later try went through.

## What others do

Rule-based assistants keep each needed piece of information as a slot with a state and a retry
count, and fall back after a set number of tries instead of re-prompting
([Amazon Lex fallback intent](https://docs.aws.amazon.com/lexv2/latest/dg/built-in-intent-fallback.html));
retry counts for no-input and no-match are kept in session state by code
([AWS re:Post](https://repost.aws/questions/QU7nbCD2CwQgSoSwU2jfu53A/using-specific-intents-for-recognition)).
The common idea: the question is tracked by what it wants to learn, not by its wording, and code
ends it.

## Proposed fixes (general, in code; not decided)

1. **Track what a question wants to learn.** `send_message` with purpose ask carries a short
   `about` (for example "why the customer missed the call"). Per person and `about`: once they say
   they don't know or can't, or have answered twice, code refuses asking them that again, however
   worded. New messages from that person on the subject, or a record step, reopen it.
2. **"Doesn't know" is not a new fact.** `record_fact` gets `known: false` for "I don't know / I
   haven't asked / I can't"; such facts do not reset the no-new-fact count.
3. **A manager decline does not reset the pace.** Only an approval, a new record step or the
   person's own news does.
4. **Unknowable means stop.** When everyone who could know has said they don't, code refuses more
   questions on that `about`; WASEL tells the manager once and, if they still will not decide,
   hands to staff.
5. **Lock the watch.** While a watched own step is not yet due, code refuses `report_plan` and
   questions about that step unless a new delay or failure step arrives or the person who promised
   says they cannot. Overnight steps on the way do not unlock it.
6. **Say what routine includes.** One charter line and the same line for the reader: the branch
   giving a driver the parcel for the round he agreed is routine and needs nobody's approval.

Checks: 1–5 are code rules testable offline; replaying the eight stories and then the full tuning
set needs paid runs and the owner's go-ahead.

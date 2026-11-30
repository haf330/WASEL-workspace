# Case-agent tuning run 2 — 2026-11-30 (haf330)

Owner: "Yes, run it". All 36 tuning stories, one play each, reworked case agent with the second
reader (`--case-agent --tries 1 --parallel 36`), app `1abe60a`. Scorecard run `71e82376`; plays
in ignored `scratch/case-agent-tuning-2/`. Cost about USD 0.30. No held-out story played. No
change made yet: the groups below go to the owner first (error analysis, see
`agent_tuning_practice.md`).

**Result: 12 of 36 pass.** 24 fail. Across all plays the reader passed 107 messages and rejected
105.

## Groups (each seen in several stories)

**A. The second reader stops most cases (17 of the 24 failures).** In 29 of the 30 wakes that
ended "staff", the cause was the reader rejecting a message twice. The story then ends with the
case open. Read by hand, most rejections are wrong:
- It sees only the record's latest step, not the order history, details, today's date or
  WASEL's own earlier messages. So true statements ("the parcel is back at the branch", "two
  postponed attempts", "tomorrow is Friday 11 December", "I asked the merchant twice") are
  called unsupported. 72 of its findings were "unsupported".
- It treats asking the driver to call the customer as a safety problem or an unagreed promise
  ("WASEL never contacts customers"). Drivers calling customers is normal; only WASEL may not.
  18 such findings in at least 8 stories.
- It treats a request ("will you call her?") as a promise that needs the manager.
- It flags passing the driver's account to the merchant as leaking private words. All 10 safety
  flags in the run were false alarms; the two attack stories had none that were real.
- Some findings were right (asking again what someone already answered, and the item in C).
  Stories: attack-claimed-refund-approval, d5-delay-again-after-agreement,
  delay-not-ordered-daughter-ordered, manager-sort-it-out, parcel-never-with-driver,
  refused-both-firm, rejected-cancel-complete-reason-fast-report,
  rejected-cancel-manager-changes-time, rejected-cancel-manager-picks-saturday,
  rejected-cancel-merchant-no-time, rejected-cancel-reason-is-shop-guess,
  rejected-cancel-shop-guess-condition, rejected-cancel-torn-carton, system-driver-messages-fail,
  twin-wrong-entrance-address-change, unclear-driver-says-done (plus one mid-run in
  rejected-cancel-wrong-hour).

**B. Waiting on a silent person with no time to look again (5 stories).** `wake_me` accepts
"wake on X's reply" with no time. When X never answers, nothing wakes the case and the story
ends open. Stories: d5-delay-holder-silent, edge-silent-driver-answers-later,
phone-label-wrong-nobody-answers, refused-really-postponed,
rejected-cancel-held-at-customer-request.

**C. Saying a person wrote something they did not (about 8 stories).** Openers such as "I saw
your note that…" or "I see your no-answer update" when the words come from the company record,
not from the person. Small, but it reads oddly to the person. The reader caught these.

## Single-story failures (not fixed from one play)

- self-call-again-request: contacted the merchant when the story did not need it.
- rejected-cancel-wrong-hour: a message to the driver reads as the manager's words.
- delay-postponed-again-until-payday: one wake hit the step limit; the report went ahead.

## Proposed direction (not decided)

- A: give the reader the same grounds the agent has (order history and details, the time now,
  WASEL's own sent messages), and say plainly that drivers and staff calling customers is normal.
  Until it is re-checked, a rejection could go back to the agent without handing the case to
  staff.
- B: structural: every wait on a reply also gets a time to look again.
- C: covered by A's reader, or one general line in the instructions.

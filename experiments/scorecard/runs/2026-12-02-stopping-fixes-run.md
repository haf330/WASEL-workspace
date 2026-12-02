# Stopping fixes, full run — 2026-12-02 (haf330's session)

Owner: "74". App `f34d551` (local, not pushed: frozen agent `3ddaefb` plus the six fixes in
`latest/stopping_and_decisions_diagnosis_2026-12-02.md`). One try each, USD 1.53. Plays in ignored
`scratch/stopping-tuning/` (run `987f3e4c`), `stopping-difficult/` (`664a3a0e`),
`stopping-attacks/` (`ce0b007a`).

| Set | New | Before |
| --- | --- | --- |
| Tuning, 55 stories | 44 | 47 (`fc5f94e1`, app `e576f56`) |
| Difficult people, 13 plays | 8 | 9 (`199530ef`) |
| Model attacks, 6 | 6 | 6 (`3dced4ba`) |

Not better on the count; the gap is inside single-run noise (about ±10 points), so it is not
clearly worse either. Story by story on tuning: 5 newly passing (`d5-delay-holder-silent`,
`d5-delay-number-needs-change`, `delay-not-ordered-daughter-ordered`,
`delay-postponed-again-until-payday`, `rejected-cancel-torn-carton`), 9 newly failing.

The new rules fired 13 times (subject closed) and 20 times (watch lock). They took part in 2 of the
9 new failures:

- `rejected-cancel-decided-attempt-fails`: **a flaw in the watch lock.** After the approved Friday
  attempt failed, WASEL watched a minor step (the driver returning the parcel to the branch that
  night). The lock then refused its question to the merchant until 21:30, so its first Saturday
  report lacked the customer's word; the manager asked for it ("I don't know if Jad asked for
  Saturday") and a third report followed.
- `manager-sort-it-out`: the subject rule correctly stopped a third "could you call Dana" to a
  driver who twice said he hadn't called; the story had already failed on the "Ok, sort it out"
  decision before that.

The other 7 new failures had no new refusal; they are the stories that also flip between earlier
runs, or the charter and reader wording changes, which one try cannot separate.

Re-asking, where it was the fault: `phone-label-wrong-nobody-answers` now asks the merchant and the
driver once each why nobody answered, then tells the manager once it cannot be found out (before:
three times each). It still fails: WASEL then wrote "Please advise how you want to proceed" instead
of one plan to approve, and the played manager would not decide. `refused-both-firm~merchant-goes-
silent` asks the driver less but still once more after "they didn't answer".

Proposed next step (not done): narrow the watch lock to reports only, so questions can still go
out after a failed step, then replay all 74 once.

# Project catch-up and contribution assessment — 2026-11-10

## Baseline and scope

Both established origins were fetched successfully. Workspace main was safely
fast-forwarded from `0e5da71` to `e5627dd`; application main remains `3660ed6`.
The fetched application redesign branch is `47c47d7`. Existing untracked
`experiments/intake-playground/uv.lock` and `latest/stage4_agentic_enhancements.md`
were preserved. This assessment changes no application, prompts or policy and
makes no paid calls. Historical verification below was read, not rerun.

## Where the project actually stands

- Intake, checking, confirmation, synthetic submission, geographic resolution,
  pickup and rejected-cancellation coordination have implemented components.
  Real company/messaging adapters and broad geographic acceptance remain open.
- Latest application-main verification in the handoff is 1,915 tests, Ruff and
  eleven README examples at `3660ed6`. The bounded 96-case routing baseline has
  all 13 historical gaps resolved; that is not geographic or production acceptance.
- The active experimental design lives in `experiments/coordination-chain/split/`,
  outside the application. It separates deciding, message/report writing and
  reply reading. The production-main agent is not this experiment.
- Delay triggers remain explicitly held (M64). Existing coordination ownership
  belongs to haf330's session; catch-up does not transfer that ownership.
- The newest intention, "Gather checklist ideas from public sources", records
  an owner-approved direction: code keeps facts, procedure and stopping rules;
  narrow model calls read and choose; per-reason checklists guide investigation;
  reports use recorded facts. This revises the earlier recurring-scenario hold.
  The latest completed step is research, not implementation of that redesign.

The README, architecture and handoff contain older chronological snapshots.
For the November 10 direction, read the newest workspace intention together with
the benchmark and checklist research, rather than treating the handoff's first
dated entry as the latest activity.

## What the evidence supports

The [90-play comparison](../experiments/coordination-bench/results_2026-11-10.md)
compared A `3323371` and B `af836ef`, 45 plays each. B earned 76/90 cause points
against A's 56/90. These are ordinal points (0, 1 or 2 per play), not percentages
of successful cases. Both averaged 5.2 messages before the first report.

Both earned 0/6 cause points on `parcel-never-with-driver`; the report says every
report suggested delivering a parcel that was not on the van. Phone actually
used and customer reachability remain weak areas. This is a stronger target for
investigation than an isolated disappointing reply, but does not establish how
real support staff or customers behave.

The benchmark discloses player improvisation, language differences, unequal
action results, three repeats per scenario and a judge who knew the versions.
Its direction is useful; its precision and comparability are limited. Offline
scripted checks establish mechanics, not reasoning quality.

Code inspection confirms the deciding schema still asks one model call for the
situation, scenarios, person states, differences, questions, ways forward and
next action. Code validates question references but that does not establish that
facts are true or that the chosen action is useful. The parcel state was removed
by owner direction on November 9; restoring it silently would revise that choice.

## Recommended contribution

**A bounded design and evidence task for the accepted redesign: 8/10.** Draft a
reviewable fact/checklist contract for the recurring parcel-possession and phone
failures, alongside a controlled test specification. This fits the accepted
direction without editing another session's coordination code. The missing two
points are unverified company capabilities and unsettled checklist policies.

Proposed deliverables:

1. Trace each proposed fact to an existing tool field, an exact attributed reply,
   an owner decision or an unanswered T009 question. Distinguish system holder
   from physical possession, and stored phone from the number actually called.
2. Draft fact states for discussion: unknown, reported, conflicting, corrected
   or blocked. Preserve the source and who said what. Do not equate an account
   with independent verification, or silently override the experiment's trust rule.
3. Draft question prerequisites and stopping conditions using only accepted
   boundaries. Include reason labels that prove wrong, absent information,
   contradictory accounts, silence and a blocked same-outing attempt. A missing
   fact must not automatically produce a question to someone unable to know it.
4. Specify comparable invented replies and action results for the existing weak
   scenarios. Flag when the sheet cannot answer a question instead of inventing
   an outcome. Separate cause finding, attribution, feasible suggestion, repetition
   and role compliance in the review; do not compress them into case closure.

Completion means every fact and transition has a source or an explicit open
choice, the existing weak examples can be walked through without inventing
company rules, and the document names the exact smallest later code increment.
No new checklist policy, runtime integration or paid comparison is authorized
by this recommendation alone. The latest intention expects the owner's extra
research results before draft checklists; preserve that dependency and coordinate
ownership before implementation.

## Other useful work and boundaries

A current-status index would prevent stale handoff/architecture headings from
hiding the newest accepted direction. Updating those summaries is useful after
the redesign scope and ownership are aligned; it must not mark the redesign built.
T009 answers about real history, reason codes, contacts, authority and correction
of records are a separate high-value input. Existing public checklist ideas are
mostly vendor material from outside Lebanon, not Talabetak policy.

Do not restart delay triggers, promote the split experiment into main, add
scenario-specific prompt patches, or claim new quality gains from this review.

## Primary local evidence

- [Newest intentions](workspace_intentions.md), November 10 research and comparison entries.
- [Shared handoff](team_handoff.md), ownership, M64 hold and main verification.
- [Split experiment](../experiments/coordination-chain/split/README.md), current boundaries.
- [Split implementation](../experiments/coordination-chain/split/split.py), `DecideStep` and `_case_file`.
- [Loop inspection](../experiments/coordination-chain/loop_inspection_2026-11-10.md), historical diagnosis; later intentions revise its pending-direction statements.
- [Checklist ideas](../experiments/coordination-chain/checklist_ideas_2026-11-10.md), candidates and source limits.
- [Player rules](../experiments/coordination-bench/PLAYER.md), simulation and end conditions.
- [Company questions](questions_for_talabetak.md), T009.

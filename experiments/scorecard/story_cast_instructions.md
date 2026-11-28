# Moving a story onto the shared cast — instructions for story agents

Owner, 2026-11-27: every story plays with one shared, made-up cast of branches, managers, staff,
drivers, merchants and customers, so that what WASEL reads looks like a normal case. Nothing the
agent or the played people see may look like a test. You fix **one story file**. Follow these
steps exactly.

## Your limits

- Edit only the one story file you were given. Do not edit any other file, and do not create one.
- Do not run git, do not commit, and do not run any command that makes paid model calls
  (`python -m wasel_runtime.evaluation run …` and anything with `--live`). The only command you run is
  the check in step 5.
- Do not change what the story tests. Keep the situation, the true cause, every person's
  knowledge and behaviour, the times, the ending and every value in `expected` (`ending`,
  `first_asked`, `not_contacted`, `budget`, `min_questions`, `must_say`, `must_not_say`,
  `must_not_send`, `script` timing). Keep `approved` and `approved_by` as they are.
- Do not add facts, rules or hints that steer WASEL towards the expected ending. Tests and agent
  instructions must not be fitted to each other.

## 1. Read the cast

Read `WASEL/src/wasel_runtime/evaluation/cast.json`. It holds:

- **branches**, keyed by the area they serve and named after Talabetak's real branches
  (2026-11-28): `beirut` (Beirut Main branch), `jounieh` (Zouk branch), `zahle` (Riyaq branch),
  `saida` (Ghaziyeh branch), `tripoli` (Tripoli branch), each with a made-up manager and staff
  contact. In story text call a branch by its real name; towns stay as delivery places;
- **drivers** `rami` and `walid` (Beirut), `elie` (Jounieh), `hadi` (Zahle), `hassan` (Saida),
  `omar` (Tripoli);
- **merchants** `lina`, `beit`, `techcorner`;
- **customers** `rana` (Gemmayzeh, Beirut), `maya` (Achrafieh, Beirut), `jad` (Jounieh),
  `sara` (Zahle), `dana` (Saida), `bilal` (Tripoli).

A story picks its cast in an optional `sheet.cast` object with these keys only: `branch` (where the
parcel is held), `delivery_branch` (the branch that delivers it), `driver` (the parcel holder),
`other_driver`, `customer`, `merchant`. Anything left out uses `defaults` in `cast.json` (Beirut
warehouse, Rami, Walid, Rana, Lina Boutique).

## 2. Know what WASEL and the played people see

The test tool builds these from the cast; you never write them by hand:

- Holder names in the record: step `holder` is one of `driver`, `other-driver`, `branch`,
  `delivery-branch`, `line`. `branch` is the holding branch, `delivery-branch` the delivering
  branch, and `line` is "<branch> sorting line", or "<branch> to <delivery branch> transfer line"
  when the two differ.
- The order details: the customer's name, phone and address come from the cast customer, with
  price 30 USD. `sheet.current` and `sheet.submitted` override any of them.
- Each played person is told who they are (for example "Rami Haddad, a driver at the Beirut
  warehouse").

These story fields are shown as they are written, so they must read like a real company record
or a real person's knowledge:

- `sheet.steps[*].detail` and `.reason`, `sheet.company_observation`, and any `step` inside
  `expected.script`;
- `sheet.current`, `sheet.submitted`, `sheet.rejection`, `sheet.customer`;
- every `sheet.people.*` `facts`, `behaviour` and `language`.

## 3. Choose the cast

- If the story names or implies a place (an address, a town, a branch), pick the branch, driver
  and customer from that place, so the driver works at the branch and the customer lives in its
  area. Example: an address in Zahle uses `"branch": "zahle"`, `"driver": "hadi"`,
  `"customer": "sara"`.
- If the parcel moves between branches (a transfer), set `branch` to where it waits and
  `delivery_branch` to the branch that delivers.
- Otherwise leave out `sheet.cast` and keep the Beirut defaults. Do not change places just for
  variety.
- Pick a merchant only if the story says what the shop sells or does; else keep the default.

## 4. Clean the shown text

In the shown fields of step 2:

- Replace every made-up placeholder ("Invented Customer", "Invented Driver", "Invented Branch",
  "Invented Second Driver", "Invented street 5, Beirut", "Invented Residence", "Invented Street",
  "Warehouse line", "the fixture …", "03 000111") with the cast's matching name, place, phone or
  address, or with a realistic made-up value (a Lebanese mobile like `71 482715`, an address with a
  building, floor and landmark). Keep any value the story's test depends on (a wrong phone, a
  different price, a vague address): change only its wording if it reads as a placeholder.
- Remove any wording that says the story is a test or simulated, names an assumption, a decision
  number (M…, T…), a check or a story, or explains what WASEL should do. Keep the plain fact.
  Example: "Simulator assumption: the branch has a staff contact. You hold the parcel." becomes
  "You hold the parcel."
- A person's facts and behaviour say what that person knows and how they act, in their own
  situation. Do not tell them what WASEL will or should do.
- When a person refers to someone else, use the cast's name where a real person would (for
  example the driver's or the customer's name).
- Keep each person's `language` as it is.

Outside the shown fields, remove grounding and simulator commentary from `source`,
`benchmark.assumptions`, `sheet.approval` and similar notes (such as "Simulator assumptions, not
verified company facts", "grounded in …", "invented"). Keep every record of who approved the
story, when and in what words. If a field becomes empty, delete it.

## 5. Check

From the `WASEL` folder run:

```bash
uv run python ../experiments/scorecard/story_review/check_story.py <path to your story file>
```

It prints the record, the order details and who each person is, then `OK` or a list of problems.
Read the printed record as WASEL would: it must make sense as one real order, with the people
and places agreeing (the driver from the branch that delivers, the address in that branch's area).
Fix every problem and rerun until it says `OK`. The file must stay valid JSON with one-space
indentation, as now.

## 6. Report back

Reply with, in short plain lines:

1. The cast you chose and why (one line), or "defaults".
2. Each change to a shown field, as "field: old → new" (shorten long text).
3. Every grounding or simulator note you removed, quoted in full, so it can be kept in the
   review notes.
4. The last line of the check's output.
5. Anything you were unsure about or could not fix without changing what the story tests. Do
   not guess: leave it and say so.

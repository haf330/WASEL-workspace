# Grader access: sign-in and playground — 2026-11-25 (haf330 with the owner)

Context: the repository is shared with course graders, and the showcase must run on the
simulator alone. The owner wants a hosted service with a sign-in and a polished playground in the
dashboard, with a grader test account given in the repository. Hosting (Azure for Students) is a
separate step, not started.

## Built — 2026-11-25

App b45e467. Sign-in only when `service.sign_in` is set; staff accounts and the session
secret from the environment; grader `grader` / `wasel-playground-2026`, its hash in the
generated `deploy/playground.toml`. A grader's pages lose every POST form and any part marked
staff-only; the server also refuses staff actions with 403. Each grader sign-in leases the
least recently used of 30 generated shops (`shop-01` … `shop-30`, own branch, manager, staff,
driver) and sees only messages since then. The simulator clock is shared by all graders.
Not done: hosting, and a paid run through the playground.

26 Nov (owner "ok" to the proposal; keep the 30 shops, "that makes the simulated company more
realistic"): app 4ef63e6 shows one chat per person side by side, each with its own message box,
a highlight and "new" count when the agent writes, "The agent is writing…", a guide line, the
shop's events with case links, and Start fresh (a grader gets the next free shop).

## Decisions

- **GA1 (owner, 2026-11-25).** The grader account may use the playground and view every
  dashboard page, plus "everything needed by the grader"; owner: "the grader should not feel the
  need to press any button we forbid them from using". So forbidden controls are hidden for
  graders, not shown disabled. Admin actions (switches, releases, marking reviewed, staff actions
  on cases, ratings) stay with staff accounts, whose passwords stay out of the repository.
- **GA2 (owner, 2026-11-25: "Alert only").** No hard spending cap for grader use; spending is
  alerted only (the existing USD 2 per hour alert). Accepted risk: anyone holding the repository
  can sign in and make paid model calls until the account is changed.
- **GA3 (owner, 2026-11-25).** Each grader sign-in session gets its own invented shop (merchant,
  driver, manager), so graders never see or disturb each other's chats; the dashboard shows all.
- **GA4 (owner, 2026-11-25).** Sign-in applies only on the hosted service (a setting); a local run
  stays local-only with no sign-in, so the README's local demo is unchanged.

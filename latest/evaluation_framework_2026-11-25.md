# How we evaluate WASEL — framework, 2026-11-25 (haf330 with the owner)

Owner: "we have to separate the production agent numbers from the tests and deployment numbers.
we have to assess the usefulness of each metric we stick on the dashboard and we have to organise
things in an easy access way. first we have to understand how to evaluate our system above all
else". Built on the course deck C9 (Evaluating and Monitoring AI Agents) and our earlier
`c9_course_alignment_2026-11-20.md` (ten gaps) and `evaluation_and_dashboard_plan_2026-11-20.md`.
Discussion in progress; nothing built from it yet.

## Decisions

- **EV1 (owner, 2026-11-25: "Yes, agreed").** Three separate spaces, never mixed:
  1. **Testing (offline evaluation):** is this agent version ready, and better than production?
     Test stories and part tests run on a development version. Used before each release.
  2. **Production agent (online monitoring):** is the released agent handling real use well?
     Only cases and orders handled by a released version.
  3. **Service health (deployment):** is the system up, fast and affordable? Response times,
     errors, provider fallbacks, cost, workers.
  Before Talabetak, "production" is the service running a released, tagged version (`agent-v0.N`);
  its demo or WhatsApp-test traffic counts as production use. Test runs never appear in spaces 2
  or 3.
- **Rule for every number on the dashboard (proposed with EV1):** it answers a question someone
  acts on; it has a target or a comparison; it rests on enough data; it has one definition shared
  with the tests. Everything else stays in the detailed tables.

## Next

1. Space 1 core numbers and targets, per part (order chat, coordination agent, pickup, address).
2. Space 2, then space 3.
3. Reorganise the dashboard to match (the Statistics page of 2026-11-25 mixes the spaces).

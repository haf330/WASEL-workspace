# Course demo run of show

**Scenario:** A late parcel. Show the submitted case agent (release `2026-12-04`) taking a manager's changed decision,
giving the driver the updated instruction, and closing on a company record.

## Before the demo

- Pin the demo checkout to the submission revision. Use the hosted case-agent playground at
  `https://wasel-demo.denmarkeast.cloudapp.azure.com/operations/playground` (running `production`
  `release-2026-12-04-2`, app `3d35acc`: the submitted agent; shared `grader` credentials are in
  `WASEL/README.md`). The server's own model key is off, so paste the presenter's OpenRouter key
  in **Step 1 · Add your OpenRouter key** before starting a chapter. It includes
  **Simulate driver reply** and **Inspect a recorded run**; newer changes on `main` reach Azure
  only through the Release workflow. For the local fallback, start the command below from the
  application repository after setting up the README's `.env`.
  Open [the local Playground](http://127.0.0.1:8780/operations/playground).
  The local setup uses Fixture Shop and makes real model calls.

  ```sh
  uv run --locked python -m wasel_runtime --settings examples/demo.toml serve --coordination-design case-agent --test-chat --auto-init --credentials-file .env
  ```

- Use **Start fresh** if a prior chapter is showing. Confirm with a second click within four
  seconds. In the local shop, older orders can remain in **Your shop's orders**. Use the newly
  created order number throughout.

## Live walkthrough

| Part | What to do | What the grader can verify |
| --- | --- | --- |
| 1. Open a case | Choose **A late parcel**, then **Make a late order**. Wait for the driver question. | The company timeline records the no-answer delay. The driver receives a question about this order. |
| 2. Propose an address change | As the driver, say “I called the number on the order and the customer did not answer. They called back and can receive tomorrow from 5 pm to 8 pm, but only at their office at Bliss Street, building 14, Hamra, not at the address on the order. I can take it there at 6 pm or 7 pm. Please ask the branch manager to approve the new address before I go.” (If the order's address is already in Hamra, use `Sassine Square, building 9, Achrafieh` instead. On `main` since `651c9c1`, **Simulate driver reply** sends this turn automatically; the earlier same-address 6 pm retry wording is the driver's own step under the charter and did not reliably reach the manager.) | The manager's chat shows the new office address, proposed time, and the evidence behind it. |
| 3. Change the time | After a proposal for 6 pm, reply as manager “I approve the new office address, but not at 6 pm. I approve delivery tomorrow at 7 pm only, with the same driver. Tell the driver to deliver at 7 pm.” If the report proposes 7 pm, swap the times. | The driver gets one instruction for the newly approved address and time. After the agent finishes the turn, open the case. It shows **Watching agreed step**, **Next to act on the agreed step**, and the next check in Beirut time. |
| 4. Record delivery | Use **Mark delivered** on the same order, then advance the shop clock past the case's next check. In the local rehearsal, two **+1 day** clicks reached the check. | Show the company's **Delivered** event and the closure record for that company step. The chapter shows **Done**. |

If replies stall or the flow diverges, state what happened and use the recorded evidence.

## Recorded fallback

The [instructor review rehearsal](team_handoff.md#instructor-review-of-the-frozen-case-agent-2026-12-02-moustafa)
ran the same late-parcel change on the Evaluation 2 version of the agent (2 December). The driver
got the 7 pm instruction, the case stayed open on the driver's delivery claim alone, and simulator
step 3 closed it. This walkthrough has not yet been rehearsed on the submitted agent: rehearse it
once on the hosted app before the demo.
For a replayable evidence discussion, open the [case-agent success trace and final company state](../experiments/course-traces/README.md)
(and on `main` since `7b97d5e`, **Inspect a recorded run** in the playground opens both saved
case-agent tuning plays read-only with zero model calls). That tuning case shows a different decision boundary: a merchant's claimed refund approval
was treated as unconfirmed, the manager denied approving it, and the case closed on Delivered.

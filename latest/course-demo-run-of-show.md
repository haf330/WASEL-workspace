# Course demo run of show

**Scenario:** A late parcel. Show the frozen case agent taking a manager's changed decision,
giving the driver the updated instruction, and closing on a company record.

## Before the demo

- Pin the demo checkout to the submission revision. Use the hosted case-agent playground
  once the team has verified its URL and revision. For the local fallback, start the command
  below from the application repository after setting up the README's `.env`.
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
| 2. Propose a retry | As the driver, say “I called the number on the order and the customer did not answer. They called back and can receive tomorrow from 5 pm to 8 pm. I can retry at 6 pm or 7 pm. I recommend 6 pm, but please ask the branch manager to authorize the time before I go.” | The manager's chat shows the proposed time and the evidence behind it. |
| 3. Change the time | After a proposal for 6 pm, reply as manager “I do not approve 6 pm. I approve a retry tomorrow at 7 pm only, with the same driver. Tell the driver to make the attempt at 7 pm.” If the report proposes 7 pm, swap the times. | The driver gets one instruction for the newly approved time. After the agent finishes the turn, open the case. It shows **Watching agreed step**, **Next to act on the agreed step**, and the next check in Beirut time. |
| 4. Record delivery | Use **Mark delivered** on the same order, then advance the shop clock past the case's next check. In the local rehearsal, two **+1 day** clicks reached the check. | Show the company's **Delivered** event and the closure record for that company step. The chapter shows **Done**. |

If replies stall or the flow diverges, state what happened and use the recorded evidence.

## Recorded fallback

The [instructor review rehearsal](team_handoff.md#instructor-review-of-the-frozen-case-agent-2026-12-02-moustafa)
ran the same late-parcel change on the frozen case agent. The driver got the 7 pm instruction,
the case stayed open on the driver's delivery claim alone, and simulator step 3 closed it.
For a replayable evidence discussion, open the [case-agent success trace and final company state](../experiments/course-traces/README.md).
That tuning case shows a different decision boundary: a merchant's claimed refund approval
was treated as unconfirmed, the manager denied approving it, and the case closed on Delivered.

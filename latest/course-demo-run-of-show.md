# Course demo run of show

**Scenario:** A cancel the company refused. **Goal:** show how a disputed cancellation becomes a
plan the Branch Manager can approve, then how a company record closes the case. Use a dedicated
invented shop. The checked-in local demo uses the points investigator. Name that agent at the
start, and identify the case agent separately if the evaluation results come up.

## Before the review

- Pin the demo revision and open the local [Playground](http://127.0.0.1:8780/operations/playground)
  using the app README's browser demo setup. Live replies make paid model calls. This draft was
  checked against app `8e4b603`. The live run recorded below used `1dafaf2`.
- Use **Start fresh** in the dedicated demo shop and keep the recorded fallback below open. If a
  reply takes more than a minute or the flow diverges, switch to the recorded outcome and describe
  the reason for switching.

## Live walkthrough

| Part | What the presenter does | What to show |
| --- | --- | --- |
| 1. The disputed cancellation | Open **A cancel the company refused** and choose **Make a refused cancel**. Point to the company timeline in **What happened in your shop**. | The company has a failed delivery attempt and a cancellation request the shop disputes. WASEL still needs to ask what happened. |
| 2. Driver and shop owner | Follow **Your move** and **Your turn**. If asked as the shop owner, say “Please keep the order. The customer can receive it tomorrow after 5 pm.” As the driver, say “There was no answer yesterday. I can take it tomorrow at 6 pm.” If WASEL asks for a commitment, confirm that time. | The driver receives a question grounded in the failed attempt. The shop owner supplies the availability, and the driver supplies the feasible attempt. |
| 3. Manager's decision | Open the Branch Manager chat when a report arrives. Point to the proposed retry and the facts behind it. Reply as the manager with an explicit decision addressing the actual proposal, for example “Lift the cancel request and retry tomorrow at 6 pm with the same driver.” | The manager authorizes the change. Show the plan passed back to the driver when it appears. If the report or follow-up does not arrive, use the recorded fallback. |
| 4. Company outcome | After showing the authorized plan, use **Mark delivered** for that order under **Your shop’s orders**. Advance with **+1 day** as needed, then select **Open the case** from the timeline. | **Mark delivered** plays the simulated company. Point to the Delivered step and the case closure. The case timeline and chapter status are the checks to watch. |

Suggested closing line: “WASEL gathered the facts and relayed the manager's decision. The
company record supplied the evidence that closed the case.”

## Recorded fallback

Show the [November 30 playground run](team_handoff.md#playground-chapter-3-played-live-2026-11-30-moustafa).
It used the same chapter with invented people. Walk through these recorded events:

1. WASEL contacted the shop owner and driver. The shop owner asked to keep the order and gave an
   after-5 window. The driver confirmed another attempt after 5.
2. WASEL asked the manager to lift the cancellation request and retry the next day. The manager
   agreed. WASEL messaged the driver and shop owner.
3. The presenter recorded Delivered in the simulated company and advanced the shop clock twice.
   The case closed on Delivered and the chapter showed **Done**, with six sent messages.

The recording is a written run record, and the observed flow is from `1dafaf2`. In that run WASEL
dropped the alternate phone number, so this example supports the approval and closure flow. It
also provides a concrete limitation if the instructor asks about information the agent missed.

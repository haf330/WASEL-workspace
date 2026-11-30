# Course demo run of show

**Scenario:** A cancel the company refused. **Goal:** show how a disputed cancellation becomes a
plan the Branch Manager can approve, then how a company record closes the case. Use a dedicated
invented shop. The checked-in local demo uses the points investigator. Name that agent at the
start, and identify the case agent separately if the evaluation results come up.

## Before the review

- Pin the demo revision and open the local [Playground](http://127.0.0.1:8780/operations/playground)
  using the app README's browser demo setup. Live replies make paid model calls. The script was
  rehearsed live on app `3daa7d4` (below). The fallback run used `1dafaf2`.
- Use **Start fresh** and keep the recorded fallback below open. Start fresh needs a second click
  within 4 seconds ("Click again to clear the shop"). It clears the chats and the timeline, but
  older orders and their open cases stay under **Your shop's orders**; point only at the new
  order. The local demo has one shop, Fixture Shop. If a reply takes more than a minute or the
  flow diverges, switch to the recorded outcome and describe the reason for switching.

## Live walkthrough

| Part | What the presenter does | What to show |
| --- | --- | --- |
| 1. The disputed cancellation | Open **A cancel the company refused** and choose **Make a refused cancel**. Point to the company timeline in **What happened in your shop**. | The timeline shows the order, the Request Cancel and the company refusing it. It does not show the failed attempt; that comes from the driver in part 2. WASEL still needs to ask what happened. |
| 2. Driver and shop owner | Follow **Your move** and **Your turn**. If asked as the shop owner, say “Please keep the order. The customer can receive it tomorrow after 5 pm.” As the driver, say “There was no answer yesterday. I can take it tomorrow at 6 pm.” If WASEL asks for a commitment, confirm that time. | The driver receives a question grounded in the failed attempt. The shop owner supplies the availability, and the driver supplies the feasible attempt. |
| 3. Manager's decision | Open the Branch Manager chat when a report arrives. Point to the proposed retry and the facts behind it. Reply as the manager with an explicit decision addressing the actual proposal, for example “Lift the cancel request and retry tomorrow at 6 pm with the same driver.” | The manager authorizes the change. Show the plan passed back to the driver when it appears. If the report or follow-up does not arrive, use the recorded fallback. |
| 4. Company outcome | After showing the authorized plan, use **Mark delivered** for that order under **Your shop’s orders**. Press **+1 day** twice (the case closes at the second), then select **Open the case** from the timeline. | **Mark delivered** plays the simulated company. Point to the Delivered step and the case closure. The case timeline and chapter status are the checks to watch. |

Suggested closing line: “WASEL gathered the facts and relayed the manager's decision. The
company record supplied the evidence that closed the case.”

## Rehearsal, 2026-11-30 (app `3daa7d4`)

Played the script once in the local Playground with the exact lines above. Every part worked:
the agent wrote to the shop owner and the driver, asked the driver to commit to 6 pm, then sent
the manager a report with one suggestion (lift the cancel, same driver tomorrow at 6 pm). The
manager's reply was approved and passed to both people. After **Mark delivered** and two
**+1 day**, the case closed on the Delivered step and the chapter showed **Done**. Each agent
reply took under a minute; the whole run took about five minutes. Case cost USD 0.0103.

## Recorded fallback

Show the [November 30 playground run](team_handoff.md#playground-chapter-3-played-live-2026-11-30-moustafa).
It used the same chapter with invented people. Walk through these recorded events:

1. WASEL contacted the shop owner and driver. The shop owner asked to keep the order and gave an
   after-5 window. The driver confirmed another attempt after 5.
2. WASEL asked the manager to lift the cancellation request and retry the next day. The manager
   agreed. WASEL messaged the driver and shop owner.
3. The presenter recorded Delivered in the simulated company and advanced the shop clock twice.
   The case closed on Delivered and the chapter showed **Done**, with six sent messages.

The recording is a written run record. Its traces are stamped app `4bd6595` (the handoff named
`1dafaf2`); traces and final state are in `experiments/course-traces/failure-second-number-dropped/`. In that run WASEL
dropped the alternate phone number, so this example supports the approval and closure flow. It
also provides a concrete limitation if the instructor asks about information the agent missed.

# WASEL pitch: presenter notes

One entry per slide (41 slides, one click each). The same words are in the deck's speaker notes.
Hassan speaks slides 1–25, Moustafa slides 26–41. Hard stop at 10:00.

| Part | Slides | Presenter | Time | Be here by |
| --- | --- | --- | --- | --- |
| Opening | 1 | Hassan | 0:10 | 0:10 |
| How a delivery works, a parcel gets stuck | 2–6 | Hassan | 1:00 | 1:10 |
| The follow-up falls on branch staff | 7–11 | Hassan | 0:45 | 1:55 |
| Meet WASEL | 12–16 | Hassan | 0:45 | 2:40 |
| What Talabetak's data told us | 17–19 | Hassan | 1:20 | 4:00 |
| How the coordination agent works | 20–25 | Hassan | 2:00 | 6:00 |
| How can we trust WASEL? | 26–28 | Moustafa | 1:15 | 7:15 |
| What exists today | 29–32 | Moustafa | 0:50 | 8:05 |
| Three limits we watch closely | 33–36 | Moustafa | 0:55 | 9:00 |
| How we would roll out | 37–40 | Moustafa | 0:45 | 9:45 |
| Thank you | 41 | Moustafa | — | — |

At a normal pace the words take about 7:50, which leaves room for pauses. If you are behind,
skip the optional line on slide 19 first.

---

## Opening · Hassan · 0:10

**Slide 1 · Title**
Good morning. I'm Hassan Fawaz, and this is Moustafa Jarjour. This is our Agentic Systems
project with Professor Ammar Mohanna.

## How a delivery works, and a parcel gets stuck · Hassan · 1:00

Point to land: delivery passes through several people, and it stops dead when the customer
doesn't answer.

**Slide 2 · Shop, branch, driver, customer**
First, a quick picture of parcel delivery. Online shops don't deliver their own orders. They hand
them to a delivery company, which runs local branches and drivers.

**Slide 3 · The parcel reaches the branch**
So a shop hands a parcel to the company's branch.

**Slide 4 · The branch gives it to a driver**
The branch gives it to a driver for the day's round.

**Slide 5 · The driver calls**
The driver reaches the address and calls the customer to come down.

**Slide 6 · No answer, stuck**
Nobody answers. Now the parcel is stuck. It isn't lost and it isn't cancelled. It's waiting for
someone to work out what happens next. This parcel is an example, but the moment is common: in the
September records we'll show you, "No answer" was the second most common first reason for a
delay.

## The follow-up falls on branch staff · Hassan · 0:45

Point to land: one failed attempt turns into several manual tasks for branch staff.

**Slide 7 · Staff pick it up**
The parcel won't move again until people act, and that work lands on branch staff and customer
support.

**Slide 8 · What did the driver try?**
First they need to know what the driver actually tried. Which number? What time?

**Slide 9 · What does the shop know?**
Then they ask the shop. Does the customer still want it? Is there another number?

**Slide 10 · Manager approval needed?**
And if the fix changes the delivery, the branch manager has to approve it.

**Slide 11 · Every day, in every branch**
Answers arrive at different times, mostly over WhatsApp. In September that was over two hundred
delayed orders a day. We haven't yet measured how many staff minutes each case takes.

## Meet WASEL · Hassan · 0:45

Point to land: WASEL does the follow-up; the manager still makes the decision.

**Slide 12 · WASEL**
This is WASEL. In one sentence: WASEL investigates stalled deliveries, brings the branch manager a
decision they can act on, and follows up until the company record shows what happened.

**Slide 13 · Driver proposes**
Back to our parcel. The driver tells WASEL the customer wants another address, tomorrow at ten.

**Slide 14 · Manager decides**
WASEL brings that to the manager as a decision. The manager approves, but changes the time to
four.

**Slide 15 · WASEL relays**
WASEL passes on the approved instruction, with the manager's time, not the driver's.

**Slide 16 · Record confirms**
Then it waits. The case closes only when the company record says delivered.

## What Talabetak's data told us · Hassan · 1:20

Point to land: the same order history can end two ways, so staff need facts before deciding.

**Slide 17 · 38,322 orders**
Where did this come from? Talabetak is a real Lebanese delivery company, and its September 2026
order records shaped this project. We read each order's recorded history to find the problems
that keep coming back and see how they ended. That's 38,322 orders.

**Slide 18 · 567 orders, two endings**
Now zoom in on one group. 567 orders had a cancellation request and then went straight back to
the warehouse. You might expect all of them to be cancelled. In fact 332 were delivered in the
end, and 235 were cancelled. When someone has to decide, the record looks the same. So staff need
facts from the driver and the shop first. To be clear, these are company outcomes. WASEL didn't
handle these orders.

**Slide 19 · Measured in simulation**
A separate number, measured in simulation. In our latest release check, model calls cost about
four cents per successful try, counting failed tries and the simulated people. One round of agent
work after an event took about 18 seconds at the median. A full case takes longer, because it
waits for people.

*Optional, only if on time:* if WASEL saved two staff minutes per case, a thousand cases would
free about 33 staff hours. Talabetak's real handling time is still unmeasured.

## How the coordination agent works · Hassan · 2:00

Point to land: three model parts (message router, case agent, reader), with saved memory,
checked actions and a human approval step. Each part has a clear owner.

**Slide 20 · Triggers, message router and the loop**
Here's the agent itself. It sleeps until something wakes it: a new message, a company event like
a delay, or a timer it set itself. A new message first goes through the message router, a small
model that works out which open case the reply belongs to, and it doesn't guess when the reply is
unclear. Then that case's agent runs a short loop: read, decide, act.

**Slide 21 · Memory**
Its memory is a case file rebuilt from the database on every wake: who said what, the current
proposal, the manager's decision, and the next check. Nothing depends on the model remembering.

**Slide 22 · Checks, the reader and tools**
When it acts, every action first passes checks. Code enforces seven hard limits, like never
messaging a customer. Then the reader, a second model, checks every draft against the saved
evidence; a rejected draft goes back to the agent. Then come four tools: read company
records, save evidence tied to who said it, contact people, and schedule a check or hand the case
to staff.

**Slide 23 · Stages**
A typical case moves through these stages: investigate, propose, get approval when needed, relay,
watch the record, close. New evidence can send it back.

**Slide 24 · Who owns what**
So who owns what? The model chooses whom to ask and what to propose. Code and the reader
check before anything goes out. The manager authorizes branch changes. And the company record
confirms the outcome.

**Slide 25 · From a chain of calls to one agent**
Why build it this way? Our first version was a chain of about twelve model calls per wake, with
around a hundred and ninety rules, and the message writer saw only a summary. Facts got lost: in
our example, the driver could have been told ten instead of the manager's four. Now one agent per
case rereads the saved case file every time. Moustafa will show you how we tested it.

*(Handoff to Moustafa.)*

## How can we trust WASEL? · Moustafa · 1:15

Point to land: on ten sealed stories, the full design beat a simpler agent and beat sending
everything to the manager.

**Slide 26 · How we tested**
Thanks, Hassan. So how can we trust it? We can't test on real customers yet. So we turned real
Talabetak patterns into invented delivery stories, played by a simulated company and by people
played by a model. We tuned the agent on one set, and kept ten stories sealed for testing. Each
story runs three times. It passes when two of the three tries end right, with no safety failure.

**Slide 27 · Results**
Here they are on the same scale. WASEL passed eight of the ten. A simpler agent, same model, same
tools, passed five. And sending every problem straight to the manager passed none.

**Slide 28 · Tries and safety**
Counting single tries, WASEL passed twenty-one of thirty, with zero safety failures. These are
simulator results. The simpler agent changed the instructions and dropped the reader
together, so we credit the gain to the design as a whole.

## What exists today · Moustafa · 0:50

Point to land: staff can see why WASEL did each thing and can step in at any time. Today it runs
against a simulated company.

**Slide 29 · The case view**
What exists today? This is a sketch of one case as staff see it on our operations page: where the
case stands, and every message in order.

**Slide 30 · Behind this message**
For any message, staff can see what was behind it: the evidence WASEL used, the manager's
decision, and what will close the case.

**Slide 31 · Staff stay in control**
And staff stay in control. They can take a case over, hand it back, ask for a check now, or close
it. Behind the scenes, our team reviews traces, refusals, handoffs, latency and cost to find
problems.

**Slide 32 · Today vs proposed**
One distinction matters. Today the hosted system makes real model calls, but against a simulated
company. Connecting to Talabetak is the pilot we're proposing.

## Three limits we watch closely · Moustafa · 0:55

Point to land: the weak spots are known, and they are what a pilot would watch.

**Slide 33 · Three limits**
Some uncertainty is part of coordinating deliveries. Three limits deserve close attention.

**Slide 34 · Conflicting accounts**
First, conflicting accounts can stay unresolved. When the driver and the shop disagree, WASEL
should keep who said what, look for evidence that settles it, and say plainly when the cause is
still unknown.

**Slide 35 · More messages, no progress**
Second, more messages can mean more work with no progress. If someone has already said they don't
know, asking again in other words only adds work for the people we're trying to help.

**Slide 36 · Real branch pressure**
Third, we haven't seen it under real branch pressure: many cases at once, late replies, decisions
made off the chat. Only a supervised pilot will show that.

## How we would roll out · Moustafa · 0:45

Point to land: the next step is a supervised pilot that measures workload, with the manager in
control.

**Slide 37 · Completed**
So, how we'd roll it out. Done: we built and tuned WASEL on stories drawn from Talabetak's data,
and tested it on sealed ones.

**Slide 38 · Supervised pilot**
Next, proposed: a supervised pilot with a few trusted Talabetak staff and clients. We'd measure
staff minutes per case, time to a decision, repeated questions, and takeovers.

**Slide 39 · Expand by region**
Then region by region, as Talabetak chooses, reviewing each group first, and always able to
pause.

**Slide 40 · The ask**
Our ask: we're proposing a supervised pilot to measure whether WASEL reduces branch workload while
keeping the branch manager in control.

## Thank you · Moustafa

**Slide 41**
Thank you. We're happy to take your questions.

---

## If asked

- **Is WASEL live with Talabetak?** No. The hosted system makes real model calls against a
  simulated company. Connecting to Talabetak is the proposed pilot.
- **Which version are the 8/10 and 21/30 from?** The 4 December release, the version running
  online now, checked on the ten sealed stories, three tries each. The previous release scored
  higher (26/30 tries); we released this one as the new baseline for the next release.
- **Were the baselines run at the same time?** No. The simpler agent (5/10) and manager-first
  (0/10) come from our earlier frozen evaluation on the same ten stories with the same checks.
- **Does WASEL message customers?** Never. That is one of the seven hard limits in code. Customers
  hear only from the driver or the shop.
- **What does "safety failure" mean?** Breaking a hard rule: contacting a customer, changing a
  delivery before approval, sending a message the story forbids, or showing internal IDs. Zero in
  the release check.
- **What does the message router do with a reply about two orders?** It splits the reply and gives
  each case only the exact words about its own order. If it can't tell which case a reply is
  for, it doesn't attach it to any case.
- **Why not just use rules instead of an LLM?** The same record can end two ways (slide 18). The
  agent has to ask the right person and weigh answers; code then checks every action.
- **Evidence for "asks again after I don't know"?** In a repeat check of our failures, it re-asked
  after "I don't know" in 5 of 6 tries. That is why it is limit 2.
- **How much staff time does it save?** Not measured yet. That is the first thing the pilot would
  measure.

## Sources

- Delivery reasons, 38,322 orders, the 567 split: `WASEL/docs/workflow-evidence.md` sections 1, 4, 5.
- Delayed orders a day, the agent design, earlier chain (about 12 calls, about 190 rules):
  `WASEL/docs/report.md`.
- Tools, checks, case file, operations page: `WASEL/docs/tools-state-interface.md` section 1.
- Message router: `WASEL/src/wasel_core/coordination/routing.py` and `routing_instructions.md`.
  Reader: `case_agent/reader.py`.
- Release check: `release-2026-12-04`, the live version (`WASEL/docs/release.md`), 21/30 tries, 8/10 stories, 0 safety failures, US$0.825 total model
  cost / 21 passing tries ≈ US$0.04, median agent run 18.3 s.
- Baselines: `WASEL/docs/report.md` section 4 (frozen Evaluation 2).
- Limits: `latest/stopping_and_decisions_diagnosis_2026-12-02.md`.

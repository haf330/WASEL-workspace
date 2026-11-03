# Stage 4 investigating agent: design

Agreed with the owner on 2026-11-03 (M45–M50 in `stage4_coordination_discussion.md`). Design only: none
of this is built. Application work waits for Increment 3 to be published, because it touches the same
files. Replaces the "ask as little as you can, propose as soon as you can" behaviour of Increment 2.

## Progress

**Step 1, 2026-11-03, application `70b4515`:** simulated order details and original order, phone comparison,
earlier-cases read, the hidden-cause probe and a baseline. Not connected to the agent.

**Baseline of today's agent:** `experiments/coordination-investigation/`, 12 scenarios × 3 runs, one run lost to a
provider failure, so 35 scored. The judge found the true cause in 7, part of it in 8, and not in 20. Two proposals
stated a wrong cause as likely. 19 had a solution that would address the true cause. The agent averaged 1.54
questions to people and made 1 read call in 35 runs. Agent cost $0.0514, people and judge $0.0060.

**How far to trust it.** The scenarios, rubric and fact sheets were written by the coding agent. The judge can be
generous: one proposal scored "yes" recommended cancelling "because the merchant requested cancellation", which
the merchant never did. It also cannot see the order details it is being scored against, so a fair target for the
redesign is improvement on this same set, not a pass mark. Read the proposals as well as the numbers.

**Step 2, 2026-11-03, application `48749e7`:** read tools and comparison connected, saved evidence and working theory (schema 11), question
and stop rules, conclusion-first proposal, draft cause hints. Same 12 scenarios × 3:

| | Old agent (35 scored) | Reasoning off (36) | Reasoning low (36) |
|---|---|---|---|
| True cause found | 7 | 26 | 22 |
| Part of it | 8 | 6 | 12 |
| Missed | 20 | 4 | 2 |
| Wrong cause stated | 2 | 3 | 4 |
| Solution would address it | 19 | 30 | 32 |
| Mean questions to people | 1.54 | 4.08 | 3.94 |
| Agent cost | $0.0514 | $0.2517 | $0.1964 |

**No clear difference between off and low.** The 26 against 22 could be chance, and low was ahead on misses and
solutions. Off stays because it is the existing setting and low showed no clear gain. Only `low` was tried, not a
higher setting, and no other model. Each step already has a short `thought` field, so "off" is not thinkless.

**Still weak:** parcel never loaded (off: none fully found), bad-hour calls and the wrong "Wrong Number" label
(inconsistent, and the source of off's wrong causes with the parcel scenario). In three of the four earlier
warehouse-staff runs the agent asked only the silent clerk and never tried the driver, then proposed at 24 hours; the
final run did ask. Wrong causes did not fall. The same trust limits apply: invented scenarios, generous judge.

**Found by the regression probe and fixed:** the three-question limit also applied after a decision, and a pending
follow-through deadline blocked answering someone who had asked something back. A driver's "What time should I go?" was
recorded as a refusal. The limit now ends at the manager's decision, as the coding agent's reading of M50, and the
follow-up probe reached will_apply in 3 of 3 runs. After the 36-run scoring only post-decision wording and code changed,
so those scores were not rerun.

**Weak-case investigation, 2026-11-03 (saved results only, no fix built yet).** Off and low runs read together:

- **The deciding question decides the result.** Bad-hour calls: the merchant was asked about the customer's availability
  in 3 of 6 runs, and exactly those 3 found the cause. Wrong "Wrong Number" label: asked in 0 of 6, never fully found.
  Parcel never loaded: nobody asked whether the driver physically had it in 0 of 6, never fully found.
- **A stock question replaces thinking.** 56 of 64 first questions to the merchant were about last speaking to the
  customer or confirming the number, close to the example in the instructions.
- **The theory is not tested.** 64 of 72 proposals ruled out nothing, and about 38 of 72 had an "or" inside the most
  likely cause. Some kept "dialled a different number" after the numbers matched.
- **One person's silence.** The warehouse scenario missed in 3 of 5 runs: the agent did not ask the driver before the
  24-hour proposal. It often asks one person at a time.
- **The probe adds noise.** About a quarter of saved claims (74 of 301) contain "I don't know" or similar. Simulated
  people deny ordinary facts missing from their sheet, such as which number they dialled, and that fed some wrong causes.
  `asked_key_question` (33 of 36) overstates: "when" matches almost any question.

Proposed fixes await the owner. Counts come from text matching over saved proposals, so treat them as approximate.

## The problem

In Increment 2 the agent relayed statements. Across a 17-case live run it never called a read tool. It could
see only the order's steps, it was told not to dig, reasoning was off, and the test cases were easy.

## The new behaviour

Find where the problem lies, then propose a solution that follows from the cause. Example: on "Wrong
Number" with a merchant saying the number is right, the possible causes are the company record, the driver,
the merchant, or a wrong label. The agent reads the order, asks the driver and merchant independently which
number they have, code compares them, and the proposal says which cause the evidence supports.

## Parts

1. **Read tools, simulated first.** First: order details, the original order the merchant submitted, earlier
   cases on this order. Later, once those work: the driver's other orders that day, the merchant's recent
   problem orders. Whether Talabetak can supply any of them is a T009 question.
2. **Working theory saved with the case.** A list of possible causes, each open, supported or ruled out. Code
   accepts supported or ruled out only with a cited company step, company record or claim.
3. **Compare tool.** Code compares phone numbers exactly, using the phone library WASEL already has. Not the
   model by eye. Other value types as they are needed.
4. **Questions earn their place.** Each one says what each possible answer would change. Asking again or
   challenging a conflicting story is allowed. Repeating what is already answered is not.
5. **Proposals state a conclusion.** Most likely cause and evidence, what was ruled out, what was not checked,
   and a solution that follows. "Could not determine" stays allowed if it says what was tried. A finding is
   labelled as the agent's conclusion, never as fact.
6. **Room to think.** Reasoning on, with models compared live before choosing.
7. **Harder tests.** Each scenario has a hidden true cause that simulated people reveal only if asked the right
   question. Some are vague, wrong or contradict themselves. Scored on finding the true cause and on how many
   questions it took.

## Agreed rules

- **Independent answers (M47).** Never show the company's phone number to the driver or merchant before they
  have answered. After that, share it only if the manager's decision needs it.
- **Challenging (M48).** Polite and factual, such as "the record shows a call at 2pm, what happened?". No
  accusing anyone. Blame stays out of messages to the driver and merchant; only the manager sees "most likely
  cause: driver error".
- **Stopping (M50).** One cause clearly supported, or no remaining question could change the solution, or 3
  questions per person per case, or the 24-hour silence rule (M12). The limit is a guess to tune.

## Unchanged

The manager decides. WASEL changes no company records and contacts no customers. Statements stay claims. Code
picks the contacts, and people's text is data, never instructions.

## Wide list of possible causes: DRAFT for owner review

Hints the agent reads, never a fixed flow (M2, M49). **Written by the coding agent from general delivery logic,
not from company data or a company rule, and not yet reviewed by the owner.** Reason names beyond those in the
decisions file are invented; T009 asks for the company's full list. An order can have more than one cause, and
the agent can conclude a cause not listed.

**Who can be at fault, for any reason:** the customer, the merchant, the holder or driver, branch or warehouse
staff, customer service, WASEL's own intake, the company system, or nobody (a label that does not fit).

### Phone and contact

- **Wrong number:** wrong in the company record; merchant gave it wrong; typo at entry; changed since the order;
  driver dialled wrong or used an old number; digits or country code misread; customer gave the merchant a wrong
  number; a second contact exists and was not tried; number is right and the label is wrong.
- **No answer:** customer busy or asleep; out at that time; called at a bad hour; unknown-number calls ignored;
  phone off or out of coverage; wrong number mislabelled; driver did not actually call; too few attempts; call
  made but the driver's line failed; customer avoiding the delivery.
- **Number out of service or unreachable:** line cancelled; roaming or abroad; coverage problem; bad format.

### Customer choice

- **Customer refused:** changed their mind; item no longer wanted; bought elsewhere; price or delivery fee
  dispute; item not what they ordered; parcel looked damaged; expected a different date; asked to open first;
  no money at the time; a family member refused for them; never ordered; merchant and customer disagree;
  the driver misread a postponement as a refusal.
- **Customer postponed or numerous postpones:** genuinely away; waiting for money; avoiding without saying no;
  delivery times keep clashing; driver and customer never agreed a time; same customer has a pattern of this;
  driver recording attempts that did not happen.
- **Customer asks to cancel:** real cancellation; merchant unaware; merchant already resolved it with the customer;
  cancel request made by someone else; driver's reading of an unclear reply.
- **Customer not at the address:** moved; at work; wrong time window; someone else could receive it; wanted a
  different address and told only the merchant.

### Address and route

- **Wrong or unclear address:** wrong in the company record; merchant copied it wrong; customer gave it vaguely;
  landmark only; missing building or floor; two places share a name; changed since the order; driver could not
  find it; driver did not ask.
- **Wrong area or route:** WASEL or staff assigned the wrong area; company route data wrong; order in the wrong
  branch; driver handed the wrong route; area outside coverage.
- **Could not reach the place:** road closed; security or checkpoint; weather; building access; distance beyond
  what the driver can do in the day.

### Parcel

- **Parcel not with the driver:** left at the warehouse; never loaded; transfer not finished; scanned but not
  physically moved; held by a virtual holder; handed to another driver.
- **Lost, or location unknown:** record and reality disagree; misrouted between branches; mixed up with another
  parcel.
- **Damaged:** before pickup; packed badly; in transit; at the warehouse; customer's claim is unverified.
- **Wrong item or contents:** merchant packed the wrong thing; labels swapped; order details differ from contents.
- **Size or weight problem:** too heavy or bulky for that driver or service; service wrongly classified.

### Money

- **Payment or amount disagreement:** wrong price on the record; merchant changed it; currency confusion; delivery
  fee disputed; customer was told a different amount; `Paid` recorded before delivery.
- **Customer cannot pay now:** waiting for salary; expected card or transfer; no change.

### Driver and operations

- **Driver capacity:** too many orders; ran out of time; vehicle problem; sick; shift ended; route order poor.
- **Driver avoiding the order:** far area; low value; dispute with the customer; requesting cancel to clear their
  list.
- **Branch or transfer delay:** every-other-day transfer not yet due; branch backlog; waiting at a warehouse;
  transfer line delay; holiday or closure.
- **Staff action:** recorded in the wrong status; wrong reason chosen; CS requested on someone's behalf;
  duplicated request; applied to the wrong order; never updated after acting.

### Merchant

- **Merchant unreachable or slow:** did not see the CRM message; different person handles replies.
- **Merchant's reply conflicts with the facts:** has not spoken to the customer; repeating old information; acting
  on hope; wants to avoid a return fee; has a different understanding of the order.
- **Merchant wants a different outcome:** return instead of re-deliver; a different address or customer; refund
  or compensation request, which WASEL cannot promise.

### Records and duplicates

- **Duplicate or mistaken order:** entered twice; test order; wrong merchant account.
- **Conflicting reasons across steps:** different people recorded at different times, as in pattern C; only the
  latest reason was believed; a reason copied forward without checking.
- **Delay with no clear reason:** blank or generic reason; system action rather than a person's; old step.
- **Fraud or abuse suspicion:** repeated fake attempts; invented customer; a person giving false statements. The
  agent reports the evidence to the manager and accuses nobody.

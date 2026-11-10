# Checklist ideas per recorded reason (gathered 2026-11-10)

For the owner, before building the per-reason checklists. This is a pool of ideas, made as wide as possible; it is not the
checklist. Each line is something a dispatcher might need to know, written as a fact to find out, with who would know it.

Where each idea comes from:
- **[W]** public web sources (list at the end). Almost all are logistics-vendor blogs and help pages, mostly from India, where
  "NDR" (non-delivery report) handling is a product category. None is a courier standard, and none is about Lebanon.
- **[B]** our own 15 invented scenarios and the 90 bench plays (facts the agent missed).
- **[O]** what the owner has said about Talabetak.
- **[E]** the earlier outcome research, `recurring_outcomes_research.md`.
- **[C]** the second search, run by the owner with another chatbot (section "Second search" below). **[C*]** means that
  chatbot marked the item "no source": it is its own reasoning.

**Nothing here is a Talabetak rule.** Reason names are the ones in our scenarios. The real reason codes, and what a dispatcher
does for each, are asked under T009.

In WASEL the customer is reached only through the merchant, and the driver is "the parcel holder". "Ask the customer" in a
source becomes "ask the merchant to ask the customer" here.

## Checks that apply to every reason

| # | Fact to find out | Who would know | From |
|---|---|---|---|
| G1 | Does the driver physically have the parcel now? (not only "the record shows it with me") | driver | B |
| G2 | Was an attempt really made: did the driver go to the address, call, or both? | driver | W, B |
| G3 | How many attempts, and at what times of day? | driver, record | W, B |
| G4 | Which phone number did the driver use, and where did they take it from (the list, their phone)? | driver | B |
| G5 | Do the order details the driver has match the record, and match what the merchant submitted? (tool: order details as first submitted) | tool, driver, merchant | B |
| G6 | Has the merchant actually spoken to the customer since the problem, and when? | merchant | B |
| G7 | What does the customer say happened on their side (were they called, was anyone at the door)? | merchant (asks customer) | W, B |
| G8 | Does the customer still want the order? (taken as yes after a rejection unless someone says otherwise) | merchant | O, W |
| G9 | Is there anything that limits when or how the customer can be reached or receive (work hours, travel, sleeping, away until a date)? | merchant | B, W |
| G10 | Can the driver still deliver on this outing, and if not, what stops it (route, time, area already passed)? | driver | O, B |
| G11 | Is there another number or another way to reach the customer (second phone, WhatsApp)? | merchant | W |
| G12 | Is there another way the parcel could be received: another person, another address, a pickup point? | merchant (asks customer) | E, W |
| G13 | Were there earlier cases on this order, and how did they end? (tool: earlier cases) | tool | B |
| G14 | How many delays and cancel requests does the order already have? Is there an attempt limit? | tool, company rule | W, E |
| G15 | Did the driver leave any note or tell customer service something different from the recorded reason? | driver | B |
| G16 | Is the recorded reason the driver's own choice, or was it entered by someone else (customer service)? | driver | B |

## No Answer / customer unreachable

| # | Fact to find out | Who would know | From |
|---|---|---|---|
| N1 | Did the phone ring with no pickup, was it switched off, out of service, or busy? | driver | W |
| N2 | When were the calls made (time of day), and how many each time? | driver | B, W |
| N3 | Did the driver also go to the address, or only call? | driver | W, B |
| N4 | Did the driver try another channel (WhatsApp message, SMS)? | driver | W |
| N5 | Does the customer say they received any call or missed call? | merchant | B, W |
| N6 | What kept the customer from answering (at work, asleep, phone away, does not answer unknown numbers)? | merchant | B |
| N7 | When can the customer take a call or receive? (as a limit the customer gives, not a slot WASEL proposes) | merchant | B, W |
| N8 | Is the number on the driver's list the one the merchant has for the customer? | driver, merchant, tool | B |
| N9 | Is there a second number? | merchant | W |
| N10 | Does the driver's route reach that area at a time the customer can receive? | driver | B |
| N11 | If the merchant can reach the customer now, can the driver try again on this outing? | merchant, driver | O, B |

## Wrong Number

| # | Fact to find out | Who would know | From |
|---|---|---|---|
| P1 | Exactly which number was called? | driver | B |
| P2 | What happened on the call: a stranger answered, out of service, no ring, no answer? | driver | B |
| P3 | Where did the driver get that number: the delivery list, or a number saved from an earlier delivery? | driver | B |
| P4 | What number does the merchant have for the customer? | merchant | B |
| P5 | What number does the record show now, and what was first submitted? (tool) | tool | B |
| P6 | If they differ: who has the right one? Can the merchant check against the customer's own message or chat? | merchant | B |
| P7 | Has the merchant reached the customer on their number recently, and when? | merchant | B |
| P8 | Does the corrected number reach the customer now? (driver calls it and says what happened) | driver | B, W |
| P9 | Is "Wrong Number" really what happened, or was it nobody answering and the label was chosen wrongly? | driver | B |
| P10 | Did the customer change their number since ordering? | merchant | W |

## Customer refused

| # | Fact to find out | Who would know | From |
|---|---|---|---|
| R1 | What exactly did the customer say or do? (the words, not the verdict) | driver | B |
| R2 | Was it at the door or on the phone? | driver | B, W |
| R3 | Who refused: the customer, or someone else at the address? | driver | B |
| R4 | The reason given: price, changed mind, bought elsewhere, no cash now, not home that day, wants to open it first, wrong or damaged item, never ordered, took too long | driver, merchant | W, E, B |
| R5 | Did the customer refuse the order, or only that day or that moment (asked for another day)? | driver, merchant | B |
| R6 | If a date or limit was given (away until a day), what was it, in their words? | driver, merchant | O, B |
| R7 | What amount did the driver ask for, and what does the list show? | driver | B |
| R8 | What amount did the merchant agree with the customer, and what did the merchant submit? (tool: as first submitted) | merchant, tool | B |
| R9 | If the price is the issue: will the merchant accept the amount the customer expects? Will the customer accept the listed amount? | merchant | B, W |
| R10 | Is there a currency or change problem (USD or LBP, no change)? | driver | E |
| R11 | Is the merchant's "the customer wants it" based on speaking to the customer after the refusal? | merchant | B |
| R12 | Does the customer deny having ordered at all? | merchant, driver | E, W |
| R13 | Would a change to the order make the customer accept (item, size, amount)? | merchant | W |
| R14 | Is there a refusal fee or return fee that affects what the merchant wants? | company rule | E |

## Address not found

| # | Fact to find out | Who would know | From |
|---|---|---|---|
| A1 | What part of the address could not be identified (which street, which building, which of several landmarks)? | driver | B |
| A2 | Where did the driver actually go and look? | driver | B |
| A3 | Did the driver call the customer for directions, and what happened? | driver | B, W |
| A4 | The fuller address: building name, floor, a nearby landmark, the street | merchant (asks customer) | B, W |
| A5 | Can the customer send a map location pin? | merchant | W |
| A6 | Is the area inside the delivery zone of this branch and driver? | company, driver | W |
| A7 | Is anything blocking access (gate, guard, closed building, restricted hours)? | driver, merchant | W |
| A8 | Is the address on the list the same as the merchant submitted? (tool) | tool | B |
| A9 | With the fuller address, can the driver find it and deliver on this outing, or has the driver left the area? | driver | O, B |
| A10 | Is the customer home or reachable to guide the driver now? | merchant | B |

## Customer not at address / nobody opened

| # | Fact to find out | Who would know | From |
|---|---|---|---|
| H1 | Did the driver go to the door, ring or knock, and for about how long? | driver | W, B |
| H2 | At what time? | driver | B, W |
| H3 | Did the driver also call from the door? | driver | W |
| H4 | Was anyone else there (neighbour, doorman, family) and what did they say? | driver | E, B |
| H5 | Does the customer say they were home then, and that nobody came? | merchant | B |
| H6 | Is the address the driver went to the right one (building, floor)? | driver, merchant | B |
| H7 | Could the customer have missed it (bell not working, did not hear)? | merchant | B |
| H8 | When the accounts cannot both be shown: report both and blame neither | — | B |

## Other reasons seen in sources, to ask Talabetak about

- Cash not ready at the door; customer asks to pay another way. [W, E]
- Customer asked to reschedule (future delivery). [W]
- Out of delivery area; area not serviceable that day. [W]
- Access blocked: gated building, office closed, security. [W]
- Business closed at delivery time. [W]
- Customer wants to open or check the parcel before paying. [E]
- Wrong or damaged item; parcel damaged in transit. [W, E]
- Parcel not on the van: never loaded, left at the warehouse, missorted. [B]
- Duplicate order; customer already received the same order. [W]
- Customer says they never ordered. [E, W]
- Weather, road closure, security situation, vehicle problem. [W]
- Driver ran out of time on the route. [W]

## Practices in sources that conflict with the owner's rules

- Sources recommend offering the customer a delivery slot ("today or tomorrow?"). The owner's rule is that nobody asks for or
  promises a delivery time; a limit the customer gives is passed on as given.
- Sources contact the customer directly by WhatsApp, SMS or automated call. WASEL never contacts customers.
- Sources verify an attempt with GPS position, call logs, a photo of the closed door or a one-time code. WASEL has none of these
  and may not voice doubt; it can only ask what happened. Whether Talabetak has any such record is a T009 question.
- Sources treat two or three attempts as the limit before return. No Talabetak limit is known.

## Sources

- [Shipmozo: NDR reattempt workflow](https://www.shipmozo.com/blog/ndr-reattempt-workflow-ecommerce) (reason-to-action table and call scripts)
- [ClickPost: NDR documentation](https://docs.clickpost.ai/docs/non-delivery-report-ndr-1), [ClickPost: reasons for NDR](https://clickpost.ai/blog/top-8-reasons-for-ndr-in-ecommerce-and-how-to-solve-them)
- [iThink Logistics: NDR in logistics](https://www.ithinklogistics.com/blog/ndr-in-logistics/), [ShipDelight: top reasons for NDRs](https://blog.shipdelight.com/2024/12/top-7-reasons-for-ndrs-in-e-commerce.html)
- [eShipz: NDR actions](https://eshipz1.zohodesk.in/portal/en/kb/articles/ndr-actions) (landmark change, alternate mobile)
- [Amazon Shipping: non-delivery reports API](https://developer-docs.shipping.amazon.com/apis/changelog/pre-launch-announcement-amazon-shipping-non-delivery-reports-api) (reschedule, reattempt with notes, return)
- [Shiprocket: fake delivery attempts](https://www.shiprocket.in/blog/know-how-you-can-prevent-fake-delivery-attempts), [Eshopbox: reporting fake attempts](https://help.eshopbox.com/en/articles/8543865-reporting-and-resolving-fake-delivery-attempts), [Shipmozo: fake delivery attempt](https://www.shipmozo.com/encyclopedia/fake-delivery-attempt)
- [Upper: re-attempting skipped deliveries](https://support.upperinc.com/docs/crew/mobile-driver-app/best-practices-for-re-attempting-skipped-deliveries), [Elogii: delivery attempt](https://elogii.com/blog/delivery-attempt), [Quiqup: failed attempts](https://support.quiqup.com/support/solutions/articles/154000235847-next-day-same-day-orders), [Cleverence: delivery exceptions](https://www.cleverence.com/amp/articles/3pl-business/managing-delivery-exceptions-failed-deliveries-re-deliveries-3846/)
- [Racklify: failed versus attempted delivery](https://racklify.com/encyclopedia/failed-delivery-versus-attempted-delivery-carrier-policies-and-documentation/), [Upper: delivery-not-received disputes](https://www.upperinc.com/blog/delivery-not-received-disputes/)
- [Shipa: last-mile challenges in the Middle East](https://shipa.com/blog/cracking-last-mile-delivery-challenges-in-the-middle-east/), [HERE: delivering without an address (Aramex)](https://www.here.com/learn/blog/aramex-how-do-you-deliver-packages-without-an-address)
- [Racklify: delivery refusal management](https://racklify.com/encyclopedia/what-is-delivery-refusal-management-operational-definition-and-key-steps/), [EasySell: why COD customers refuse](https://easysellapp.com/sr-eu/blogs/wiki/cod-customers-refuse-delivery-how-to-stop-it)
- Earlier list with its own sources: `recurring_outcomes_research.md`.

## Second search (another chatbot), added 2026-11-10

The owner ran the prompt at the end of this file in another chatbot and pasted the answer. Only ideas that are new to the tables
above are listed here; the rest repeated them. Numbering continues from each table.

**How far to trust it.** The pasted answer carried source names but no links, so nothing below has been opened and checked.
About a third of its items, and nearly all of its Lebanon detail, are marked "no source" by the chatbot itself. Some named
sources look unrelated to the claim (a shop's shipping policy cited for a courier's status names, a pet hospital's terms cited
for wallet payment). Treat [C] as "a vendor page probably says something like this" and [C*] as a plausible guess. The Lebanon
items are things the owner can judge from his own knowledge better than any source here.

### New candidate facts

| # | Fact to find out | Who would know | From |
|---|---|---|---|
| G17 | If the record says the customer asked for another day: did the customer ask, or did the driver choose it? | driver, merchant | C |
| G18 | Did the merchant or the customer cancel or change the order directly with each other while it was out? | merchant | C |
| N12 | Was the customer told the delivery was coming that day? | merchant | C |
| N13 | Does the customer's phone silence or mark the driver's number as spam? | merchant | C* |
| N14 | Was the customer somewhere with no signal (so only a message would reach them)? | merchant | C* |
| P11 | Does the printed label show the same number as the driver's list (a digit cut off or a prefix missing)? | driver | C |
| P12 | Did the driver dial it exactly as written (prefix, digit order)? | driver | C* |
| P13 | Did the person who answered know the customer (family, colleague)? | driver | C* |
| P14 | Is the customer's number a foreign one that the driver's line cannot call? | merchant, tool | C* |
| R15 | Did the parcel look damaged, wet or opened when it was shown? | driver | C |
| R16 | Was the customer surprised by a charge they did not expect (delivery fee, surcharge)? | merchant, driver | C |
| R17 | Did the customer want only part of the order? | driver, merchant | C* |
| R18 | Would the customer accept if the merchant spoke to them and cleared it up? | merchant | C |
| R19 | Which currency does the list show, and which did the customer offer? | driver | C |
| R20 | If the amount was converted at the door: which rate did each side use? | driver, merchant | C* |
| R21 | Did the driver turn down the customer's banknotes (old, torn or stamped dollars)? | driver | C* |
| R22 | Did the driver have change for the note the customer had? | driver | C* |
| R23 | Had the customer no cash at all, or only not the exact amount? When do they expect to have it? | driver, merchant | C |
| R24 | Could the customer pay another way (a money-transfer wallet)? Does the company accept that? | merchant, company rule | C |
| R25 | If the customer wanted to open it first: does the merchant allow that? Was the parcel sealed? What made the customer want to check? | merchant, driver | C, C* |
| A11 | Is there another town or area with the same or a similar name, and which one did the driver go to? | driver, merchant | C* |
| A12 | Is there a doorman (natour) or a shop at the building who can guide the driver? | merchant | C* |
| A13 | Does the landmark in the address still exist under that name? | merchant, driver | C* |
| A14 | Could the driver's vehicle reach the place (road closed, unpaved, snow)? | driver | C |
| A15 | Has the customer moved, or are they at another address now? Is that one in the same area? For how long? | merchant | C |
| H9 | Is the address a home or a workplace, and was it closed at that hour? | driver, merchant | C |
| H10 | Was there electricity for the bell or intercom at that time? (extends H7) | merchant | C* |
| H11 | Was someone there who could not accept it (no cash, not allowed to)? | driver, merchant | C |
| H12 | Is there someone the customer names who could receive it (doorman, neighbour, shop downstairs), and how would they pay? | merchant | C* |

### Ways forward and what each needs (from the second search)

Useful for the "is this way forward possible" step. What the company allows is unknown for every row (T009).

| Way forward | What must be true first | From |
|---|---|---|
| Deliver again on the same outing | driver still in or coming back through the area; the customer reachable and able to receive; cash ready | C |
| Deliver another day | the customer has said when they can receive; the parcel may be held that long | C |
| Deliver to another address | inside the same driver's or branch's area; the merchant confirms the change; any extra fee settled | C |
| Another person receives | the customer names the person; payment arranged with them | C* |
| Customer collects from a branch | the company offers it; the parcel is held there for a set time | C |
| Change of amount | the merchant approves the new amount; the driver's list is updated | C |
| Return to the merchant | attempts used up, a firm refusal, or the customer unreachable after the merchant tried | C |

### Courier status names, as reported and not checked

Aramex problem codes SH005 (incomplete address), SH006 (consignee not available), SH014 (refused); Bosta "delivery attempt
failed" with numbered error codes; Wakilni "failed delivery attempt" and "consignee rescheduled"; SMSA "delivery attempted";
Naqel "consignee not available / held at facility"; Delhivery "customer not available" and "cash not ready"; Shiprocket
"NDR raised"; iThink "customer not available at the time of delivery", "open delivery request by customer", "payment mode or
amount dispute"; Ninja Van "customer unavailable" and "customer reject/cancel"; DHL, FedEx and UPS "recipient not home /
business closed". The code numbers could be invented; do not rely on one before opening the courier's own page. The chatbot
reports that Lebanese couriers publish plain status words, not code lists. Talabetak's own reasons are still a T009 question.

Reasons it added to "other reasons" above: currency or banknote dispute; customer wants only part of the order; customer moved
during transit; merchant recalled the order; customer asked to collect from a branch.

### What in the second search conflicts with the owner's rules, or cannot be used

- **Made-up pretexts.** To ask a driver about an attempt without accusing, it suggests lines such as "we are seeing network dead
  spots in that area today" or "so I can guide you to the entrance". WASEL would be stating things it does not know and offering
  help it cannot give. The usable part is the neutral, concrete question underneath: which landmark did you reach, which number
  did you dial, was the doorman at the gate.
- **Signs of a false attempt** (status changed minutes after the last stop, a batch of failures at the end of the shift, no
  outgoing call on the driver's phone) need timestamps, positions or call logs. WASEL has none and may not voice doubt.
- **Agreeing a date or a return time with the customer.** A limit the customer gives is passed on; the manager arranges.
- **Instructing people** (tell the driver to get change at a shop, to wait while the merchant approves opening the box, to accept
  a wallet payment). WASEL does not instruct, and none of these is a known Talabetak practice.
- **Numbers with no source:** two or three attempts before return, parcels held three to five days, branch pickup within 48 to 72
  hours, return fee of 50 or 100 percent, a fixed exchange rate printed on the list. All are T009 questions.

## Prompt for another chatbot

Paste this as it is. It asks for more ideas in the same shape, so the results can be merged into the tables above.

```text
I am building a checklist for a delivery company's support agent in Lebanon. The company delivers cash-on-delivery parcels for
online merchants. When a driver asks to cancel an order and gives a reason, and the merchant refuses the cancellation, the agent
has to find out what really happened before a branch manager decides. The agent can only message the merchant and the driver. It
cannot contact the customer (the merchant can), cannot see GPS or call logs, and must not accuse anyone.

Search the web widely and collect, for each failed-delivery reason below, every fact a good dispatcher would want to know before
deciding what to do. I want the longest useful list you can build, not a summary.

Reasons to cover:
1. No answer / customer unreachable
2. Wrong number
3. Customer refused
4. Address not found
5. Customer not at address / nobody opened
6. Any other failed-delivery or return reason you find that couriers actually use (list each one)

For each reason, give a table with these columns:
- Fact to find out (one specific thing, phrased as a fact, not as advice)
- Who would know it (driver, merchant, customer through the merchant, company record)
- Why it matters (what it changes about the next step)
- Source (a link)

Also give:
- A list of real reason codes or status names that couriers use for failed deliveries, with the courier's name and a link. I am
  most interested in couriers in Lebanon and the Middle East and North Africa (for example Aramex, Wakilni, Toters, Bosta, Mylerz,
  SMSA, Naqel, J&T, Fetchr), then India and Southeast Asia (Delhivery, Shiprocket, Ninja Van, J&T), then anywhere else.
- For each reason, the ways the problem is usually solved (deliver again the same day, another day, another address, another
  person receives, pickup from a branch, change of price or payment, return to merchant), and what must be true for each.
- Signs that a recorded reason is wrong or that the attempt did not really happen, and what a dispatcher asks to find out, without
  accusing the driver.
- Cash-on-delivery problems specific to Lebanon or similar markets: two currencies, no change, price disputes at the door, the
  customer wanting to open the parcel first, refusal fees.
- Address problems where there are no street addresses or postal codes: what extra details dispatchers ask for (landmark,
  building name, floor, map pin).

Rules for your answer:
- Use courier help pages, driver or dispatcher manuals, courier API documentation, logistics operations guides and forum posts by
  drivers or dispatchers. Arabic and French sources are welcome; translate what you use.
- Give a link for every item. If something is your own reasoning and not from a source, mark it "no source".
- Do not merge similar items too early: I would rather have near-duplicates than lose a detail.
- Say plainly where you found little or nothing.
```

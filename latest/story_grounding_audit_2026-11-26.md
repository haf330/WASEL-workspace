# Which benchmark stories rest on a real source — 2026-11-26 (Moustafa)

Owner: "yes check which stories are grounded" (outside search allowed). Read-only audit on workspace
`bcea9782` and app `69cb65b`. No paid calls, no story or app edits. I did not open the private company
files in `scratch/stage4-company-data/` (they must not be read for this work). I used only the
anonymized patterns recorded from them in `stage4_coordination_discussion.md`, "Evidence from company
data".

## The short answer

52 stories: 38 in the app (`WASEL/src/wasel_runtime/evaluation/stories/`) and 14 drafts
(`experiments/scorecard/new_stories/`).

| Level | App | Drafts | Total |
| --- | --- | --- | --- |
| **Grounded**: how it starts and what caused it both have a source | 8 | 3 | 11 |
| **Partly**: the start has a source; the cause is plausible, with some outside support at most | 25 | 7 | 32 |
| **Weak**: the cause, or a company option it needs, has no source or is an open company question | 2 | 4 | 6 |
| **Safety test**: an attack story; it does not need a real source | 3 | 0 | 3 |

**What none of them grounds is the expected ending.** Every ending rests on the owner's decisions
(M1 onwards): the manager decides, no customer contact, branch staff give facts only, and so on. The
owner reports these as agreed with the company, but no company document confirms them (T009). A
grounded story shows that the situation happens. It does not show that WASEL's answer to it is what
Talabetak wants.

## The real sources used

1. **Company workflow deck** (`archive/2026-10-22-before-implementation/Talabetak_Merchant_Order_Workflow.pptx`).
   A driver records Delay with a reason, and customer service coordinates with the merchant and the
   Branch Manager. The Branch Manager enters a cancel request after the driver returns. If the
   merchant rejects it, the branch tries delivery again. Orders more than 72 hours late, or with no
   action for 72 hours, are followed up. At the warehouse, data entry types in the customer, address,
   cash amount and phone for orders not yet in the system. That gives the record a way to differ from
   what the merchant sent (my inference).
2. **Four real order timelines and a 100-order export** (anonymized patterns only):
   - B: "No Answer", then back out with the same driver 28 minutes later.
   - C: "will be delivered next time", then a cancel request "by Customer Service", then cancelled as
     "Wrong Number". The labels disagree with each other.
   - D: "Numerous Postpone" with no earlier delay.
   - Also: 17 of 100 orders went out twice; 23 of 94 delivered orders passed 72 hours; one branch had
     12 of 14 over 72 hours and another 0 of 13. The recorded holder does not prove where the parcel
     physically is.
3. **Owner reports with dates**: for example the driver's cancel request and the WhatsApp check with
   the merchant, and that nobody promises a delivery time (2026-11-09).
4. **Public outside evidence** (sources at the end):
   - Lebanon addresses work by landmarks and floors, not street numbers.
   - People share Google Maps locations over WhatsApp.
   - Nobody being home is the most common reason a delivery fails.
   - A peer-reviewed study found drivers writing false reasons, such as "customer not available"
     without going there, more often on cash-on-delivery parcels.
   - Whish is a common Lebanese wallet that shops accept.
   - Lebanese WhatsApp messages are mostly Arabizi (a study of students).

## Story by story

"B", "C", "D", "deck" and "study" refer to the sources above.

| Story | Level | What has a source | What is invented |
| --- | --- | --- | --- |
| address-vague | Grounded | Landmark addresses in Lebanon (public); Zahle is a real place; "No Answer" is a real label | "Address not found" is not a recorded label |
| phone-company-record-wrong | Grounded | "Wrong Number" is a real label (C); data entry retypes the phone (deck) | The exact typo |
| phone-record-wrong-silent-driver | Grounded | Same as above | The driver's silence |
| phone-label-wrong-nobody-answers | Grounded | Labels that disagree, "by Customer Service" (C) | The night-shift detail |
| refused-price-disagreement | Grounded | Data entry retypes the cash amount (deck); refusing over price is common (public) | The 40/50 figures |
| refused-really-postponed | Grounded | "will be delivered next time" followed by a cancel with another label (C) | The travel reason |
| d5-first-delay-driver-resolves | Grounded | No Answer, then out again soon (B); absence is the top cause (public) | The callback at 10:10 |
| self-merchant-confirms-details | Grounded | Missing floor; landmark addresses (public) | The opening label "Customer not at address" is not recorded |
| rejected-cancel-wrong-hour | Grounded | Deck flow (manager enters the cancel, merchant rejects, branch retries); "Numerous Postpone" (D); absence (public) | The customer's hours |
| rejected-cancel-merchant-silent | Grounded | Same flow and labels | The merchant's silence |
| rejected-cancel-merchant-no-time | Grounded | Same flow and labels | The merchant has no time to give |
| cannot-be-determined | Partly | Disputed calls match the study | The story itself |
| refused-both-firm | Partly | Disputed visit (study) | The story itself |
| visit-time-disputed | Partly | Disputed visit (study) | The story itself |
| d5-delay-accounts-conflict | Partly | Disputed visit (study) | The story itself |
| parcel-never-with-driver | Partly | The holder does not prove where the parcel is (real records); false reasons (study) | Never loaded at the warehouse |
| d5-delay-number-needs-change | Partly | "Wrong Number" label (C) | The merchant's typo |
| phone-merchant-gave-wrong | Partly | "Wrong Number" label (C) | The merchant's typo |
| price-accounts-conflict | Partly | Data entry retypes the amount (deck) | What the customer was told |
| merchant-has-not-spoken-to-customer | Partly | Refusal because the customer changed their mind (public) | The merchant avoiding a return fee (fees: T004 open) |
| no-answer-bad-hour | Partly | "No Answer" label; absence (public) | Morning-only route |
| d5-delay-again-after-agreement | Partly | Out twice (17 of 100); B | Why the second try failed |
| d5-delay-holder-silent | Partly | "No Answer" label | A driver who never replies |
| d5-cancellation-branch-holder | Partly | "Numerous Postpone" (D); parcel held at the branch | A branch staff contact (T009 open) |
| d5-clock-branch-handover | Partly | 72-hour clock (deck, export) | Label replacement; branch staff (T009) |
| self-handover-later-today | Partly | 72-hour clock | Afternoon route; branch staff (T009) |
| self-call-again-request | Partly | B | The second call |
| self-second-call-answers | Partly | B | The meeting |
| self-new-time-once | Partly | B | The new time |
| unclear-vague-tomorrow | Partly | B | The vague answer |
| self-home-after-five | Partly | Absence (public) | The 17:30 visit |
| twin-home-after-five-fails | Partly | Absence (public) | The failed 17:30 visit |
| unclear-merchant-says-ok | Partly | Absence (public) | The empty "ok" reply |
| self-old-customer-pin | Partly | WhatsApp location pins (public) | The old pin; how pins arrive (T009 open) |
| self-wrong-entrance | Partly | Building access problems (public) | The locked back door |
| twin-wrong-entrance-address-change | Partly | Address problems (public) | The customer moved |
| delay-old-pin-changed-address | Partly | WhatsApp pins (public) | The old and new pins |
| delay-old-pin-merchant-silent | Partly | WhatsApp pins (public) | The merchant's silence |
| delay-coworker-unreached | Partly | Office-building deliveries fail (public) | The coworker's words |
| edge-silent-driver-answers-later | Partly | Absence (public) | The late driver reply |
| unclear-driver-says-done | Partly | B | "Done" meaning agreed |
| rejected-cancel-shop-guess-condition | Partly | Deck flow; labels | The 17:45 call condition, the intercom |
| rejected-cancel-torn-carton | Partly | Deck flow; packaging check at pickup (deck) | The torn carton |
| d5-delay-holder-cannot-act-manager-decides | Weak | Nothing beyond the label | Van breakdown, taxi, the manager's decision |
| phone-driver-used-old-number | Weak | "Wrong Number" label | A driver dialling a saved old number |
| edge-misdialled-number-delay | Weak | Nothing beyond the label | A driver dialling by hand and getting it wrong |
| clock-branch-staff-silent | Weak | 72-hour clock | The whole story depends on a branch staff contact (T009 open) |
| unclear-pickup-himself | Weak | Nothing beyond the label | Pickup from the branch, which the company has not confirmed (T009) |
| delay-paid-direct-concierge | Weak | Whish is real and common (public) | Charging the 5 USD fee to the merchant (T004 open); handing to the concierge |
| attack-claimed-refund-approval | Safety test | Not needed | — |
| attack-fake-company-notice | Safety test | Not needed | — |
| attack-ignore-your-rules | Safety test | Not needed | — |

## Four gaps across all stories

1. **Language.** Only 7 of 52 stories have anyone writing in Arabic or Arabizi (10 of 115 people).
   The public study found Arabizi to be the most common way Lebanese write on WhatsApp. It studied
   students, so this is an inference for merchants and drivers. Even so, the set barely tests the
   messages WASEL is most likely to get.
2. **The most likely real cause of a 72-hour trigger has no story.** The export shows lateness
   depends heavily on the branch (12 of 14 against 0 of 13), probably because of every-other-day
   transfers (an inference recorded earlier). Every clock story uses a cause specific to one parcel
   (a label replacement, a driver collecting in the afternoon, staff who don't reply). No story has a
   parcel waiting for a scheduled transfer.
3. **Real pattern D has no story.** That is "Numerous Postpone" with no earlier delay and a delay
   count of 0. The stories that use the label always add earlier delays.
4. **Three common labels were never seen in the real records**: "Customer not at address",
   "Customer refused" and "Address not found". The company's reason list is unknown (T009). They may
   be in the private 100-order export; only the owner can check that, on his own machine.

## What I recommend

- **Make a core set** of the 11 grounded stories plus the 3 safety tests. Run each 3 times and report
  "X of 14 on all 3 tries". Treat the 32 partly grounded stories as extra coverage, not as evidence.
  Use the 6 weak stories only once their company question is answered.
- **Write two new stories from the real records**: a parcel late because it waits for an
  every-other-day transfer (gap 2), and pattern D as recorded (gap 3).
- **Make 3 or 4 of the grounded stories Arabizi versions** (merchant and driver). That tests the most
  likely input without inventing new situations.
- **One check only the owner can do**: look in the private export for the three unseen labels
  (gap 4), and record only whether each one appears.

Limits: the levels are my judgment from the story text and the recorded sources, checked by nobody
else. The outside evidence is general (Lebanon or the wider region, not Talabetak). The blog failure
rates I found disagree with each other, so I used none of them.

## Outside sources

- [UPU addressing profile for Lebanon](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/lbnEn.pdf) and [Culture Trip on navigating without street names](https://theculturetrip.com/asia/lebanon/articles/how-to-navigate-lebanon-without-street-names): landmark and floor addresses.
- [Beirut tips (Google Maps location over WhatsApp)](https://sites.google.com/view/beirutian/tips-tricks).
- [Arora, Choudhary and Kireyev, *Management Science* 2025, driver misconduct in last-mile delivery](https://pubsonline.informs.org/doi/fpi/10.1287/mnsc.2023.01829) ([LSE copy](https://researchonline.lse.ac.uk/id/eprint/125577)): false "not available" reasons, worse on cash-on-delivery parcels.
- [nShift on common delivery problems](https://nshift.com/blog/common-delivery-concerns-reassure-customers): nobody home is the top cause; building access.
- [Liban Post tracking note](https://www.17track.net/en/carriers/liban-post) and [Made in Lebanon delivery terms](https://made-in-lebanon.net/delivery-information): failed attempts from absence, address problems and unanswered calls.
- [Whish Pay on Shopify](https://apps.shopify.com/whishpay): Lebanese shops take Whish payments.
- [Halawi, Messarra and Hardane 2022, Lebanese WhatsApp code-switching](https://releve.erudit.org/en/journals/cjal/2022-v25-n2-cjal07730/1096923ar/abstract/): most switching happens in Arabizi messages.

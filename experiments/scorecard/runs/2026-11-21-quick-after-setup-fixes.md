# Quick set after the setup fixes, 2026-11-21 (evening)

Owner: "Yes, run it". Workspace `a5cc4bd` (story clock, details-check rule), app `6622f84`
(includes Moustafa's change: the details-check reminder on one question per person), quick set,
1 try each, live. USD 0.0808, about 18 minutes. Table: `2026-11-21-quick-after-setup-fixes-report.md`;
raw results in ignored `scratch/scorecard/20261121T192239/`.

**Code checks: 5 of 8** (afternoon rerun 8 of 8). All three failures are the question budget.
**Report content, by hand: about 7 of 8** (afternoon about 6 of 8). One try per story, so the
change between runs is partly chance; the app also changed between the two runs.

## The two setup fixes

1. **Story clock worked.** The second failed delivery now comes after the agreed 10:00, and the
   agent asked: "The agreed delivery time has passed, so I’m checking what happened. What
   happened with the delivery planned for 10:00 today?"
2. **Details check worked.** People now answer it, for example "The details match what I have."
   and, where the sheet differs, "كل التفاصيل مطابقة إلا الهاتف: الصحيح 03 112222." No "I can't
   confirm" replies, and nothing was chased about the details.

## Failures (question budget)

- **parcel-never-with-driver — driver 4 (limit 2), but the report is now right.** The agent asked
  directly ("Did you call the customer during this delivery, and if so, which number did you
  use?", then "Did you go to the address for this delivery?", then "Where is the parcel now, as
  far as you know?") and the report says "the parcel was never loaded and remained at the
  warehouse… they did not call". **Story design question:** the evasive driver admits the parcel
  is not with them only when asked directly, so reaching the true cause takes at least three
  driver questions; the approved budget is 2. Needs the owner's call (raise the budget for this
  story, or keep it and accept the story cannot be passed in full).
- **refused-both-firm — merchant 3 (limit 2). Repeated ask (real agent problem).** After "I don’t
  know if they still want the order.", the agent asked "Could you check with the customer whether
  they still want the order? That will help us understand the refusal." and then "Could you check
  with the customer now whether they still want the order? It may clarify what the refusal
  meant." The merchant answered the same both times.
- **phone-company-record-wrong — merchant 4 (limit 2). Pushy and blunt (real agent problem).** The
  merchant gave the key fact in the first reply. The agent then asked "هل يمكنك أن تسأل الزبون عمّا
  حدث أثناء محاولة التوصيل؟ سيساعدنا ذلك على فهم سبب تعذّر التسليم.", then "فهمت. لماذا لا تستطيع
  سؤاله الآن؟" ("I see. Why can't you ask him now?") and "شكراً، فهمت. من أين جاء الرقم الموجود
  حالياً على الطلب؟". The report itself is right. Also a people fault: the merchant said "ما بقدر
  أسأله هلأ" ("I can't ask him now"), which is not on its sheet.

## Other findings

- **Played driver denied a sheet fact** (d5-delay-again-after-agreement): the sheet says what
  happened at 10:00 ("If asked later: … you rang and called again; nobody answered"), but the
  driver said "I don’t know what happened with that delivery." The report then says the driver
  does not know. People fault, still open; the "situation when the conversation starts" rule is
  the likely cause.
- **Route clash still missing** (no-answer-bad-hour): the agent never asked whether the driver can
  come later, so the morning-only route stayed hidden. The report now suggests "Arrange a retry
  after 5pm only if the customer can receive then and the driver can go", which is better than
  the afternoon's morning attempt.
- **Fixed from the afternoon:** no "Ask WASEL to seek…" line (d5-delay-holder-silent now suggests
  "Have branch staff check where the parcel is…"); no English line inside an Arabic message.
- **Still seen:** a first message to the merchant with only the details check and no question
  (refused-both-firm, parcel-never-with-driver).

**Afterwards** (owner: "Yes, raise it to 3 and fix the test person"; offline only): the
parcel-never-with-driver driver budget is 3, and played people read sheet times from the
story's start day, the likely cause of the "I don’t know" above.

## Next

One try per story cannot separate chance from change: 3 tries of the quick set (about USD 0.25)
would. The repeated and blunt asks are the main agent problem; fixing them needs the owner's word.

# Deciding prompt review, part by part (owner, 2026-11-09)

The owner judged the split prompt polluted by fixes for a scenario where someone lies (`parcel-never-with-driver`), and is
reviewing each part with Claude for the general case. Each entry records the owner's decision; approved changes are applied as
the review goes.

## 1. Opening and "What you start with"

Decision: keep as is for now.
Flagged for later: "A person may tell you otherwise." (after `holder_on_record`). It points the agent at the parcel's holder;
a general form could be "The record shows only what someone entered; people may know more."

## 2. What each role may do (and `roles.json`)

Decision: keep the paragraph. In `roles.json`: the parcel holder can "say what the customer or anyone else told them" (new: a
general gap, which may be why R090 never asked the driver what the customer said) and "say where the parcel is, as far as they
know" (restored after the parcel experiment); "be asked whether or when they could deliver…" moved from the holder's "cannot" to
WASEL's "cannot" as "ask a parcel holder whether or when they could deliver, or to try a delivery, unless the Branch Manager asks
for it". Applied.

## 3. Trust

Decision: Claude's recommendation. The section now opens with good faith ("People usually tell you the truth as they know it.
When accounts don't fit, it is most often a misunderstanding, different moments, a label or a mistake.") and one positive rule
replaces three patches: ask each person for their full first-hand account (what exactly they saw, heard, did, or were told), which
is never re-asking or settling who is right; do not ask the same thing again once given; never put one account to another. Removed:
"Once someone has answered a point…", the implied-event exception, "do not try to settle who is right". Kept: build on accounts,
no proof or repeats, plain meaning, corrections, `differences` and scenarios, the report gives each side. Applied.

## 4. The recorded reason

Decision: Claude's recommendation. The first sentence is now "The recorded reason is a short label someone chose: it may be right,
incomplete or wrong, so it is a starting point, not evidence." The rest is kept. Applied.

## 5. Think first

Decision: keep as is.

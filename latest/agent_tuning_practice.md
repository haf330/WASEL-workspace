# How others tune agents without overfitting (research, 2026-11-29)

Owner, after the second smoke play: "this is us starting to loop back into the previous method
we did before, overfitting to the stories. instead of starting to do this let's see what people
usually do in similar cases so we do not fall in the same trap again". **Decided 2026-11-29:**
the story split (owner: "Approve it"; recorded in `benchmark_dataset.md`). The rest is still a
proposal. Sources are vendor guides, practitioner write-ups and recent preprints, not settled
standards.

## What people do

1. **Keep stories the agent is never tuned on.** Split the stories: one set you play, read and
   fix against, and a held-out set used only to judge whether a fix works. Once you have fixed
   things by reading a held-out story, it no longer counts as held out. Small sets hide
   overfitting.
2. **Look at many failures before fixing any.** Error analysis: play several different stories,
   write a free note on each failure, then group the notes and count them. Fix the groups that
   repeat, not the one failure you saw last. Most of the time goes into this reading.
3. **Write principles and a few examples, not edge cases.** Anthropic advises against a laundry
   list of edge-case rules in the prompt: be specific enough to steer, general enough to leave
   judgment. Use a few varied examples, and start from a minimal prompt.
4. **Decide when to ask by the worth of the answer.** Research on over-asking agents: ask only
   when the answer could change what happens next, and weigh that against the person's time.
   Frontier models tend to over-ask.
5. **Hand over on clear triggers.** Support teams hand over for two reasons: the case needs
   authority the agent lacks, or it needs knowledge the agent lacks. They also hand over when
   time or attempts run out. OpenAI's agent guide gives the same two: too many failed attempts,
   and high-risk actions.

## Where WASEL departs from this

- Every story is a tuning story; none is held out. The ~190 rules came from fixing one play at a
  time.
- The charter's worked example "Knowing when to report" is nearly the `no-answer-bad-hour`
  story, so that story cannot test it.
- The second smoke play's failure (kept asking after the driver said they cannot) is an
  ask-versus-hand-over decision. The agent has no way to weigh an answer's worth, and code has
  no "no progress" trigger.

## Proposal (for the owner)

- Split the scorecard stories into a tuning set and a held-out set. The held-out set is played
  only to judge, and nobody reads it to write fixes. The worked examples must not come from it.
- Play several different tuning stories once each before changing anything. Note each failure,
  group the notes, and fix only groups seen in more than one story.
- Make the two general decisions structural instead of adding prompt rules:
  - each question states what the agent would do differently with each answer (a
    `send_message` field), so a question that changes nothing is visible;
  - code notices when a person's last answers added no new fact, and asks the agent to report
    or hand over (a no-progress trigger, like support teams' time and attempt limits).

## Sources

- [Anthropic: Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [OpenAI: A practical guide to building agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- [Hamel Husain: Why error analysis matters, and how](https://hamel.dev/blog/posts/evals-faq/why-is-error-analysis-so-important-in-llm-evals-and-how-is-it-performed.html)
- [The Eval Trap: your benchmark is part of your product](https://pub.towardsai.net/the-eval-trap-your-benchmark-is-part-of-your-product-938fd0fb286c)
- [Overfitting in RAG evaluation](https://towardsdatascience.com/water-cooler-small-talk-ep-11-overfitting-in-rag-evaluation/)
- [Value of information for human-agent communication (arXiv 2601.06407)](https://arxiv.org/abs/2601.06407)
- [Structured uncertainty guided clarification (arXiv 2511.08798)](https://arxiv.org/html/2511.08798v1)
- [When clarification helps (arXiv 2605.07937)](https://arxiv.org/html/2605.07937)
- [Zendesk: ticket escalation process](https://www.zendesk.com/blog/art-ticket-escalation-process/)
- [TechTarget: customer service tiers and escalation paths](https://www.techtarget.com/enterprise-software/tip/Customer-service-tiers-and-escalation-paths-explained)

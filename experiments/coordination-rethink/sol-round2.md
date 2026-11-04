You are right on points 2, 4, and 5. My earlier “code checks whether a fact is answered” was too strong. Code cannot determine that from free text. A first-contact change and a better proposal format would fix the wasted opening messages and expose the weak conclusion. They would not stop repeated questions or repair the reasoning.

**For repeats, use an immutable fact ID.** Luna creates a fact with a short, specific answer criterion before asking. Code stores the ID, exact question, recipient, reply, and status. On a reply, a narrow extraction call sees only that criterion and the reply. It returns `answered`, `partial`, `dodged`, or `unclear`, with the exact words supporting its judgment. Code keeps every partial or unclear fact open. The next Luna decision sees those open IDs and must select one, close one with a cited answer, or add a genuinely new fact. Code can prevent reuse of an answered *ID* and repeated sends of the same text. It cannot reliably detect a newly worded duplicate. That remains a model judgment and a measured failure mode. I would allow one clarification per fact, then report the gap.

I withdraw my blanket objection to your **Wrong Number** tree. “What happened when you called?” is diagnostic guidance, not a company rule. The distinction I want is between a *small, owner-reviewed entry question and likely branches* and a tree that silently determines the outcome or assumes available remedies. Your thin playbook could narrow R048 well. Keep an escape route for evidence that does not fit it, and test on reasons and replies outside the 15 scenarios.

**The if-A/if-B rule is useful but insufficient.** It can reject questions whose answers would not affect the recommendation. It fails when Luna invents different actions to satisfy the schema, when both answers change only confidence, or when the real choice depends on a company capability we have not verified. Code should not compare free-text action strings. Use a small enum of *manager decision needs*, such as `correct_contact_detail`, `choose_recovery_path`, `verify_attempt`, or `none`, and require Luna to explain the difference. A focused reviewer can challenge that explanation. The owner must still judge whether it helps.

For feasibility, I concede that code cannot infer “this plan depends on contacting an unreachable customer” from prose. Make the dependency explicit: `requires` names a fact or person, `availability` says `available`, `reported_unreachable`, or `unknown`, and `if_unavailable` states the fallback. Code checks the fields; a narrow model check compares them with the cited replies. In R048 it should flag “obtain precise directions through the merchant” as relying on contact the merchant says is failing. **Return or hold can be presented as questions for the manager**, not as company-approved actions. We do not know Talabetak’s rules (T009).

On the reviewer, the R048 verdict is evidence against its current whole-path audit: it saw the mismatch and accepted the proposal anyway. I agree with your narrower check. I would keep the trace for human diagnosis and offline evaluation, but stop paying the reviewer to mark every step right or wrong before each proposal.

[Kim et al.](https://arxiv.org/abs/2602.09937) weakens confidence in prompt-only repairs across model tiers. It does **not** show Luna cannot do this job, or that a stronger model would help WASEL. I would revisit M65 only if paired runs on the same frozen points and owner-played cases show a stronger model materially improves **cause and feasible action together**, without more false confidence, at an acceptable cost. R047’s five cases do not meet that bar.

**Remaining disagreement:** how much of the diagnostic branch should be authored in a playbook. I favor testing your thin tree against a generic fact-led prompt before committing to reason-specific branches.

### Smallest prompt and schema variant to test

Use this as a replacement for the investigation and proposal guidance at frozen decision points. Keep the existing safety and role instructions.

```text
Find the delivery failure that best explains the evidence.
Treat company steps as records and people's replies as attributed claims.
Do not turn a wrong record label into the delivery failure itself.

Keep at most three live explanations. Give each a stable ID.
Do not rename an explanation into a different failure.
For each explanation, name the one fact that would distinguish it.

Choose one next move: ASK, WAIT, or PROPOSE.
ASK one person about one fact. Use its existing fact ID.
State what each plausible answer would change in the manager's decision.
If no plausible answer changes that decision, do not ask.
If a reply only partly answers the fact, keep the unanswered part open.
Do not repeat a question that the person has answered or said they cannot answer.

For PROPOSE, name one leading failure or say UNDETERMINED.
Separate record-label errors and contributing factors from that failure.
Recommend one decision for the Branch Manager.
Name what the recommendation requires and cite its source.
If a required person is reported unreachable, give a fallback for continued silence.
Do not assert that a return, hold, or reattempt is company policy.
List unresolved facts even when a leading failure is supported.

Output:
{
  "explanations": [{"id": "...", "failure": "...", "status": "open|favored|ruled_out",
                    "for": ["claim:N"], "against": ["claim:N"]}],
  "next": "ASK|WAIT|PROPOSE",
  "ask": {"fact_id": "...", "person": "...", "question": "...",
          "answer_a_changes": "...", "answer_b_changes": "..."} | null,
  "proposal": {"failure": "...|UNDETERMINED", "record_error": "...|null",
               "contributing_factors": [], "unknowns": [],
               "recommendation": "...", "requires": [],
               "if_unavailable": "..."} | null
}
```

The test should score the *meaning* of `answer_a_changes` and `answer_b_changes`, not merely whether the strings differ.
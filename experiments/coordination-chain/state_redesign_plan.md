# State redesign: judged plan

Status: approved by the owner and built in the split copy on 2026-11-08, one live replay to follow. Deviations: one live run, not repeated runs (owner rule).

2026-11-08. Owner asked Claude (Planner A) and GPT-6.1 Sol (Planner B, through the Codex CLI bundled with the ChatGPT app) to each plan a redesign of the split agent's person states, critique each other with evidence from R083/R084, and reply once; GPT-6 Astra then judged and merged. Everything below the line is Astra's verdict as written. It is a proposal awaiting the owner's approval. Note: its test section suggests repeated runs, which conflicts with the owner rule of one live run per scenario unless the owner asks. The full debate (brief, both plans, critiques, replies) is in ignored `scratch/coordination-play/state-debate/`.

---

## 1. Summary for the owner

**Use B’s revised plan as the base, with A’s chronological stories and paired account differences.** Both planners improved their positions substantially.

Keep four person fields: identity, story, wanted outcome, and reported availability. Keep factual questions in one shared list. Route them by access to information. Exclude the manager from factual-question contacts under this test’s draft limits.

Show existing record steps beside the stories. Do not add another maintained record summary yet. Keep plain-text wants. Tie private scenarios to material differences.

For R084, ask the holder what happened to the parcel after the reported attempt. Do not assume it reached the warehouse.

Neither plan has demonstrated better Luna performance. Approve a tested redesign, not a proven fix.

## 2. Verdict

Scores are judgments of the **final positions**, not measured results.

**A: 8/10.** Strong on chronological stories, neutral comparisons, and removing the manager routing escape. A also accepts important corrections. Its remaining weaknesses are duplicated record summaries, a preference for story-owner routing, and an outcome enum without evidence that it improves decisions.

**B: 8.5/10. Winner, narrowly.** Its final position better separates accounts, factual questions, conditions, and arrangements. It preserves general routing and reduces attribution overhead. Its weaknesses are extra question references and reliance on prompt instructions whose effect on Luna remains untested.

| Disputed point | Decision and evidence |
|---|---|
| **Routing of gaps** | **Merged win: A on excluding the manager; B on access-based routing.** R084 explicitly assigns location to the manager and reports. The draft says the manager cannot know case facts beyond WASEL’s report. But story ownership does not establish exclusive knowledge. Both final positions allow other permitted contacts. Shared questions also cover missing wishes or availability, which need not be breaks in a story. |
| **Record story** | **B wins the default; A earns a test variant.** R084 already contained record information but missed the useful question. That supports improving comparison, not proof that another generated summary will help. Show existing timed steps beside stories. An absent return entry does not establish a physical return or a record error. |
| **Wants enum versus text** | **B wins provisionally.** “Requested cancellation” is poorly shaped but still conveys the desired outcome. R084 does not prove an enum would improve action selection. A’s revised enum avoids merging cancellation and return, but adds categories and a note. Plain text better preserves conditional or unusual wishes. |
| **Scenarios tied to differences** | **A wins the explicit connection; B wins the restraint.** The brief reports that claim-flipping helped earlier scenarios stay distinct. It does not show that explaining every difference guarantees distinct scenarios. Require scenarios to address material differences, with assumptions marked as private hypotheses. Missing events may remain open. |
| **Attribution** | **B’s final compromise wins.** A correctly identifies structural overhead. But attribution can be ambiguous beyond customer statements: R084 mixes records and reports about others. Use attributed text, without a source object on every sentence. Lower attention cost remains unproven. |
| **Ways-forward fields** | **Merged win.** A’s revised `has`/`needs` distinction is clear. B correctly preserves known unmet conditions and supplies IDs for shared factual questions. The current prompt directly requires conditions; A’s R082 example is only a claim in its rebuttal, not an included trace. |
| **Report shape** | **Tie after revision.** Both end with compact person lines and paired differences. R084 directly demonstrates missing customer wishes, repeated history, double attribution, and voiced doubt. Remove repeated narrative sections and place arrangements in one suggested next move. |

## 3. The merged plan

### Schema

These are proposed limits, not proven optimal sizes. `Text` means a short string. Empty collections default to `[]`.

| Record | Fields, types, and definitions |
|---|---|
| `PersonRef` | `role: merchant \| parcel_holder \| customer`; identifies the person’s role. `holder_step: int \| null`; distinguishes recorded holders. |
| `PersonState` | `who: PersonRef`; whose state this is. `story: Text≤400`; relevant events in known time order, with attribution. `wants: Text≤160 \| null`; desired outcome, including any qualification. `available: Text≤160 \| null`; reported present ability, limit, or time. |
| `AccountSide` | `source: PersonRef \| "record"`; supplier of the account. `text: Text≤200`; relevant account, retaining further attribution. |
| `Difference` | `sides: tuple[AccountSide, AccountSide]`; two accounts that materially differ. |
| `OpenQuestion` | `id: str`; unique within this step. `question: Text≤240`; unanswered useful factual question. `ask: ContactRef \| null`; permitted person with access, or no identified contact. `why: Text≤160`; what answering could change. |
| `ContactRef` | Same identity fields as `PersonRef`, but role is only `merchant \| parcel_holder`. |
| `ParcelState` | `where: Text≤200 \| null`; reported location with qualifications, without source wording. `source: PersonRef \| "record" \| null`; supplier of that location. |
| `WayForward` | `outcome: Text≤200`; possible ending. `has: list[Text]`; relevant met conditions. `needs: list[Text]`; established unmet conditions or practical prerequisites. `missing: list[str]`; references to factual-question IDs. `blocked_by: Text \| null`; specific opposition or obstacle not already covered. `act: "branch_manager"`; decision and arrangement owner under these draft limits. |

`DecideStep` uses `states`, `differences`, `open_questions`, `parcel`, and `ways_forward`. Keep existing scenarios, chain, and action fields. Generate IDs afresh each step and validate references. Display existing record steps directly; add no maintained `record_story`.

### Exact deciding-prompt wording

Replace the person-state, parcel, ways-forward, and overlapping gap-selection instructions with this block. Retain existing trust, waiting, stage, confirmation, and action rules.

> **People.** Keep one state per relevant person, excluding the Branch Manager. Distinguish holders by `holder_step`. Write the relevant story in known time order. Preserve facts that affect the order; a correction replaces only what it changes. Attribute reports from other people or the record explicitly. Customer statements must retain “through the merchant.” Do not invent motives, events, or causal links.
>
> `wants` states the desired outcome, not a completed action. A request can establish that outcome, but not agreement to another outcome. `available` states only reported present ability, limits, or times. Past actions and role permissions do not establish present availability. Use null when absent. Do not repeat confirmations or reply status already held by code.
>
> **Compare accounts.** Read stories beside the timed company steps. Store each material difference once, giving both attributed accounts. A missing record entry is only a missing entry. Record an error only when an account explains it. Keep the parcel’s location wording and qualifications in `where`; put its source only in `source`.
>
> **Private scenarios.** Retain the existing claim-flipping rule. Check each scenario against every material difference and state its relevant suppositions as hypotheses. Leave missing events open when no explanation is needed. Never transfer hypotheses or credibility judgments into messages or factual state.
>
> **Questions.** Keep useful unanswered factual questions in one shared list. These may concern missing events, wishes, abilities, or other facts that could change the next step. Read connected events for an undescribed step, but do not assume that step happened. Never reopen an answered point merely because accounts differ or contain qualifications.
>
> Choose whom to ask by access to the missing information, not authority over the solution. Contacts are merchants and parcel holders only; customer questions go through the merchant. Use null if no permitted contact is identified. Give each question a step-local ID and explain what its answer could change.
>
> **Ways forward.** Separate met conditions, known unmet conditions, factual-question references, and explicit opposition. Do not copy generic manager duties into conditions. Opposition is not proof of a company prohibition. Do not invent company requirements. The manager decides and arranges; WASEL does neither.
>
> **Next action.** Subject to existing waiting and contact rules, choose the useful unanswered question most likely to change the next step. Ask about what the person saw or did without supplying an answer, challenging an account, or assuming an unreported movement. Do not ask holders about redelivery unless instructed by the manager. Report when no useful permitted inquiry remains, or a way forward is sufficiently described for the manager. Do not require certainty about every detail.

### Report and removals

Report order:

1. Suggested next move, with essential conditions and opposition.
2. Parcel: location and source once.
3. One line per person: story, wants, availability; omit empty fields.
4. Material differences, giving both sides.
5. Remaining factual questions, only when present.

Pass structured state directly to the report writer. Keep private scenarios out. Code supplies reply status. Keep raw messages and the chain in the case record, rather than repeating them in the default report.

Remove `stands`, `can_do`, `know`, per-person `dont_know`, parcel `said_otherwise`, dependency links, repeated factual `missing` text, and generic manager filler. Do not add agreement links or parcel-history fields.

## 4. R084 final step rewritten

This is the decision summary and structured content, not a claim about hidden truth.

| Person | Story | Wants | Available |
|---|---|---|---|
| Merchant | Rejected cancellation, saying the customer had been waiting and nobody called. Later contacted the customer and relayed their answer. | No cancellation, indicated by refusal. | null |
| Holder, step 3 | Says they attempted delivery and called without an answer. The record shows their cancellation request. | Cancellation, indicated by the request. | null |
| Customer | Through the merchant: says nobody called before about the order. | Through the merchant: receive the order. | Through the merchant: can receive it “anytime of the week.” |

**Parcel:** `where: "Probably at the warehouse"`; `source: parcel_holder, holder_step: 3`.

**Differences:**

- Holder: called without an answer. Customer through merchant: nobody called.
- Holder: probably at the warehouse. Record: holder listed at pickup and cancellation-request steps.

Neither establishes a record error. Preserve “anytime of the week”; do not silently narrow it to “this week.”

**Open question Q1**

- `question`: What happened to the parcel after the reported delivery attempt?
- `ask`: holder, step 3.
- `why`: May add useful parcel history or handling information before the manager decides.

**Ways forward**

- **Delivery:** `has`: customer wants delivery and supplied availability. `needs: []`; `missing: [Q1]`; `blocked_by: null`; `act: branch_manager`.
- **End without delivery:** `has: []`; `needs: []`; `missing: [Q1]`; `blocked_by`: merchant refused cancellation and customer wants delivery; `act: branch_manager`.

These are options for consideration, not ready arrangements. The opposition does not establish a company veto.

**Next:** `ask`.

**Message:** “What happened to the parcel after the delivery attempt?”

Share no conflicting account. Do not ask how it *returned* or reached the warehouse. The answer may help; no supplied evidence proves that it will separate scenarios.

## 5. Tests and acceptance

Use real Luna calls with the same model settings and identical reply scripts. Repeat runs to expose variation. Keep hidden truth outside agent input.

Test R084 alongside complete accounts, corrections, several holders, unreachable contacts, vague addresses, postponement, wrong phones, and conditional wishes. Use R083 as a separate regression case; its different replies prevent a direct causal comparison.

Compare the current design with the merged design. Separately test the record-summary and wants-enum variants.

Measure:

- Useful questions, repeated questions, and premature reports.
- Invented events, lost qualifications, attribution errors, and role violations.
- Scenario diversity without leaked doubt.
- Valid references, decision-output length, report length, and owner readability.

**Success:** shorter useful states and reports, preserved wishes and conditions, appropriate factual routing, and no observed trust or role violations. R084 should invite an open parcel-history question; a complete account should not.

**Failure:** assumed returns, repeated call challenges, customer contact, driver scheduling questions, invented company rules, or shorter output that loses needed facts. One successful replay is insufficient evidence of improvement.
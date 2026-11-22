# WASEL Stage 4: Critical Assessment Brief for Coordination Reliability & Candidate Research Methodologies

> **Context Document & Critical Assessment Brief**  
> **Status:** Stage 4 Increments 1 & 2 Completed & Verified (App commit `77b63d6`, Schema 8, 1,827 tests).  
> **Purpose:** Critically evaluate where Stage 4 faces real coordination failure modes across upcoming increments—starting with **Increment 3 multi-case attribution (`M16–M17`)**, **Increment 4 deterministic delay triggers (`M6–M9`)**, and **follow-through tracking (`M30–M34`)**—and test whether candidate research methodologies outperform simpler deterministic baselines before adopting them as engineering requirements.

---

## 1. Executive Summary & Assessment Philosophy

WASEL’s Stage 4 is an autonomous delivery problem coordination agent designed for the Lebanese courier ecosystem (modeled after Talabetak).

### Assessment Principle: Research-Informed, Not Research-Driven
The four methodologies in this brief (**AirGapAgent / FIDES**, **$\tau$-bench**, **Langshaw / Azorus**, and **UoT / MediQ**) are **research candidates and evaluation tools, not predetermined implementation requirements**.
* Not all research directions need to become runtime application components.
* **$\tau$-bench** is an interactive evaluation methodology—not a runtime reliability mechanism—used to falsify or validate whether runtime changes actually help.
* For every failure mode, we must compare **(a) the unchanged baseline**, **(b) minimal deterministic Python/prompt improvements**, and **(c) research-inspired adaptations**.
* **Rejecting or deferring an unnecessary methodology is a first-class, high-value outcome.**

### Where Stage 4 Stands Today (November 2, 2026)
* **Application Baseline:** Commit `77b63d6` on `main`. SQLite Database **Schema 8** (1,827 tests passing).
* **Built in Increment 1 (`4978c0e`):** `CompanyCoordinationPort` (order step history & CRM cancellation rejection events), virtual holders (`ParcelHolder.virtual`), SQLite durable case storage (`SQLiteCoordinationStore`), and `CaseMessenger` (claim-before-send to prevent duplicate WhatsApp messages across crashes).
* **Built in Increment 2 (`77b63d6`):** The model-driven `CaseAgent` / `ToolLoopAgent` on rejected cancellations (`coordination/agent.py`). It gathers evidence from merchant and driver by role, records exact attributed quotes (`save_claim`), generates a structured English proposal for the Branch Manager (`propose_to_manager`), records the manager's decision (`record_decision`), relays the decision to parties, and closes on verified company steps.
* **Settled Architectural Decisions:**
  * **`M1` / `M10`:** WASEL **never** modifies company records directly. It proposes to the Branch Manager; the manager decides and applies changes in the courier system.
  * **`M4`:** Customers are not contacted directly in Stage 4 (communication is strictly between Merchant, Driver, and Branch Manager).
  * **`M13`:** Agent sleeps between events; wakes re-read the company order history first. Staff actions in the courier system always supersede agent plans (`M28`).
  * **`M14`:** Statements are saved as *attributed claims*, never as ground facts.
  * **`M16–M17`:** One WhatsApp thread per human across multiple active orders; incoming messages may reference one, several, or ambiguous orders.
  * **`M18`:** **Plain Python + Pydantic + SQLite** (deliberately rejected LangChain/LangGraph/CrewAI for deterministic state, low latency, and zero framework lock-in).
  * **`M30–M31`:** The agent can contact *any* historical person holder across the order's steps, not just the latest driver.
  * **`M32–M34`:** Post-decision follow-through: people asked to act must confirm; "I will do it" is an attributed claim and does not close the case until the company timeline confirms execution.

---

## 2. Immediate Engineering Priority: Multi-Case Attribution (Increment 3)

Before adopting any academic methodology, the single highest-risk failure mode in Increment 3 (`M16–M17`) is **case misattribution**: interpreting a merchant or driver reply about **Order A** as applying to **Order B** on a shared WhatsApp thread. Role-based privacy projection only helps *after* the right case is identified.

```
┌────────────────────────────────────────────────────────────────────────────┐
│               INCREMENT 3 ESSENTIAL ATTRIBUTION FLOW (M16–M17)             │
└────────────────────────────────────────────────────────────────────────────┘
                          Incoming WhatsApp Message
                        (May discuss multiple orders)
                                      │
                                      ▼
               Identify case references & supporting text spans
              Keep each extracted statement tied to its evidence
                                      │
                     ┌────────────────┴────────────────┐
                     ▼                                 ▼
              [ Unambiguous ]                    [ Ambiguous ]
                     │                                 │
                     ▼                                 ▼
           Route claim + evidence             Hold case state mutation
             to specific case(s)              & ask speaker to clarify
                     │
                     ▼
        Role-based context projection
        protects the identified case
```

Any Increment 3 design must solve **evidence-bound multi-case attribution and ambiguity holding** first, and evaluate whether deterministic reference extraction + structured LLM span attribution suffices before layering heavier machinery.

---

## 3. Preliminary Ranking & Critical Analysis of Candidate Methodologies

| Methodology | Priority | Role | Preliminary Critical Assessment |
| :--- | :--- | :--- | :--- |
| **AirGapAgent / FIDES** | **Very High** | Runtime Candidate | Most immediately relevant to Increment 3 cross-case and cross-role isolation once case attribution succeeds. |
| **$\tau$-bench** | **Very High** | Evaluation Harness | Not a runtime component. Provides the empirical evidence (`pass^1`, `pass^3`, error rates) to prove or disprove runtime changes. |
| **Langshaw / Azorus** | **High** | Runtime Candidate | Directly relevant to `M32–M34`, but likely needs only a small SQLite state machine rather than a full multi-agent framework. |
| **UoT / MediQ** | **Medium** | Runtime Candidate | Useful for curbing pointless questions, but full planning trees are likely excessive; test simple stopping rules only after measuring over-questioning. |

---

### Candidate 1: Information-Flow Control & Context Projection (AirGapAgent + FIDES)
* **Papers:**
  * *AirGapAgent: Protecting Privacy-Conscious Conversational Agents* (Google DeepMind, ACM CCS 2024)
  * *FIDES: Securing AI Agents with Information-Flow Control* (Microsoft Research 2025)
* **Paper Contributions vs. WASEL Adaptation:**
  * **Paper Contributions:** *AirGapAgent* isolates context so a conversational agent only sees data minimization slices appropriate for a specific third party. *FIDES* introduces formal information-flow labels that strictly separate **confidentiality** (who is allowed to see a piece of data) from **integrity** (how trustworthy or authoritative that data is).
  * **WASEL Adaptation:** Both confidentiality and integrity matter in [`CaseTools.observation()`](file:///c:/Users/Moustafa%20Jarjour/OneDrive/Documents/ChatGPT/WASEL/WASEL-workspace/WASEL/src/wasel_core/coordination/tools.py#L186), which currently feeds the full case trace into one prompt and relies on a 15-character substring check (`_check_outgoing`). In WASEL:
    * **Confidentiality (`visibility`):** Prevents cross-case leaks on shared threads (`M16`) and hides internal manager remarks or raw merchant anger from drivers (`M26`).
    * **Integrity (`authority / ratification`):** Distinguishes an unverified party statement (`UNRATIFIED_CLAIM`) from a manager-approved instruction (`MANAGER_RATIFIED`) or verified company event (`ERP_VERIFIED`), ensuring unapproved address or phone edits cannot be relayed as instructions until ratified (`M24`).
* **Deterministic Baseline vs. Research Adaptation to Test:**
  * *Deterministic Baseline:* Filter `CaseTools.observation()` in Python so outgoing drafting prompts or tool views only include claims matching the target case and role visibility, plus deterministic checks blocking unratified address/phone fields.
  * *Research Adaptation:* Full dual-LLM air-gapped drafter or fine-grained FIDES label propagation across tool calls.

---

### Candidate 2: Authority & Durable Follow-Through Commitments (Langshaw + Azorus)
* **Papers:**
  * *Langshaw: Declarative Interaction Protocols Based on Sayso and Conflict* (IJCAI 2024 — Singh)
  * *Azorus: Commitments over Protocols for Cognitive Agents* (AAMAS 2025 — Singh et al.)
* **Paper Contributions vs. WASEL Adaptation:**
  * **Paper Contributions:** *Langshaw* formalizes `sayso` (jurisdictional authority over specific information items) and detects protocol conflicts in decentralized multi-agent systems. *Azorus* layers social commitment lifecycles over interaction protocols.
  * **WASEL Adaptation:** WASEL does **not** need a full multi-agent programming framework. We only borrow two targeted concepts for `M32–M34`:
    1. **Role Jurisdiction (`sayso`):** A merchant has authority to report customer availability notes, but zero authority to close a case or approve a cancellation.
    2. **Small Durable Commitment State Machine:** Separates a human saying *"Machy, ok"* (`Committed` / acknowledged) from verified physical execution in the courier timeline (`Fulfilled` via `M11`).
* **Avoiding Arbitrary Operational Policies:**
  * **Do not hardcode "24 hours of silence = Violated" as a system fact.** A driver who has not replied may simply be *unconfirmed* or *overdue*, not violating a commitment. Furthermore, a Branch Manager or courier staff action in the ERP can *supersede* an instruction before the driver acts (`M28`).
  * Any timeout threshold, reminder cadence, or escalation state requires an **explicit owner policy decision**. Until decided, states must distinguish:
    $$\text{Requested} \longrightarrow \text{Unconfirmed} \;\lor\; \text{Committed (Ack)} \;\lor\; \text{Declined / Blocked} \;\lor\; \text{Overdue (Policy-Defined)} \;\lor\; \text{Superseded (M28)} \longrightarrow \text{Fulfilled (ERP Step Verified)}$$

---

### Candidate 3: Epistemic Triage & Question Stopping Rules (UoT + MediQ)
* **Papers:**
  * *Uncertainty-Aware Planning Enhances Information Seeking in Large Language Models* (UoT, NeurIPS 2024)
  * *MediQ: Question-Asking LLMs and a Benchmark for Reliable Interactive Clinical Reasoning* (NeurIPS 2024)
* **Paper Contributions vs. WASEL Adaptation:**
  * **Paper Contributions:** *UoT* builds multi-step lookahead trees using uncertainty-aware planning and information-seeking rewards. *MediQ* evaluates interactive clinical questioning and abstention when sufficient evidence is gathered.
  * **WASEL Adaptation & Caveat:** The rule *"do not ask a question if both plausible answers lead to the same manager remedy"* is a **WASEL-specific heuristic simplification**, not the full UoT algorithm. Applied blindly, that heuristic is dangerous: it could suppress questions needed for **safety, order/case verification, or resolving ambiguous multi-order messages**.
* **Pragmatic Approach:**
  * Defer full UoT planning trees. First measure how often the baseline agent actually asks unnecessary questions in interactive evaluation. If needed, test a narrow stopping instruction or pre-proposal sufficiency check that explicitly preserves verification and safety clarifications.

---

### Candidate 4: Falsifiable Interactive Evaluation ($\tau$-bench Methodology)
* **Paper:**
  * *$\tau$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains* (ICLR 2025 — Yao, Shinn, Narasimhan)
* **Role in Stage 4:**
  * $\tau$-bench is our **empirical yardstick**, not an application feature. Increment 2's live probe used 12 scripted scenarios with cooperative replies. Using persona-conditioned LLM simulators (e.g., defensive driver in Lebanese Arabizi, busy merchant mixing multiple orders, terse manager) and grading the resulting SQLite + company state across repeated trials ($\text{pass}^1$, $\text{pass}^3$) lets us **disprove** enhancements that add complexity without improving reliability.
* **Three-Way Experimental Requirement:**
  Every experiment must compare:
  1. **Unchanged Current Baseline** (Increment 2 as-is).
  2. **Minimal Deterministic Improvements** (simple Python guards, schema fields, and prompt clarifications).
  3. **Research-Inspired Enhancements** (adapted mechanisms from the papers above).
* **Required Metrics (No Pre-Assumed Winner):**
  * $\text{pass}^1$ and $\text{pass}^3$ task completion consistency
  * **Case-attribution error rate** (misrouting Order A claims to Order B)
  * **Unauthorized action rate** (treating unratified claims as instructions or bypassing manager authority)
  * **Privacy / confidentiality violation rate** (leaking cross-case or cross-role information)
  * **Unnecessary question count** (questions that neither clarify ambiguity/verification nor inform the decision)
  * **Unresolved commitment rate** (premature closure or untracked follow-through)
  * **Turn latency and model token cost**
  * *Note:* Experiments may reveal modest gains, no improvement, or regressions. All three outcomes are scientifically and engineeringly useful.

---

## 4. Recommended Execution Order Across Upcoming Increments

Rather than treating all four methodologies as a monolithic build or deferring evaluation until the end, execution should follow WASEL’s concrete engineering needs with lightweight evaluation running alongside:

1. **Increment 3 (`M16–M17`): Safe Multi-Case Attribution, Ambiguity Handling, and Need-to-Know Communication**
   * Build evidence-bound claim extraction per order, hold-and-clarify routing for ambiguous replies, and confidentiality/integrity context projection (AirGapAgent/FIDES adaptation vs deterministic filtering).
2. **Increment 4 (`M6–M9`): Deterministic Delay Detection, Event Replay, and Idempotent Wake-Ups**
   * Keep 72-hour delay detection, timeline diffing, and wake-up deduplication 100% deterministic in Python/SQLite. Reserve agentic reasoning for investigating exceptions once woken.
3. **Follow-Through (`M32–M34`): Small Durable Commitment Model**
   * Introduce a minimal SQLite commitment record separating acknowledgement (`Committed`), non-response (`Unconfirmed` / `Overdue` per owner policy), manager/ERP override (`Superseded`), and verified ERP execution (`Fulfilled`).
4. **Question Triage (`M30–M31`): Decision-Aware Stopping (Only After Measurement)**
   * Measure unnecessary questioning across multi-holder scenarios first; introduce lightweight stopping rules only if warranted, protecting verification and ambiguity questions.
5. **Interactive Evaluation ($\tau$-bench Style): Continuous Companion Harness**
   * Establish the baseline harness early in `experiments/` and use it continuously across Steps 1–4 rather than building a heavy standalone platform or waiting until a final phase.

---

## 5. Copy-Paste Kickoff Prompt for the Next Session

Copy and paste the exact prompt below into your next chat session to run the critical assessment before writing application code:

```text
Read AGENTS.md, latest/team_workflow.md, latest/team_handoff.md, and latest/stage4_agentic_enhancements.md first.

We are ready to run a critical, empirical Stage 4 assessment covering upcoming work: Increment 3 multi-case reply attribution and isolation (M16–M17), Increment 4 deterministic delay triggers (M6–M9), multi-holder follow-through commitments (M30–M34), and interactive evaluation.

Current state: Application commit 77b63d6 on main, Schema 8, 1,827 tests passing. Stage 4 Increments 1 and 2 are verified. Owner decisions M1–M34 are authoritative.

Treat the four methodologies (AirGapAgent/FIDES, τ-bench, Langshaw/Azorus, and UoT/MediQ) as research candidates, not predetermined implementation requirements. First inspect the existing application and identify demonstrated failure modes. For each proposal, compare the simplest deterministic solution against the research-inspired alternative, assessing reliability benefit, incremental complexity, token cost, and opportunity cost.

Reject or defer mechanisms that lack sufficient justification. Preserve existing architecture and owner decisions. Do not modify application code, migrations, or production behavior during this assessment. End with a ranked recommendation, explicit unresolved owner decisions, and a minimal experimental plan.

Specifically, ensure your assessment covers:
1. Increment 3 Priority (M16–M17): How incoming WhatsApp messages discussing one, multiple, or ambiguous orders are attributed to cases with supporting evidence spans, held for clarification when ambiguous, and isolated via confidentiality/integrity rules (distinguishing FIDES confidentiality from claim integrity/ratification).
2. Increment 4 Boundaries (M6–M9): Keeping 72-hour delay detection, event replay, and idempotent wake-ups deterministic in Python rather than delegating clock/state logic to the LLM.
3. Follow-Through State Machine (M32–M34): A minimal durable commitment model separating acknowledgement from verified ERP execution, including unconfirmed, overdue, and superseded states—without encoding arbitrary timeout policies (like a hardcoded 24h violation rule) without owner approval.
4. Question Triage (M30–M31): Distinguishing full UoT/MediQ planning from WASEL-specific stopping heuristics, ensuring any question-reduction rule never suppresses safety, verification, or ambiguity-resolution questions.
5. Falsifiable Experimental Plan (τ-bench style): A lightweight evaluation design in experiments/ that compares (a) unchanged baseline, (b) minimal deterministic improvements, and (c) research-inspired enhancements across pass^1, pass^3, case-attribution errors, unauthorized actions, privacy violations, unnecessary questions, unresolved commitments, latency, and model cost.
```

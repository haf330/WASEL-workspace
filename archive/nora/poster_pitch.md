# NORA: Navigation, Organization, Routine, and Accountability
*(A0 Poster Layout Guide)*

*Note: This document is formatted to map directly to a standard 3-column A0 academic poster (841 x 1189 mm). Text has been reduced to punchy bullet points suitable for large-format reading.*

---
# [ TOP BANNER ]
**Title:** NORA: A Multi-Agent System for Adaptive Personal Coordination
**Course:** 503N / 798S - Agentic Systems

---
# [ COLUMN 1: Motivation & Justification ]

## 1. The Problem
* **Fragmented Workflows:** Commitments are scattered across static calendars and task managers.
* **The "Static Schedule" Flaw:** Traditional calendars track *when* you are free, but cannot reason about task dependencies, fatigue, or shifting priorities.
* **The Replanning Burden:** When an event runs long, users must manually calculate cascading effects and update multiple platforms.

## 2. Target User & Context
* **Audience:** University students and professionals.
* **Context:** Managing overlapping coursework, strict deadlines, and collaborative meetings in an unpredictable environment.

## 3. Agentic Justification
*Why not use a standard scheduling algorithm?*
* **Complex Trade-offs:** Algorithms can detect overlaps, but resolving conflicts requires semantic reasoning (*"Delay the CS project or skip the gym?"*).
* **Agent-to-Agent (A2A) Negotiation:** Scheduling meetings requires intelligent negotiation respecting hidden, private user constraints.
* **Deterministic Boundary:** Standard API limits and calendar logic are handled via deterministic code; prioritization and negotiation are handled agentically.

---
# [ COLUMN 2: System Architecture ]

## 4. Architecture Design
* **Orchestration:** **LangGraph (Python)** manages the core state machine, pausing for asynchronous human approvals.
* **Database:** **PostgreSQL** for relational tasks; **pgvector** for semantic embeddings of learned user habits.
* **A2A Protocol:** Agents communicate via secure **REST Webhooks**, proposing slots without exposing private databases.

## [ VISUAL CENTERPIECE 1: System Topology Diagram ]
*(Insert the high-level System Flowchart from our architecture doc here. Make it the largest visual element on the poster).*

## 5. The Hybrid "Router" LLM Strategy
* **Triage (Fast/Cheap):** Models like Llama 3/GPT-4o-mini handle 90% of chat interactions and intent parsing.
* **Planner (Frontier):** GPT-4o is only invoked for complex spatial/temporal calendar math.
* **Impact:** Drastically reduces token cost and latency per successful task.

---
# [ COLUMN 3: Implementation & Evaluation ]

## [ VISUAL CENTERPIECE 2: The Agentic Loop ]
*(Insert the LangGraph State Machine diagram or the A2A Sequence Diagram here to visually show how the agent makes decisions).*

## 6. Safety, Security & AgentOps
* **Human-In-The-Loop (HITL):** NORA cannot unilaterally alter the calendar. It writes temporary **"Ghost Events."** Users review a visual diff on the Next.js UI before approving.
* **Observability:** **Langfuse** traces LangGraph steps, monitors token usage, and evaluates A2A webhook latency.
* **Prompt Protection:** External calendar invites are strictly sanitized via Pydantic schemas.

## 7. Success Criteria & Evaluation
* **Accuracy:** % of proposed schedules with zero deterministic calendar conflicts.
* **Cost Efficiency:** Token cost per successful scheduling loop (Hybrid vs. Single Model).
* **System Efficacy:** Completion rate of tasks flagged as "Strict" priority.
* **Adaptability:** End-to-end latency to repair a schedule after a missed Focus Session.

## 8. Pilot Evidence & Roadmap
* **Completed:** System architecture, A2A protocols, and state machine logic mapped.
* **Next Steps:** 
  1. LangGraph core + Google Calendar API integration.
  2. Next.js Visual Diff (Ghost Event) UI.
  3. A2A Webhook deployment.

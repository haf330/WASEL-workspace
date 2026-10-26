# NORA: System Architecture & Technical Blueprint

This document serves as the technical specification for NORA, based on the finalized design decisions.

## 1. Technology Stack

*   **Frontend UI:** Next.js (TypeScript), Tailwind CSS, shadcn/ui, `react-big-calendar`.
*   **Backend API:** Python (FastAPI). Selected for robust Pydantic validation and async support.
*   **Agent Orchestration:** LangGraph (Python). Selected for modeling the continuous reasoning loop and handling state pauses for human approval.
*   **Database (Hybrid Memory):** PostgreSQL with the `pgvector` extension. 
    *   *Note on Scaling:* For the MVP, pgvector keeps infrastructure simple. For a massive production rollout, the vector storage layer could be decoupled to Pinecone or ChromaDB.
*   **Observability:** Langfuse or LangSmith for tracing agent logic, latency, and token costs.

## 2. LLM Strategy: The "Router" Pattern

To address the high costs of running agentic systems at scale (and to satisfy the rubric's compute evaluation requirement), NORA uses a hybrid model approach:

1.  **Triage/Router (Fast & Cheap):** Models like Llama 3.1 8B (via Groq) or GPT-4o-mini handle 90% of user interactions (chat classification, intent parsing, simple data retrieval).
2.  **Planner (Frontier):** Only when complex spatial/temporal calendar math and constraint resolution are required does the system wake up a frontier model (GPT-4o or Claude 3.5 Sonnet).

## 3. The Human-In-The-Loop (HITL) Guardrail

To satisfy the strict requirement for human approval on consequential actions:
*   **Visual "Draft & Diff":** When the Planner LLM decides to shuffle a schedule, it does *not* immediately call the Google Calendar API. Instead, it saves temporary "Ghost" events to PostgreSQL.
*   The Next.js frontend renders these Ghost events on the calendar with a distinct visual style (e.g., dashed borders). 
*   The user reviews the visual diff and clicks "Approve Plan", which triggers the final deterministic API synchronization.

## 4. Multi-Agent Negotiation Flow (A2A)

When User 1 wants to meet User 2, their agents communicate via **Standard Webhooks (REST API)** to maintain strict calendar privacy.

```mermaid
sequenceDiagram
    participant U1 as User 1
    participant N1 as NORA (Agent 1)
    participant N2 as NORA (Agent 2)
    participant U2 as User 2

    U1->>N1: "Set up a 1hr project sync with User 2 this week."
    N1->>N2: Webhook POST: /api/a2a/request (Duration: 1hr, Deadline: Friday)
    N2->>U2: UI Notification: "User 1 wants a 1hr sync. Accept?"
    U2-->>N2: Clicks "Accept"
    
    N2->>N2: Scan U2 Calendar (Finds 3 empty slots)
    N2->>N1: Webhook POST: /api/a2a/propose (Slots: [A, B, C])
    
    N1->>N1: Evaluate against U1 Constraints
    N1->>N1: Selects Slot B (Fits perfectly)
    
    N1->>U1: Renders "Ghost" Event for Slot B.
    U1-->>N1: Clicks "Confirm"
    
    N1->>N2: Webhook POST: /api/a2a/lock (Slot B)
    N2->>U2: Renders "Ghost" Event for Slot B.
    U2-->>N2: Clicks "Confirm"
    
    N1->>GCal: Create Event
    N2->>GCal: Create Event
```

## 5. High-Level System Topology

```mermaid
flowchart TD
    subgraph Client
        UI["Next.js + shadcn + react-big-calendar"]
    end

    subgraph Backend [FastAPI Backend]
        API["REST API\n(Pydantic Validation)"]
        AgentCore["LangGraph State Machine\n(Agent Orchestrator)"]
        A2A["A2A Webhooks\n(/api/a2a/*)"]
    end

    subgraph Intelligence
        Router["Router LLM\n(e.g., Groq/Llama3)"]
        Planner["Planner LLM\n(e.g., GPT-4o)"]
    end

    subgraph Infrastructure
        DB[/"PostgreSQL + pgvector\n(Tasks & Semantic Memory)"/]
        GCal["Google Calendar API"]
        Obs["Langfuse/LangSmith\n(Tracing & Cost Monitoring)"]
    end

    %% Connections
    UI <-->|JSON / WebSockets| API
    API <--> DB
    API <--> AgentCore
    AgentCore <--> DB
    AgentCore --> Router
    AgentCore --> Planner
    AgentCore <--> GCal
    AgentCore --> Obs
    A2A --> AgentCore
```

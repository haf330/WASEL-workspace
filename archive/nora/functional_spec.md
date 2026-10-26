# NORA: Functional Specification & Feature Workflows

This document outlines the deterministic and agentic logic for NORA's core user-facing features, bridging the gap between the user experience and the backend architecture.

## 1. Configurable Accountability

NORA offers four accountability modes (Quiet, Gentle, Active, Strict) to match the user's required level of friction. 

### The "Strict" Mode Escalation Path
By default (configurable in user settings), if a user completely ignores a scheduled "Strict" session and the time block expires, NORA initiates a **Hard Block on Replanning**:
1. **Trigger:** Calendar block ends + no check-in recorded + mode == 'Strict'.
2. **Action:** The LangGraph agent pauses automated background scheduling.
3. **UI State:** A high-priority notification is sent. NORA refuses to automatically schedule any *new* flexible tasks into empty slots.
4. **Resolution:** Normal operations resume only when the user explicitly interacts with the agent to resolve the missed session (Complete, Reschedule, or Cancel).

## 2. Focus Session Initialization

To prevent vague time blocks ("work on project") from reducing productivity, NORA enforces concrete outcomes through the **Pre-flight Check-in** mechanism.

```mermaid
stateDiagram-v2
    [*] --> Scheduled
    
    Scheduled --> PreFlight : T-Minus 5 Minutes
    
    PreFlight --> ActiveSession : User clicks "Start Session"
    PreFlight --> Missed : User ignores (Timer expires)
    
    ActiveSession --> GoalLocked : Modal: "What is the exact outcome?"
    
    GoalLocked --> InProgress : User confirms goal
    
    InProgress --> PostSessionCheckIn : Calendar block ends
```
*If a session is ignored in Quiet or Gentle mode, the block passes without locking the UI. If ignored in Strict mode, it triggers the Hard Block.*

## 3. Adaptive Replanning (The "Rule of Three")

NORA replaces annoying, infinite reminder loops with an intelligent investigation trigger to address chronic procrastination or poorly scoped tasks.

1. **Trigger:** A specific `FlexibleTask`'s reschedule counter hits `3` (due to manual moves or missed sessions).
2. **State Change:** The database status updates from `SCHEDULED` to `BLOCKED`.
3. **Agentic Intervention:** The Router LLM detects the `BLOCKED` state and initiates a proactive chat message: 
   > *"You have postponed [Task Name] three times. Is it unclear, too large, scheduled at a bad time, or no longer important?"*
4. **Resolution:** The user's natural language response triggers the Planner LLM to either break the task down, delete it, or move it to a different time context.

## 4. Learning from Outcomes (Memory Updates)

NORA uses a blended approach to update its vector database (semantic memory) with user habits, balancing immediate project corrections with low-annoyance lifestyle tracking.

### Workflow A: Task-Specific Micro-Prompts (Immediate)
* **Use Case:** Project estimates and active execution.
* **Trigger:** A session check-in reveals a massive discrepancy between estimated and actual time (e.g., took 3x longer).
* **Action:** Immediate chat prompt: *"That took longer than expected. Should I increase the estimates for the remaining tasks in this project?"*
* **Storage:** Updates the specific `Project` constraints in the relational database.

### Workflow B: Lifestyle Pattern Reviews (Batched)
* **Use Case:** Behavioral habits, routine preferences, energy levels.
* **Trigger:** The agent silently accumulates 3+ similar observations in short-term memory (e.g., missed 3 evening workouts).
* **Action:** During a designated Weekly Review, the agent consolidates these into a single proposal: *"I noticed you rarely complete deep work after 8 PM. Should I make a rule to avoid proposing evening focus blocks?"*
* **Storage:** If approved, the rule is embedded and saved to `pgvector` as a permanent scheduling constraint.

# Adopt one operations agent with memory and autonomous actions

**Status: accepted by the project owner, 2 October 2026.** Supersedes [ADR 0002](0002-agent-investigation-with-validated-effects.md); retains durable state and the collection/warehouse/child-order model from ADRs 0001, 0003 and 0004.

Use one operations agent for progress investigation, coordination and evidence checking. The present workload shares information and tools and establishes neither a context-overflow problem nor a need for separate specialist reasoning; remove Jev specialist routing and mandatory handoffs. Concurrent case-specific runs of the same agent remain possible under controller ownership and shared-record consistency checks.

Use bounded short-term working context plus long-term source-linked records/history and selective retrieval. Persist concise continuation notes for waits and restarts, refresh critical facts, and keep summaries distinct from authoritative evidence. Start with the existing relational store instead of adding a separate memory service.

Replace routine human approval with autonomous execution of versioned change plans inside an explicit operating policy. Application commands validate current constraints, authority and all affected versions before atomic application; physical milestones still require their evidence. Human escalation retains open obligations and pauses autonomous effects on the escalated work until explicit handback. Evaluate the agent against a competent fixed workflow with equal tools and autonomy rather than building an unnecessary specialist baseline.

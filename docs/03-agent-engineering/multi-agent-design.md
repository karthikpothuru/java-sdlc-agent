# Multi-agent design

Sequential roles in one Copilot session are the documented baseline. Native isolated subagents may be used for bounded read-only work only after capability and restriction checks. This package establishes neither concurrent writers nor verified parallel orchestration.

```mermaid
sequenceDiagram
  participant O as SDLC Orchestrator
  participant S as Scoped specialist role
  participant G as Authorized read tools
  participant L as Run ledger
  O->>S: Phase, scope revision, allowed actions and context
  S->>G: Inspect bounded inputs
  G-->>S: Observations
  S-->>O: Results, evidence, risks and next decision
  O->>L: Verify result and persist shared state
```

The role can run sequentially in the main chat or through an authorized read-only native delegate. Mutating work and approval decisions stay under orchestrator control.

## Handoff boundary

Sequential roles are the documented baseline. A role receives the selected generation, current scope and only the evidence it needs. The diagram illustrates read-only work, the only kind eligible for verified native delegation. Approved Java and test edits still follow the orchestrator's intent/approval gates in the main session.

A specialist's return contains findings or an artifact-ready result, evidence, risks and a next decision. The orchestrator verifies the return before committing shared state. For example, Testing supplies a fresh report linked to the tested revision. The orchestrator still decides whether all of P12 is complete. [Canonical handoffs](../../harness/workflows/handoffs.md) · [Role-by-role responsibilities and source walkthroughs](../11-implementation-reference/04-specialist-agents.md)

# Autonomous harness architecture

The [governance profile](../../harness/policies/governance-profiles.md) is resolved from trusted operator evidence before bootstrap. The [checkpoint binding](../../harness/memory/controller-state.md#governance-profile-binding) pins profile, authorization scope and expiry through phase entry, resume and refresh. P02 evaluates observed credential class and MCP enforcement under that binding. ENTERPRISE_STRICT remains the default. PERSONAL_SANDBOX changes only its live Jira access prerequisite. Native host permissions and normal SDLC gates govern dispatch.

Previously the P01–P18 table and checkpoint lifecycle directed Copilot, and the launch prompt required a separate pre-edit approval. The existing orchestrator now loads a controller loop and matches scoped upfront approval to the actual plan. Jira P02 uses a discovered official OAuth-backed read tool with versioned evidence. Native Copilot still supplies model execution, tool access and interactive permissions.

```mermaid
sequenceDiagram
    actor U as Operator
    participant C as Copilot Agent mode
    participant O as SDLC Orchestrator
    participant L as Run ledger
    participant J as Atlassian MCP
    participant G as Git and Maven
    U->>C: Start with story, sandbox, scope and budget
    C->>O: Interpret controller and phase contracts
    O->>L: Validate P01 and persist P02 intent
    O->>J: Resolve site and read exact issue with OAuth
    J-->>O: Issue evidence
    O->>L: Verify receipts and requirements revision
    O->>L: P03-P07 evidence and P08 authorization match
    loop Eligible approved operations
        O->>L: Verify current state and persist intent
        O->>G: Approved operation through native tools
        G-->>O: Observed result
        O->>L: Persist outcome and phase exit
    end
    O->>L: P18 completion predicates and read-back
    O-->>U: Evidence-backed result or stop
```

```mermaid
flowchart TD
    I[INITIALIZED] --> R[RUNNING]
    R --> E[RECOVERING]
    E --> R
    R --> S[WAITING_FOR_APPROVAL or PAUSED or BLOCKED]
    E --> S
    S -->|Resolved and resumable| E
    R --> C[COMPLETED after verified P18]
    R --> F[FAILED or CANCELLED]
    E --> F
```

| File and block | Responsibility and dependency |
|---|---|
| [Orchestrator](../../.github/agents/sdlc-orchestrator.agent.md) controller and lifecycle blocks | Agent discovery entry, canonical root, sole ledger ownership, phase lifecycle and read-only specialist handoffs. |
| [Controller](../../harness/workflows/controller.md) modes, loop, stops and budgets | Interpreted run progression. The [phase table](../../harness/workflows/sdlc.md) and [phase graph](../../harness/workflows/state.md) still gate each transition. |
| [P02 procedure](../../harness/workflows/jira-retrieval.md) discovery, receipts and refresh | Separates source selection, evidence, normalization and human adoption. The Jira skills consume this contract. [Client configuration](../jira-mcp.md) owns connection setup. |
| [Authorization](../../harness/policies/upfront-authorization.md) and [Git operations](../../.github/skills/git-operations/SKILL.md) | Check the actual plan, identity and branch/worktree evidence against declared authorization. Host, Git and filesystem restrictions provide enforceable boundaries. |
| [Checkpoint extension](../../harness/memory/controller-state.md) and [recovery](../../harness/recovery/resume.md) | Independent execution mode, phase rows, budgets, stop reasons and selected requirements. Validate and reconcile from trusted effects before reopening. |
| [Completion](../../harness/workflows/completion.md) and [metrics](../../harness/observability/autonomy.md) | Bind completion to requirements, phase evidence, actual tests, rubric PASS and read-back. Separate simulated and live outcomes. |

Markdown has no guaranteed atomic writes, locking, persistence on unexpected interruption or deterministic transitions. Native Copilot interprets the loop and may stop at host limits or consent. Jira permissions, OAuth, workspace isolation and Git are enforced independently when configured. The deployment adds no service, executable validator or separate process. See [simulated scenarios](../../tests/autonomy-scenarios.md) and [qualification](../jira-mcp.md#single-invocation).

For a future mode, change the mode and stop tables in the controller, the schema 2 field validation, both start and resume prompts, completion gating and mode scenarios. For a new recovery rule, update the controller budget block, checkpoint counters, state transitions if affected, the recovery procedure, metrics and failure fixtures together.

# Enterprise architecture

Copilot Chat provides model selection, working context, native file and terminal tools and optional MCP. The orchestrator interprets reviewed Markdown procedures, resolves configuration, scopes context and owns approvals, evidence and checkpoints. Specialists receive bounded context and return evidence. No separate memory service is required.

```mermaid
flowchart LR
  U[Operator] --> C[Copilot Chat in IntelliJ]
  C --> O[SDLC orchestrator]
  P[Reviewed procedural memory] --> O
  S[Reviewed semantic memory] --> X[Phase context assembly]
  O --> X
  X --> R[Scoped specialist skills]
  O --> N[Native file tools]
  N --> A[Local Jira key and execution ID]
  A --> Q[Checkpoint chain and working state]
  A --> L[Episodic journal and approval references]
  Q --> X
  L --> X
  O --> G[Approved Git and build tools]
  R --> M[Approved Jira read tools]
  Q --> E[Evaluation and reporting]
  L --> E
```

| Component | Contract | Control layer |
|---|---|---|
| Copilot harness | Model, tool inventory, chat and approvals | Runtime and organization policy |
| Orchestrator | Orders work, verifies approvals and actual evidence, owns run memory | Markdown |
| Specialist and skills | Scoped phase operations and evidence handoff | Markdown and enforceable runtime restrictions where available |
| Semantic and procedural memory | Reviewed reusable facts and operating procedures | Project owners and repository maintainers |
| Jira connector | Read only, approved project and resource | MCP permissions and enterprise identity |
| Git worktree and build | Independent observed state, source changes and test results | Local permissions, Git and branch protection |
| Checkpoint and episodic storage | Isolated run history, working snapshot and 09 state view | Native file tools and protected local storage |
| Evaluation | Hard failures and evidence-linked scoring, including recovery integrity | Markdown with actual evidence supplied by runtime |

See [memory ownership and limitations](../memory/model.md), [checkpoint protocol](../memory/checkpoints.md), [context selection](../context/selection.md), [resume sequence](../recovery/resume.md) and [observability](../observability/evidence.md).

Fresh runs use the [autonomous controller](../workflows/controller.md), [Jira MCP retrieval](../workflows/jira-retrieval.md) and [schema 2 ledger extension](../memory/controller-state.md). See the [controller architecture diagrams](../../docs/02-architecture/autonomous-controller.md).

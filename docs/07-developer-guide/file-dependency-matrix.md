# File dependency matrix

```mermaid
flowchart LR
  Entry[Orchestrator and prompts] --> Flow[Workflow and state]
  Entry --> Policy[Boundary and governance]
  Flow --> Roles[Handoffs and role profiles]
  Roles --> Skills[Phase skills]
  Policy --> Tools[Configuration and capability discovery]
  Flow --> Memory[Checkpoint, context and recovery]
  Memory --> Templates[Artifact templates]
  Skills --> Templates
  Eval[Traceability, rubric and final reporting] --> Templates
  Tests[Static, scenario and runtime validation] --> Entry
  Tests --> Flow
  Tests --> Eval
```

Arrows point from a consumer or validator to the contract it uses or checks. Markdown cross-links expose references. Loading depends on supported host discovery or an explicit file read.

| Consumer | Required producers / contracts | Change to verify |
|---|---|---|
| [Orchestrator](../../.github/agents/sdlc-orchestrator.agent.md) | [Phase order](../../harness/workflows/sdlc.md), [state](../../harness/workflows/state.md), [governance](../../harness/policies/governance.md), [capabilities](../../harness/tools/capabilities.md) | Initialization, failure and recovery |
| [Handoffs](../../harness/workflows/handoffs.md) | Agent roles, skills and artifact schemas in [catalog](complete-file-catalog.md) | Scope, input/output, required reviews |
| [Checkpoint protocol](../../harness/memory/checkpoints.md) | [Snapshot schema](../../harness/templates/checkpoint.md), [09](../../harness/templates/execution-state.md), [11](../../harness/templates/execution-log.md), [10](../../harness/templates/approval-register.md) | Generation, validation, unresolved outcomes and invalidation |
| [Recovery](../../harness/recovery/resume.md) | Git/tool evidence, approved operational gates, [context](../../harness/context/selection.md), chain and journal | Wrong branch, stale approval, no reply/replay |
| [Evaluation](../../harness/evaluations/rubric.md) | [08](../../harness/templates/requirements-traceability.md), [12](../../harness/templates/test-execution-report.md), review and approval artifacts | Hard failures, evidence mode and revision |
| [Final report](../../harness/templates/final-execution-report.md) | [16](../../harness/templates/agent-evaluation-report.md), [15](../../harness/templates/code-modification-report.md), state and observed tests | Final and interim outcomes |
| [Static validation](../../tests/static-validation.md) | All workspace metadata, relative links, workflow, state, scenario and artifact IDs | Compatibility and scope regression |

Named artifact outputs are semantic references resolved through [the numbered index](../../harness/templates/README.md). Reverse explicit links for every package file appear in [the file catalog](complete-file-catalog.md).

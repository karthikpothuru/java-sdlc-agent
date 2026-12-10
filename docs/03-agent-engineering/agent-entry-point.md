# Agent entry point

The main profile is [SDLC Orchestrator](../../.github/agents/sdlc-orchestrator.agent.md). Use [execute-sdlc](../../.github/prompts/execute-sdlc.prompt.md) for a new run and [resume-sdlc](../../.github/prompts/resume-sdlc.prompt.md) for an existing run. The four other prompt files support task-sized drafts and evaluation. They inherit the workspace and approvals and do not independently advance a run. See [prompt reference](prompt-engineering.md).

```mermaid
sequenceDiagram
  actor U as Operator
  participant I as IntelliJ IDEA
  participant C as GitHub Copilot
  participant O as SDLC Orchestrator
  participant R as Repository instructions
  participant F as Configuration
  participant M as Run memory
  participant W as SDLC workflow
  participant T as Authorized tools
  U->>I: Open authorized Java checkout
  I->>C: Start Agent mode and select profile or fallback
  U->>O: Supply Jira key and root evidence
  O->>T: Pin canonical Git root first
  O->>R: Read boundary, workflow and policy
  O->>F: Read project, environment and tool constraints
  O->>M: Bootstrap fresh run or validate existing chain
  O->>W: Select P01 or first eligible incomplete phase
  O->>T: Invoke only eligible scoped tools
```

Root and repository identity come from trusted runtime or operator evidence. Config and tool discovery are read-only preflight. Bootstrap precedes non-ledger side effects.

| Initialization decision | Actual authority |
|---|---|
| Native discovery | Copilot can discover [repository instructions](../../.github/copilot-instructions.md) and selected profiles in compatible builds. Skills may be selected dynamically. The package explicitly reads applicable guidance when discovery is unavailable. |
| Files explicitly read | [Boundary](../../harness/tools/workspace-boundary.md), [workflow](../../harness/workflows/sdlc.md), [state](../../harness/workflows/state.md), [governance](../../harness/policies/governance.md), [capabilities](../../harness/tools/capabilities.md) |
| Inputs and tools | [Project](../../configuration/project-config.md), [environment](../../configuration/environment-config.md), [tool config](../../configuration/tool-config.md) and operator authorization |
| Story and execution identity | Operator supplies story key. Validate safe path form and allocate one unused UTC-plus-suffix execution ID on start. Resume names both IDs exactly. [Memory isolation](../../harness/memory/model.md) |
| Initial phase and storage | Verify ignored local storage. Create BOOTSTRAP `000001` with all 18 rows NOT_STARTED, count zero, no open operation, and P01 eligible. [Checkpoint protocol](../../harness/memory/checkpoints.md) |

A root mismatch, unavailable mandatory capability or invalid identifier blocks before unsafe operations. See [copy-ready startup](../06-user-guide/quick-start-guide.md).

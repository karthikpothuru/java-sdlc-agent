# Master orchestrator implementation

````markdown
---
name: SDLC Orchestrator
description: Lead an approved Jira-to-Java SDLC execution or reconcile and resume an existing execution.
---
````

| Property | Meaning and host behavior |
|---|---|
| `name` | Optional supported display label; this package sets SDLC Orchestrator. Verify the label in a compatible workspace profile picker. |
| `description` | Required purpose metadata for the profile. The value describes start and resume, not approval, model selection or tool capability. |
| Tool/model config | This source declares neither `tools` nor `model`. GitHub documents omission of `tools` as access to available tools, subject to actual host configuration. The body restricts behavior procedurally. The model comes from available Copilot settings rather than this file. |

[GitHub custom-agent schema](https://docs.github.com/en/copilot/reference/custom-agents-configuration)

| Lines | Model-interpreted responsibility | Input → effect and failure boundary |
|---|---|---|
| 6–8 | Assert ownership and pin Git root | Trusted root → resolved in-root reads. No parent/sibling probing if missing. |
| 10 | Decide new execution or resume | Safe story/run IDs and authorized project information → exclusive bootstrap or reconciliation. Unknown authorization blocks. |
| 12–14 | Select governing skills and establish writer | Current phase/reentry plus verified chain → active memory, context and checkpoint procedure. Discovery can fall back to explicit reads. |
| 16 | Apply prerequisites before phase and each operation | Actual Git, current approval, relevant contract → PHASE_ENTRY then INTENT with target and expected postcondition. Failed persistence bars tool effects. |
| 18 | Observe outcome and validate exit | Actual tool result → OUTCOME, 11 events, working memory and PHASE_EXIT only if requirements met. A safe ledger can also record PAUSE. |
| 20 | Resume without blind replay | Same identity, stopped writer, branch/index/dirty state, scope/approvals and attempts → RECOVERY plus verified outcome or blocker. |
| 22 | Delegate and deliver | Handoff inputs → scoped role output, evaluation and final reporting. Only enforceably read-only native delegation is eligible. |

Retry policy is delegated to [governance](../../harness/policies/governance.md), [P13/reopen rules](../../harness/workflows/sdlc.md) and [failure analysis](../../.github/skills/failure-analysis/SKILL.md). Tools are inventoried by [P01](../../harness/tools/capabilities.md). Events follow [evidence rules](../../harness/observability/evidence.md). P18 completion is distinct from a PASS outcome. See [the state contract](../../harness/workflows/state.md).

```mermaid
sequenceDiagram
  actor U as Operator
  participant C as Copilot profile discovery
  participant O as SDLC Orchestrator
  participant F as Capability, workflow and governance files
  participant M as Memory and checkpoint files
  participant R as Specialist role
  participant T as Authorized tools
  U->>C: Select profile or explicitly load it
  C->>O: sdlc-orchestrator.agent.md
  U->>O: Authorized root, story and start or resume
  O->>F: capabilities.md, sdlc.md, governance.md
  O->>M: checkpoints.md and validated run files
  O->>R: handoffs.md with scoped evidence
  O->>M: Record and verify intent
  O->>T: Approved action
  T-->>O: Observed result
  O->>M: OUTCOME and verified phase exit
  O-->>U: Evaluation and final or interim report
```

The left-most discovery step is host behavior. Repository text assigns responsibility and sequencing in the model context. Actual effects occur in configured native or external tools.

[Full source walkthrough](../12-source-walkthrough/agents/sdlc-orchestrator.agent.md).

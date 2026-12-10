# Architecture component mapping

Use the primary source as the implementation contract. This table maps the architecture descriptions to the concrete runtime interfaces and evidence.

| Component | Primary sources | Boundary and evidence |
|---|---|---|
| Entry and session setup | [Orchestrator](../../.github/agents/sdlc-orchestrator.agent.md), [workspace instructions](../../.github/copilot-instructions.md), [start](../../.github/prompts/execute-sdlc.prompt.md), [resume](../../.github/prompts/resume-sdlc.prompt.md) | Copilot interprets workspace content after root pinning |
| Workflow and roles | [Workflow](../../harness/workflows/sdlc.md), [handoffs](../../harness/workflows/handoffs.md), [status graph](../../harness/workflows/state.md) | Single orchestrator owns transitions |
| Root, auth, tools | [Boundary](../../harness/tools/workspace-boundary.md), [capabilities](../../harness/tools/capabilities.md), [governance](../../harness/policies/governance.md) | Native and enterprise controls enforce independent restrictions |
| Context | [Selection](../../harness/context/selection.md), [manifest](../../harness/templates/context-manifest.md) | Scoped facts supplied to model |
| Memory and recovery | [Four types](../../harness/memory/model.md), [generations](../../harness/memory/checkpoints.md), [recovery](../../harness/recovery/resume.md) | Markdown state validated against current facts |
| Evidence and quality | [Templates](../../harness/templates/README.md), [rubric](../../harness/evaluations/rubric.md), [events](../../harness/observability/evidence.md) | Tools produce observations, agent applies judgments |
| Validation | [Static](../../tests/static-validation.md), [scenarios](../../tests/scenarios.md), [live checklist](../../tests/runtime-checklist.md) | Observed status is separate from instructions |

See [provider-by-capability map](../02-architecture/agent-harness-architecture.md) for input/output and enforcement details.

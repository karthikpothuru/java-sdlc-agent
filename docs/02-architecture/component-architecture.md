# Component architecture

| Component | Contract | Owner and interface |
|---|---|---|
| Entry and dispatch | [SDLC Orchestrator](../../.github/agents/sdlc-orchestrator.agent.md) and [start prompt](../../.github/prompts/execute-sdlc.prompt.md) | Operator intent in, eligible phase and allowed tools out |
| Specialists | [Handoff table](../../harness/workflows/handoffs.md) | Role, scoped input, evidence output |
| Rules | [State model](../../harness/workflows/state.md) and [governance](../../harness/policies/governance.md) | Dependencies and tool authority |
| Context and memory | [Context selection](../../harness/context/selection.md) and [memory model](../../harness/memory/model.md) | Reviewed references and a run-scoped working snapshot |
| Evidence | [Event policy](../../harness/observability/evidence.md) and [artifact catalog](../../harness/templates/README.md) | Revision-linked evidence from tools and roles |
| Judgment | [Rubric](../../harness/evaluations/rubric.md) | Hard failures, score and disposition from evidence |

A tool response enters the evidence layer before the orchestrator applies a state transition. For example, a zero build exit alone cannot satisfy P12. Fresh reports must establish the mandatory suite and match the revision under test. See [logical architecture](logical-architecture.md) and [component mapping](../09-reference/architecture-component-mapping.md).

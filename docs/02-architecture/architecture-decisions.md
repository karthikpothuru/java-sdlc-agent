# Architecture decisions

These records reconstruct rationale from the current design. Rationale is inferred except where a cited contract explicitly states a constraint.

| Decision | Observed choice | Inferred rationale and trade-off | Authority |
|---|---|---|---|
| ADR-01 | Markdown extends Copilot with no separate Java or Python agent | Portable reviews and native tools, with weaker behavioral enforcement than code | [Architecture](../../harness/architecture/overview.md) |
| ADR-02 | Modular roles and skills with single state writer | Focused context and clearer ownership, at the cost of manual handoff verification | [Handoffs](../../harness/workflows/handoffs.md) |
| ADR-03 | Local run folders, checkpoint generations and state view | Fresh-chat continuity and intent reconciliation without backing services, with durability and concurrency limits | [Checkpoint protocol](../../harness/memory/checkpoints.md) |
| ADR-04 | Explicit human gates | Bind consequential work to a named scope, with an intentional operator pause | [Governance](../../harness/policies/governance.md) |
| ADR-05 | Test evidence distinct from evaluation | Separate reproducible observations from model judgment | [Rubric](../../harness/evaluations/rubric.md) |
| ADR-06 | Instruction-driven file observability | Portable evidence with minimal infrastructure, at the cost of incomplete or unauthenticated capture | [Evidence contract](../../harness/observability/evidence.md) |

Future changes should record alternatives and migration implications in [change management](../08-maintenance/change-management-guide.md). Example adopting automatic audit would require new runtime ownership, retention choices and evidence-mode rules.

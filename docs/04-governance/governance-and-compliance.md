# Governance and compliance

A delivery team configures project authority, an operator grants scope, the orchestrator follows procedural gates, and runtime layers enforce their own permissions. Evidence can support an audit of a specific run. It does not certify an enterprise control framework.

| Control owner | Decision | Evidence to review |
|---|---|---|
| Repository/project owner | Pinned root, base, allowed modules and build | Approved config, Git facts, diff and reports |
| Jira/admin owner | Approved project, tenant and least privilege | Tool inventory, synthetic read and permission denial where configured |
| Business approver | Scope revision and consequential operation approvals | 10 register and trusted source |
| Orchestrator | Phase entry, intent/outcome and disposition | Checkpoint chain, 09, 11 and rubric |
| Enterprise security | Runtime access, publication, retention and independent review | Policy settings and separate audit evidence |

For example, a branch audit should compare decision evidence, exact local branch/start SHA, worktree status and the recorded operation outcome. A valid-looking checkpoint is insufficient by itself. See [policy](../../harness/policies/governance.md), [operator approval](human-approval-workflow.md) and [evidence flow](../05-quality-and-operations/observability-architecture.md).

# Resume Sdlc

After reconciliation follow the [persisted mode and controller](../../harness/workflows/controller.md). Reuse the verified Jira revision unless the operator requests an [explicit refresh](../../harness/workflows/jira-retrieval.md#resume-and-refresh).

Before accessing any file, pin the canonical operator-authorized sandbox root using trusted root evidence. Pass absolute in-root paths or an explicit pinned root to workspace tools. Stop on unresolved containment. Apply the [workspace boundary](../../harness/tools/workspace-boundary.md) after binding the root.

Ask for Jira key and execution ID if absent. Read the [resume procedure](../../harness/recovery/resume.md) and [orchestrator](../agents/sdlc-orchestrator.agent.md). Validate the selected run's checkpoint chain. Validate the [pinned governance binding](../../harness/memory/controller-state.md#governance-profile-binding) and independently verify any personal decision and expiry. Block profile changes or inconsistent state. Confirm sole writer ownership and reconcile approvals, current branch, HEAD, working-tree changes, prior effects and consumed attempts. Persist recovery before the earliest eligible incomplete phase and avoid replay of verified operations.

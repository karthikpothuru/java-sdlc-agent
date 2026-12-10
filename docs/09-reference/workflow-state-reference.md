# Workflow state reference

| Current | Allowed next | Meaning |
|---|---|---|
| NOT_STARTED | IN_PROGRESS, SKIPPED | Start after dependency validation. SKIPPED requires the workflow to explicitly allow omission. |
| IN_PROGRESS | WAITING_FOR_APPROVAL, PASSED, FAILED, BLOCKED, COMPLETED, SKIPPED | Record gate, check result, observed failure, blocker, finished deliverable, or approved conditional omission. |
| WAITING_FOR_APPROVAL | IN_PROGRESS, BLOCKED | Valid approval lets work continue. Denial or an invalidated gate blocks. |
| FAILED | IN_PROGRESS, BLOCKED | Retry within policy with linked failure evidence, or stop. |
| BLOCKED | IN_PROGRESS | Resume only after recorded blocker resolution and reconciliation. |
| PASSED | IN_PROGRESS | Reopen only after explicit evidence invalidation. |
| COMPLETED | IN_PROGRESS | Reopen only after explicit evidence invalidation. |
| SKIPPED | IN_PROGRESS | Reopen if the condition that justified omission changes. |

The workflow's earliest eligible incomplete phase must be reachable with current dependencies and authorization. A failed P12 opens P13. A repair returns to P12. For review/acceptance correction, reopen affected work and invalidate downstream evidence. P18 success also requires PASS evaluation and no blockers.

Record evidence mode, current phase, approvals, scope, base SHA, HEAD, attempts and next action in the canonical generation. The projection is a view. Historical statuses with invalidated evidence cannot satisfy a dependency. See [state rules](../../harness/workflows/state.md), [phase conditions](../../harness/workflows/sdlc.md) and [checkpoint details](../03-agent-engineering/checkpoint-and-recovery.md).

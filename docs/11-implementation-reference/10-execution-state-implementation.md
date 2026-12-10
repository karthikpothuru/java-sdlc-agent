# Execution-state implementation

````markdown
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
````

Each canonical generation has one row for every P01–P18. The row's status is separate from validity of its evidence. If inputs change, the prior status remains historical and the evidence is marked invalidated. Reopen only after the phase is eligible. PASSED describes a check; COMPLETED describes a deliverable or finished activity.

| Value | Interpretation |
|---|---|
| `live`, `rehearsal`, `simulated`, `static` | Evidence mode. The new manual's sample files use simulated. |
| Branch, base, HEAD and evidence revision | Reconcile actual ref, current dirty files and build inputs. HEAD alone may not identify output. |
| Scope revision and approval references | Current operator decision governs exact action, scope and target. |
| Attempt count | Monotonic count across corrective edits, including uncertain consumed attempts. |
| Active phase/disposition and next action | Derive from actual exits and conditional rules. Never advance only because a stored string says to. |
| `09-execution-state.md` | Projection of the selected canonical generation. Repair a stale view only after chain and actual repository verification. |

[Canonical state source](../12-source-walkthrough/workflows/state.md) · [09 source](../12-source-walkthrough/memory/templates/execution-state.md) · [Complete generation template](../12-source-walkthrough/memory/templates/checkpoint.md).

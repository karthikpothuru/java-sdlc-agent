# Workflow state and transitions

The [controller](controller.md#run-state-and-stops) defines execution-wide states separately from these phase transitions. Refresh invalidation follows the [Jira revision procedure](jira-retrieval.md#resume-and-refresh).

The orchestrator writes one phase row per ID in each [checkpoint](../memory/checkpoints.md) and refreshes the [09 state projection](../templates/execution-state.md). Record mode (live, rehearsal, simulated, or static), current phase, planned next action, base SHA, branch, scope revision, retry counter and evidence. An execution is successful only when P18 is completed, mandatory phases have satisfied exits, the evaluation is PASS and no blockers remain.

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

Use PASSED for checks and COMPLETED for deliverable-producing phases. Keep prior events append-only. Invalidate affected exit evidence and transitive dependents as soon as scope or inputs change, recording reason, affected phases and superseding evidence. An invalidated row retains its previous status for history and cannot satisfy dependencies. Move it to IN_PROGRESS only when actually reentered with prerequisites. Evaluate conditional transitions including the P12/P13 repair loop, P08 reapproval and P09 branch reconciliation under the [phase table](sdlc.md).

The earliest eligible incomplete phase is the first reachable phase whose current exit is absent or invalidated and whose dependencies and approvals are current. Apply the documented P13 repair edge on observed P12 failure, and resume an active unresolved operation through reconciliation before selecting any next action. Keep waiting or blocked rows in place until the blocker is resolved. When P18 already has a valid exit, report the recorded disposition without replay. Never advance from a stored next-action field alone.

Write an interim report at a pause or interruption. If the operator closes a halted run or recovery is exhausted, write 17 with the final FAILED or BLOCKED disposition and record which phases never qualified to run. This reporting action does not advance P18. A completed P17 evaluation of FAIL or REVIEW_REQUIRED proceeds to P18 for final reporting with a non-successful outcome.

```mermaid
stateDiagram-v2
  [*] --> NOT_STARTED
  NOT_STARTED --> IN_PROGRESS
  NOT_STARTED --> SKIPPED
  IN_PROGRESS --> WAITING_FOR_APPROVAL
  WAITING_FOR_APPROVAL --> IN_PROGRESS
  WAITING_FOR_APPROVAL --> BLOCKED
  IN_PROGRESS --> PASSED
  IN_PROGRESS --> COMPLETED
  IN_PROGRESS --> FAILED
  IN_PROGRESS --> BLOCKED
  IN_PROGRESS --> SKIPPED
  FAILED --> IN_PROGRESS
  FAILED --> BLOCKED
  BLOCKED --> IN_PROGRESS
  PASSED --> IN_PROGRESS
  COMPLETED --> IN_PROGRESS
  SKIPPED --> IN_PROGRESS
```

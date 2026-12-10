# State management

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

This graph depicts the instruction-driven status rules. A separate evidence-invalidated marker can prevent a completed phase from satisfying dependencies before it is reentered.

The orchestrator stores 18 phase rows, scope and evidence revision, branch, HEAD, approval references, repair count and unresolved operation in each validated generation. Artifact 09 projects the selected checkpoint and may lag after interruption. The phase table defines conditions and exits, while the state table defines valid edges. Example a changed test after P12 invalidates the accepted test evidence and dependent review/acceptance. Return the affected dependency to IN_PROGRESS only on eligible reentry.

Allowed evidence modes are live, rehearsal, simulated and static. The live Phase 4 trial surfaced mode and time-field drift. See [canonical transition rules](../../harness/workflows/state.md), [state view](../../harness/templates/execution-state.md) and [known issues](../08-maintenance/known-issues.md).

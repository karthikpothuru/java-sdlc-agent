# Failure recovery

Recover an interrupted operation differently from an observed failure. For interruption, check whether the postcondition already holds before any repeat. For observed failure, classify scope, verify approval and spend a supported repair attempt before editing. The default maximum is three automatic corrective edits across the entire execution.

| Situation | Reconcile | Next |
|---|---|---|
| Old terminal invocation still running | Identify exact command and process from authorized evidence | Observe completion or pause. Avoid a competing build. |
| Verified existing effect | Match actual file/branch/report to the intent | Record original outcome and proceed to the next eligible action. |
| Absent or inconclusive effect | Verify pre-state, stop old writer/process, renew approval if necessary | Retry only safely with a new linked intent or block. |
| Stale approval or new scope | Invalidate decision and dependent evidence | Reopen earliest affected planning phase and P08. |
| Required build/test failure | First diagnostic with exact revision and report | Repair through P13 within scope, then run fresh verification. |
| Exhausted budget or unclear ownership | Preserve prior work and trusted evidence | Write interim report if ledger is safe. |

See [resume policy](../../harness/recovery/resume.md), [repair walkthrough](../10-walkthrough/failed-test-execution.md) and [resumption walkthrough](../10-walkthrough/interrupted-execution.md).

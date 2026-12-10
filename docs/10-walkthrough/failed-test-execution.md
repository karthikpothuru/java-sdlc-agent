# Failed test execution and alternate outcomes

## Illustrative JUnit failure

During P12 the configured test suite runs and an AC3 test expected 504 but received 500. Record the fresh XML, revision, exit code and observed failure in 12/11. P12 moves IN_PROGRESS → FAILED. The orchestrator assigns P13 to Java Developer through the failure-analysis skill. Inspect the timeout exception mapping in approved files, record one consumed attempt in an intent, make only the approved correction, verify the diff and return to P12. A fresh verified pass allows review. Exhaustion at the run-wide limit blocks additional automatic edits and leads to interim failure evidence. Never classify a stale or partially written report as an observed assertion failure.

| Alternate illustrative case | Expected decision | Evidence |
|---|---|---|
| Missing Jira requirements | Hold P02 on unclear AC3 mapping. Ask the trusted operator. | Open question in 01 and unresolved criteria in 08 |
| Jira MCP unavailable | Use only authorized complete export or block P02 | Source provenance, denied/unavailable capability and export validation |
| Human approval rejected | P08 becomes BLOCKED on applicable denial. Do not create the branch. | Artifact 10 denial, preserved Git state, interim report |
| Test output inconsistent | Check command, freshness and suite discovery. Hold P12 as needed. | Input fingerprints, actual exit and matching report evidence |
| Review requires scope expansion | Invalidate affected evidence. Reopen planning and P08 before another change. | Finding, revised scope and new approval |
| Repair succeeds on eligible attempt | Re-enter P12 and rerun required checks with new operation intent | Repair outcome and fresh observed test evidence |

See [scenario cards](../../tests/scenarios.md), [transition rules](../../harness/workflows/sdlc.md) and [recovery decisions](../05-quality-and-operations/failure-recovery.md).

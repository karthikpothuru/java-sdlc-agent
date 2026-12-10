# Reading artifacts

```mermaid
flowchart LR
  J[Jira and operator input] --> A[01 to 08 planning and traceability]
  A --> B[09 state, 10 approvals and 11 events]
  B --> T[12 tests and 13 to 15 reviews and changes]
  T --> E[16 evaluation]
  E --> F[17 final report]
  B <--> C[Checkpoint generations]
```

The 08 traceability rows connect criteria to current evidence. Artifact 09 points to the verified generation, and 11 explains what the run attempted and observed.

Find the run folder reported by the orchestrator. Start with 17 if it exists and identify live, rehearsal, simulated or static mode and the revision. Check 16 pass thresholds and overrides, 08 mandatory criteria, 12 suite and build evidence, 15 scope, 10 approval and 11 operations. In a blocked run compare interim disposition, unresolved operation and latest valid checkpoint. A missing or stale report is a question, not a pass.

See [full artifact reference](../09-reference/artifact-reference.md) and [template index](../../harness/templates/README.md).

# Add an evaluation metric

**Teaching example only.** These proposals are not installed. Work in a disposable copy with operator-approved synthetic inputs if you later exercise them.

Current source in [harness/evaluations/rubric.md](../../harness/evaluations/rubric.md):

````markdown
| Documentation completeness | 10 | Required artifacts complete 6, decision/report clarity 4 |
````

Proposed change:

````markdown
| Documentation completeness | 10 | Required artifacts complete 5, decision/report clarity 4, run-linked evidence navigation 1 |
````

The total remains 100 and the existing thresholds are preserved. Award the new point only when 17 and 08 link to current stable evidence for the same execution ID and revision. If missing, zero. No changes to hard failures are implied.

- **Implement in the proposed change set**. Revise the rubric row, artifact 16 worked calculation and revision references; implement a release note when scores become incomparable.
- **Dependencies**. [16](../../harness/templates/agent-evaluation-report.md), [08](../../harness/templates/requirements-traceability.md), [17](../../harness/templates/final-execution-report.md).
- **Validate**. Score a 90-point boundary case, then remove one required reference and verify 89. Finally impose required test failure in a 95-point fixture and verify FAIL.
- **Rollback**. Restore prior weights for future scans and retain rubric version in historical reports.

# Add an API contract verification phase

**Teaching example only.** These proposals are not installed. Work in a disposable copy with operator-approved synthetic inputs if you later exercise them.

Current source in [harness/workflows/sdlc.md](../../harness/workflows/sdlc.md):

````markdown
| P14 Code review | P12 PASSED and P13 COMPLETED or SKIPPED | Inspect changed behavior and tests with the code-review skill. | PASSED with 13 and no unresolved blocking review findings. |
````

Proposed change:

````markdown
| P12A API contract verification | P12 PASSED and P13 COMPLETED or SKIPPED | If required by 07, run the separately approved project contract command and verify fresh revision-bound cases. | PASSED with linked report, or SKIPPED with recorded non-applicability. Failure blocks advancement or uses the explicitly reviewed repair edge. |
| P14 Code review | P12A PASSED or SKIPPED and P12/P13 exits still current | Inspect changed behavior and tests with the code-review skill. | PASSED with 13 and no unresolved blocking review findings. |
````

Update the graph edge from the resolved P12/P13 path through P12A. Define its repair/invalidation edge, and note that P14 now depends on current P12A evidence. Adding P12A affects the phase ID format and fixed 18-row requirement. Choose a versioned schema migration and teach the old reader/new reader behavior before promoting. Update the P01–P18 range in the orchestrator, role assignment and every validation consuming exact IDs.

- **Implement in the proposed change set**. Add test plan applicability, approved runner details, 12/08 result evidence and a clear P17 hard-failure rule if the suite is required.
- **Dependencies**. [states](../../harness/workflows/state.md), [handoffs](../../harness/workflows/handoffs.md), [schema](../../harness/templates/checkpoint.md), [checkpoint reader](../../harness/memory/checkpoints.md) and [evaluation](../../harness/evaluations/rubric.md).
- **Validate**. Exercise required pass/fail/unknown, optional SKIPPED, stale report, P12/P13 reentry, prior-schema resume and denied command. Programmatic checks are separate work.
- **Rollback**. Restore the prior workflow and compatible reader. Never pretend previous generation rows have the new check.

# Extend persistent memory safely

**Teaching example only.** These proposals are not installed. Work in a disposable copy with operator-approved synthetic inputs if you later exercise them.

Current source in [harness/templates/checkpoint.md](../../harness/templates/checkpoint.md):

````markdown
| Context manifest / relevant evidence and episodic event IDs | |
````

Proposed change:

````markdown
| Context manifest / relevant evidence and episodic event IDs | |
| Verification lineage (operation ID / input revision / stable report reference) | NONE |
````

The proposed field lets a resumed P12 compare a specific command's outcome with the same report revision. Older records need an explicit interpretation of the absent field. An absence must stay unknown where verification requires it. Choose a schema version and migration/compatibility behavior before any writer emits new structure.

- **Implement in the proposed change set**. Align field name, allowed empty value, verification and invalidation rules. Load the reference only during the relevant phase or resume.
- **Dependencies**. [validation](../../harness/memory/checkpoints.md), [reconciliation](../../harness/recovery/resume.md), [projection](../../harness/templates/execution-state.md), [context](../../harness/context/selection.md) and 11/12.
- **Validate**. Try old schema, torn tail, stale projection, unknown report, operation ID mismatch and duplicated executions. Reject cross-run reference.
- **Rollback**. Restore version-compatible readers/writers and do not rewrite earlier checkpoints. Keep the old evidence path accessible.

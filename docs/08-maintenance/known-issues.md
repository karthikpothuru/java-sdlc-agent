# Known issues

| Issue | Evidence | Impact | Recommended correction |
|---|---|---|---|
| Workspace boundary was reported breached in a bounded live development chat | [Phase 4 evidence](../../artifacts/phase4-live-validation-20261208.md) and incident in the DEV journal | Instruction-only containment may fail despite root pinning | Enforce runtime workspace scope with path-resolving deny checks and retest alternate workspaces |
| Live checkpoints used noncanonical evidence mode and reused timestamps | [Phase 4 evidence](../../artifacts/phase4-live-validation-20261208.md) and [documented modes](../../harness/workflows/state.md) | Weak schema consistency and chronology | Validate enum, schema and observed timestamps programmatically or through independent checks |
| Legacy and schema-v1 runs differ | [Earlier end-to-end evidence](../../PROJECT-STATUS.md) and [legacy recovery rule](../../harness/memory/checkpoints.md) | A legacy 09 cannot initialize a new chain | Document supported recovery/migration before accepting old state |
| Missing runtime proof for Jira MCP, native read-only delegation and stale-report recovery | [Status](../../PROJECT-STATUS.md) and [runtime test plan](../../tests/runtime-checklist.md) | Treat these paths as unverified | Capture approved synthetic integration and denial/recovery evidence |
| Host support changes by client and release | [Compatibility notes](../compatibility.md) | Profile, prompt, skills and subagent discovery may differ | Keep explicit fallback paths and qualify each version |

Both installed sandbox copies lack the companion `docs/installation.md` and `tests/static-validation.md` targets referenced by profiles, tool configuration and AGENTS.md. The historical fixture also lacks the `docs/compatibility.md` target referenced by its architecture overview. This yields 23 unresolved link instances across preserved sandbox Markdown. Use the [installation checklist](../06-user-guide/installation-guide.md) to verify companion targets in a new installation. Existing sandbox records were preserved.

The [documentation validation status](../DOCUMENTATION-STATUS.md) distinguishes implementation findings from corrected manual defects.

# Data privacy

Storage is local and scoped to a validated Jira key and execution ID. Before writing, classify and minimize the record, redact sensitive arguments and values, and store evidence references instead of copying verbose content. Never store credentials, hidden reasoning, environment dumps or unnecessary customer and personal details.

| Record | Minimum useful content | Retention responsibility |
|---|---|---|
| Jira snapshot | Authorized provenance, issue key and sanitized requirement excerpts | Jira owner and project policy |
| Approvals and checkpoints | Actor, scope revision, decision reference, operation, state and observed effect | Run owner keeps evidence needed for active recovery and holds |
| Logs and reports | Narrow evidence paths, sanitized diagnostic and observed counts | Approved local owner follows expiry/archival policy |
| Semantic context | Reviewed conventions or architecture references by revision | Project owner reviews before reuse |

If retention is unresolved, keep local only and ask the data owner. Do not prune a live chain or share artifacts without authorization. If a suspect record appears, stop relying on it, preserve evidence and report a sanitized reference. See [retention controls](../../harness/memory/model.md#retention-and-sensitive-data) and [project policy inputs](../../configuration/project-config.md).

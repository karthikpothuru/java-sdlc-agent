# Memory extension guide

Start with [memory classes](../../harness/memory/model.md), [checkpoint validation](../../harness/memory/checkpoints.md), [context](../../harness/context/selection.md), [resume](../../harness/recovery/resume.md) and [schema](../../harness/templates/checkpoint.md). Identify writer, trust, run scope, retention, selection and invalidation before adding a field or class.

Example add an evidence-reference field for test lineage. Before, P12 links only its latest report. After, it keeps invocation ID and input fingerprint alongside the stable report reference. Version the schema if the shape changes, define old-generation reading and mixed-chain handling, and test a stale projection, missing tail, mixed Jira IDs, torn writes and stale approvals. Roll back reader/writer changes together and preserve historical checkpoints. Markdown still has no locking or guaranteed persistence. See [memory scenarios](../../tests/scenarios.md).

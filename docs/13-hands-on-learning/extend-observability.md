# Add a verified operation event

**Teaching example only.** These proposals are not installed. Work in a disposable copy with operator-approved synthetic inputs if you later exercise them.

Current source in [harness/observability/evidence.md](../../harness/observability/evidence.md):

````markdown
Write an execution event at start, phase transitions, approval decisions, observed errors, tool intents/outcomes and completion. Include execution and Jira IDs, session ID when visible, UTC start/end, role, phase, status and relevant artifact references. Record tools and redacted commands, approved scope, access/modification paths, exit code or tool result, report data and current-revision identity. Use actual records only. Mark unavailable fields explicitly.
````

Proposed change:

````markdown
Write an execution event when a pending invocation is independently observed to have finished during recovery. Record the original operation ID, result evidence, observation time/source and recovery generation. If time or status is unknown, state unknown.
````

- **Implement in the proposed change set**. Update the 11/operation log schema and event producer in recovery. Keep RECOVERY distinct from INTENT and OUTCOME, preserving monotonic IDs and the actual effect's operation ID.
- **Dependencies**. [11](../../harness/templates/execution-log.md), [tool log](../../harness/templates/tool-execution-log.md), [recovery](../../harness/recovery/resume.md), [checkpoint references](../../harness/memory/checkpoints.md).
- **Validate**. Test one observation, a gap without proof, stale timestamp and duplicate event. Check redaction excludes raw environment and payloads.
- **Rollback**. Revert consumers and emitters together, preserving older events as historical rather than rewriting the chain.

Actual automatic telemetry would need separately instrumented controls. An extra Markdown event does not provide automatic capture, accurate clock or tamper resistance.

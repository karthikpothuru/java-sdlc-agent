# Observability architecture

```mermaid
flowchart LR
  A[Operator and role decisions] --> L[Run journal and approval register]
  T[Actual tool outcomes] --> L
  T --> Q[Test and change evidence]
  L --> S[Checkpoint chain and 09 view]
  Q --> R[Evaluation and final report]
  S --> R
```

Record stable identifiers and actual observed evidence at the source. Summaries point to structured artifacts and preserve unknowns.

All record locations below are relative to the selected run folder and use Markdown templates. Roles and tools supply observed evidence or proposed artifact content. The orchestrator verifies and writes the shared run artifacts. Preserve execution ID, phase, source, UTC when observed and provenance.

| Event | Event source | Actual template | Destination | Expected evidence | Limitation |
|---|---|---|---|---|---|
| Startup, phase entry/exit, operation intent/outcome | Operator, orchestrator, actual tool | [execution-log](../../harness/templates/execution-log.md) | Run journal 11 | Phase, generation, UTC, event/operation ID and actual postcondition | Manual capture; interruption can leave uncertain outcome |
| Role invocation and handoff | Orchestrator/specialist | [agent-activity-log](../../harness/templates/agent-activity-log.md) | Supplement | Role, phase, scope, handoff mode and returned evidence | Native delegation only if observed |
| Terminal or connector call | Actual launched tool and orchestrator | [tool-execution-log](../../harness/templates/tool-execution-log.md) | Supplement | Redacted command/parameters, status, timing if observed, evidence path | No guaranteed telemetry |
| Error and blocker | Tool, reviewer or orchestrator | [error-register](../../harness/templates/error-register.md) | Supplement | Concise diagnostic, category, impact and next decision | Never copy raw sensitive payload |
| Approvals | Trusted operator | [approval-register](../../harness/templates/approval-register.md) | Artifact 10 | Decision, actor, scope, expiry, revocation and evidence | Claims still require independent validation |
| Repair | Development and orchestrator | [failure-history](../../harness/templates/failure-history.md) | Supplement | Attempt, diagnosis, before/after diff and retry outcome | Counter depends on intent persistence |
| Build and tests | Maven/Gradle / JUnit | [test-execution-report](../../harness/templates/test-execution-report.md) | Artifact 12 | Exit, suite counts, report freshness and input fingerprint | Missing reports do not prove passing |
| Evaluation | Evaluation Specialist | [agent-evaluation-report](../../harness/templates/agent-evaluation-report.md) | Artifact 16 | Hard failures, rationale, scores and verdict | Model judgment varies |
| Pause or completion | Reporting Specialist and orchestrator | [session-summary](../../harness/templates/session-summary.md) | Supplement; final report 17 | Unresolved intent, phase/status, checkpoint and working-tree disposition | Local only and redacted |

The package does not capture tokens, latency, costs or distributed traces. A future OpenTelemetry integration would need a supported instrumented adapter, a redacted event schema, access controls and tests for correlation, gaps and retries. [OpenTelemetry instrumentation](https://opentelemetry.io/docs/concepts/instrumentation/) · [Evidence policy](../../harness/observability/evidence.md) · [Final report](../../harness/templates/final-execution-report.md)

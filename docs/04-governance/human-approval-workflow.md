# Human approval workflow

```mermaid
flowchart TD
  Plan[Reviewed requirements, design and test plan] --> Gate[Present scope revision, branch, base SHA and commands]
  Gate --> Decision{Operator decision}
  Decision -->|Pending| Wait[WAITING_FOR_APPROVAL and interim evidence]
  Decision -->|Denied| Block[BLOCKED and no operation]
  Decision -->|Approved| Record[Register exact operation and authority]
  Record --> Recheck{Scope, branch and base still match}
  Recheck -->|No| Gate
  Recheck -->|Yes| Intent[Persist and verify intent]
  Intent --> Consent{Client tool consent where applicable}
  Consent -->|Allowed or not required| Effect[Execute and record observed result]
  Consent -->|Denied| Stop[Stop effect and record denial]
```

At P08 the orchestrator checks bounded follow-on work against [upfront authorization](../../harness/policies/upfront-authorization.md). The operator decides only for uncovered operations. The orchestrator verifies the intent and current preconditions before invoking an effect. Client denial blocks the operation even if the operator approved its business scope.

Bind decisions to actor, UTC, execution ID, scope revision, operation, exact branch/base, paths/commands and expiry or revocation where applicable. Use artifact 10 to record APPROVED, DENIED, PENDING or INVALIDATED. Preserve prior decisions and independently verify their applicability after a restart.

Example: approve source and test paths separately, and approve the focused and full build commands as applicable. Dependency or database changes require their own decision. Push, merge, deploy, Jira updates and destructive actions are outside the normal sequence. See [approval gates](../../harness/policies/governance.md) and [approval template](../../harness/templates/approval-register.md).

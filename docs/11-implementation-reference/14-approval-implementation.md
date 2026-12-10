# Approval implementation

Ownership is deliberately split. The operator grants business authorization, the orchestrator verifies and records it, and the configured client may require tool consent. Decisions bind the execution ID, scope revision, exact action and target, actor/UTC, base/branch, applicable paths or command and expiry/revocation where relevant.

````markdown
Record story key, execution ID, phase, authoring role, evidence mode and UTC timestamp. Mark unknown values explicitly.

## Record

Use APPROVED, DENIED, PENDING or INVALIDATED. Preserve authorization evidence and its exact scope. Include expiry or revocation when applicable and any invalidation reason. Bind each approval to the execution ID in the identity section. Reference the trusted operator decision without copying sensitive payloads. On resume, independently validate the decision and its current applicability.

| ID | Scope revision | Operation and target | Base SHA and branch | Paths/commands | Actor, UTC and expiry if applicable | Decision and evidence |
|---|---|---|---|---|---|---|

````

P08 presents current plans and scope. A pending decision holds progress; a denial or invalidation blocks. Before P09 validate initial clean status and exact base SHA. Before P10/P11 compare exact source/test paths. P12 uses approved commands and tested revision; a dependency, schema or external action is separately authorized. In resume, a stored APPROVED string is only a record. Independently verify the trusted decision and applicability before any effect. Changed scope or base can require P08 again.

[Approval policy source](../12-source-walkthrough/policies/governance.md) · [Register source](../12-source-walkthrough/policies/templates/approval-register.md) · [approval change exercise](../13-hands-on-learning/introduce-guardrail.md).

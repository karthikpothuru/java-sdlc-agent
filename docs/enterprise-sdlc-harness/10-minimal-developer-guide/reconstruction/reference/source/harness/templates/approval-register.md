# Approval decisions and expiry

## Identity

Record story key, execution ID, phase, authoring role, evidence mode and UTC timestamp. Mark unknown values explicitly.

## Record

Use APPROVED, DENIED, PENDING or INVALIDATED. Preserve authorization evidence and its exact scope. Include expiry or revocation when applicable and any invalidation reason. Bind each approval to the execution ID in the identity section. Reference the trusted operator decision without copying sensitive payloads. On resume, independently validate the decision and its current applicability.

| ID | Scope revision | Operation and target | Base SHA and branch | Paths/commands | Actor, UTC and expiry if applicable | Decision and evidence |
|---|---|---|---|---|---|---|

For an upfront decision record the [authorization envelope and actual plan match](../policies/upfront-authorization.md), including the selected requirements revision and any uncovered operations.

For a personal Jira decision reference the [profile authorization](jira-profile-authorization.md), its expiry and exact operation scope. Record it separately from the P08 envelope and PostgreSQL approvals.

## Disposition

Summarize observed outcome, unresolved items and the next permitted action. Link supporting evidence.

# Execution state and next eligible action

This is the latest verified checkpoint projection (`09-execution-state.md`). Follow [checkpoint selection](../memory/checkpoints.md) for recovery.

## Identity

Record story key, execution ID, phase, authoring role, evidence mode and UTC timestamp. Mark unknown values explicitly.

## Record

Record selected checkpoint generation and link, run mode, repository root, Jira source, client/session if visible, approved ref and SHA, branch and observed HEAD, working-tree/index evidence, current phase, scope revision, approvals, retries used/limit, context manifest and evidence revision. Project exactly one row per phase P01–P18. Capture invalidated exits, pending operation, modified paths and next eligible action.

| Phase ID | Status | Started UTC | Ended UTC | Approval/intent | Evidence and next action |
|---|---|---|---|---|---|

Project the current [schema 2 fields](../memory/controller-state.md) when applicable. Include the [governance binding](../memory/controller-state.md#governance-profile-binding) for profile-aware runs. Keep execution mode and evidence mode distinct.

## Disposition

Summarize observed outcome, unresolved items and the next permitted action. Link supporting evidence.

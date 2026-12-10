# Introduce a guardrail and adjust approvals and retries

**Teaching example only.** These proposals are not installed. Work in a disposable copy with operator-approved synthetic inputs if you later exercise them.

## Add an explicit outbound destination check

Current source in [harness/guardrails/checklist.md](../../harness/guardrails/checklist.md):

````markdown
Before tools, confirm scope, workspace trust, resolved paths, permitted tool/command, data classification and outbound destinations. Before an operation with side effects, verify applicable approval ID, scope revision and current branch/HEAD, then verify its [persisted intent](../memory/checkpoints.md). Review false-success risks after builds, including skipped suites, stale reports and partial output. At a blocker, preserve user work, persist observed evidence, and state the smallest decision or remediation needed. Use [policy](../policies/governance.md) for gate rules and [recovery](../recovery/resume.md) for reconciliation.
````

Proposed change:

````markdown
Before an approved outbound integration test, verify the actual destination matches the authorized test endpoint and its environment. If it cannot be verified, block the invocation and record a redacted destination reference.
````

Place the additional sentence next to existing preflight checks. Bind it in governance and tool configuration. Use approved network and identity controls where enforcement is required. Document redacted diagnostic and denial fixtures.

## Change an approval gate

Current source in [harness/policies/governance.md](../../harness/policies/governance.md):

````markdown
| Dependencies or database schemas | Separate explicit approval naming artifacts, versions or migrations and compatibility/rollback impact. |
````

Proposed change:

````markdown
| Dependencies or database schemas | Separate explicit approval naming exact artifacts, versions or migrations, compatible rollback, and the approved scope revision. Pause if observed versions or migration targets differ. |
````

Update the P08 handoff and approval register guidance to capture the matching fields. Reconcile existing decisions before activating the changed rule for a run.

## Lower the retry limit

Current source in [configuration/project-config.md](../../configuration/project-config.md):

````markdown
| Repair | Up to three automatic attempts by default, lower if enterprise requires |
````

Proposed change:

````markdown
| Repair | Project maximum is two automatic corrective edits for newly approved executions. Retain current consumed attempts on resume. |
````

- **Implement in the proposed change set**. Use the project limit within the governance ceiling. Consider compatibility when changing approved active runs. Keep P13 counter, checkpoint intent/outcome and evaluator consistency.
- **Dependencies**. [P08/P13](../../harness/workflows/sdlc.md), [10](../../harness/templates/approval-register.md), [counter](../../harness/memory/checkpoints.md) and [policy](../../harness/policies/governance.md).
- **Validate**. Test destination denial, dependency mismatch, stale approval, attempt two at the new limit and interrupted repair. Check actual tool policy where available.
- **Rollback**. Restore the reviewed rules with change approval. Preserve previous counters, decisions and observed results.

# Workflow implementation and transitions

The meaningful rule is the phase table, not the diagram. Each row includes entry, action and evidence required for exit. State statuses represent checks, work, blockers or conditional omission. The orchestrator applies the additional lifecycle around every operation.

````markdown
| ID and phase | Entry | Action | Exit and required evidence |
|---|---|---|---|
| P01 Initialization | User requests execution and supplies story key. The authorized run ledger is bootstrapped. | Verify project root, config, tools, storage, Git, JDK/build discovery and authorization with [capability checks](../tools/capabilities.md). | PASSED with sanitized configuration, capability outcomes and retention policy or pending owner decision. |
| P02 Requirements | P01 PASSED | Run [Jira retrieval](jira-retrieval.md) as the first story stage. Normalize requirements, criteria and Definition of Done. | COMPLETED with a verified selected revision, retrieval receipts, 01 and initial 08. Retrieval failure or unresolved mandatory gaps block downstream phases. |
| P03 Repository | P02 COMPLETED | Inspect Git identity, approved base, build manifests, bounded source and tests. Verify actual product and modules align with Jira and approved scope. | COMPLETED with 02, alignment evidence, pinned base SHA and worktree snapshot. |
| P04 Impact | P03 COMPLETED | Trace criteria to modules, APIs, data, consumers and tests. | COMPLETED with 03 and scope boundaries. |
| P05 Architecture | P04 COMPLETED | Create HLD and LLD with interfaces, errors, compatibility and data decisions. | COMPLETED with 04, 05 and design links in 08. |
| P06 Development planning | P05 COMPLETED | Order changes, declare exact paths or bounded path patterns and identify separate approval gates. | COMPLETED with 06 and scope revision. |
| P07 Test planning | P06 COMPLETED | Use the Testing role to identify normal, boundary, invalid and regression cases. Match each criterion to test IDs, test fixtures, runner, report paths and planned test/build commands. Identify authorized manual evidence for criteria that need it. | COMPLETED with 07 and test IDs in 08. |
| P08 Human approval | P07 COMPLETED | Match the actual plan to trusted upfront authorization and record the result. Ask only for uncovered operations. | PASSED with 10 and valid approval for P09–P12. Pause when a separate decision is pending. |
| P09 Branch creation | P08 PASSED and branch scope rechecked | For first creation, verify clean Git status and exact base SHA, then create and switch to the approved feature branch, checkpointing each operation if executed separately. After reopening or interruption, use the resume procedure to reconcile a branch this run already created. | COMPLETED with pre/post status, branch and HEAD, or reconciled prior branch outcome. |
| P10 Implementation | P09 COMPLETED and source gate valid | Implement approved changes and review interim diff against scope. | COMPLETED with diff inventory and criterion mapping in 15 and 08. |
| P11 JUnit generation | P10 COMPLETED and test edits approved | Add or update tests for the planned scenarios without weakening existing assertions. | COMPLETED with test symbols, files and 08 links. |
| P12 Test execution | P11 COMPLETED or P13 completed a repair | Run approved focused JUnit checks and required build. | PASSED with 12 and fresh report counts. FAILED with observed failure opens P13. |
| P13 Failure and repair | P12 FAILED, or P12 PASSED with no repair needed | Classify the failure, request any new approvals, and apply one scoped repair per iteration. A fresh P12 failure reopens P13 and retains all earlier attempt records. | COMPLETED per repair with before/after diff and retry record, then return to P12. SKIPPED only on first-pass success. |
| P14 Code review | P12 PASSED and P13 COMPLETED or SKIPPED | Inspect changed behavior and tests with the code-review skill. | PASSED with 13 and no unresolved blocking review findings. |
| P15 Security review | P14 PASSED | Inspect changed trust boundaries and security controls with the security-review skill. | PASSED with 14 and no unresolved blocking findings. |
| P16 Acceptance | P15 PASSED | Verify each mandatory criterion against observed behavior and current revision evidence. | PASSED with 08 complete. Block or fail if criteria remain unresolved. |
| P17 Evaluation | P16 PASSED | Apply hard failures and score the run against evidence. | COMPLETED with 16 and outcome. For halted runs use an interim evaluation without advancing P17. |
| P18 Final reporting | P17 COMPLETED | Reconcile artifact index, code changes, branch, build/test outcomes and evaluation. | COMPLETED with 15, 17 and overall outcome. |
````

Sequential dependencies are generally forward edges. P08 gates approval. P12 failure opens P13, and a governed repair returns to P12. First-pass success may skip P13. Downstream dependent evidence is invalidated on change. A completed phase cannot reenter without the permitted transition and required invalidation or changed skip condition.

~~~text
Conceptual interpretation only
validate current generation against actual repository and approval
for each currently eligible phase:
    record phase entry and minimal context
    for each authorized effect:
        persist intent, verify read-back and check pre-state again
        observe actual effect and record outcome, or pause if uncertain
    verify exit evidence and current revision
    persist phase disposition and choose the next eligible edge
~~~

This pseudocode explains the contract. The repository ships neither an execution engine nor Copilot's internal algorithm. See [workflow source](../12-source-walkthrough/workflows/sdlc.md), [state transition source](../12-source-walkthrough/workflows/state.md), [role handoff source](../12-source-walkthrough/workflows/handoffs.md) and [full phase trace](20-complete-execution-trace.md) for role, evidence, context and failure paths.

# Context engineering implementation

````markdown
Pin the [workspace boundary](../tools/workspace-boundary.md). At each phase entry rebuild a minimal context manifest from the validated checkpoint and current repository evidence. Rebuild it again on resume or invalidation. Read eligible references in priority order and resolve paths under the pinned root.

| Priority | What to load |
|---|---|
| Required controls | Active workflow and governance rules, relevant skill, validated phase/dependency rows, current approval and scope, unresolved intents, blockers and repair budget. Keep these accessible throughout the action. |
| Required evidence | Directly relevant acceptance criteria, decisions, current revision and Git evidence, and postconditions or failure diagnostics for the current phase. Use scoped diff and report slices. |
| Supporting context | Applicable reviewed semantic references, bounded source callers/tests/config and relevant episodic events. Use revision or UTC and provenance. |
| Deferred | Unrelated source, raw historical logs, old reports, other run directories, and skills for inactive phases. Record useful pointers only. |
````

| Phase | Read first | Supporting context | Exclude / defer |
|---|---|---|---|
| P02 requirements | Workflow P02, valid source and story scope, relevant Jira/requirements skills | Sanitized description, dependency facts and original business decisions | Entire repo, credentials, unapproved Jira tools |
| P10 Java development | P09 exit, P08 source approval, current branch/diff, LLD/criteria, development skill | Affected source symbols, callers and project conventions | Unrelated story directories and full raw Jira history |
| P11 JUnit generation | Current source diff, test-path decision, 07 cases, 08, JUnit conventions | Relevant fixtures, neighboring tests and project runner | Unapproved test paths and stale suite results |
| P17 evaluation | P16 exit, current evidence-backed traceability and rubric | Scope/approval audit, reports, security findings and verified lineage | Old reports, unrelated source and raw logs |

Manifest fields capture why and how a reference was loaded. Reserve space for evidence and future checkpoint writes. Trim supporting inputs before required controls. Summaries keep revision and evidence references and cannot substitute for current authorization or verification. At suspected truncation, stop before effects, persist a valid pause if possible and hand off the same identity. Distraction from excessive context makes a model more likely to use obsolete state and miss a gate.

[Context selection source](../12-source-walkthrough/memory/selection.md) · [Manifest source](../12-source-walkthrough/memory/templates/context-manifest.md) · [Session summary source](../12-source-walkthrough/memory/templates/session-summary.md).

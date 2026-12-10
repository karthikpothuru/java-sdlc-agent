# Autonomous execution controller

The [SDLC Orchestrator](../../.github/agents/sdlc-orchestrator.agent.md) interprets this contract in the current Copilot Agent session. It owns the [P01–P18 workflow](sdlc.md), [phase transitions](state.md), [ledger](../memory/checkpoints.md) and [completion check](completion.md).

## Invocation and modes

Select the exact authorized canonical Git root before file access. Obtain the Jira key, source/site, repository identity, base ref, execution mode, scope/authorization and finite budget. On start resolve and pin the [governance profile](../policies/governance-profiles.md) before allocating a fresh run. On resume validate the persisted profile binding before recovery or dispatch. On resume require the exact key and execution ID, reconcile before selecting work and retain the persisted mode and consumed budget. Legacy invocations omitting the mode use STEP_BY_STEP. Mode is separate from evidence provenance (live, rehearsal, simulated or static). For an explicitly authorized development sandbox prefer AUTONOMOUS.

| Mode | Progression |
|---|---|
| AUTONOMOUS | Continue eligible phases in this invocation. Progress updates and successful exits never require continuation prompts. |
| STEP_BY_STEP | Process at most one eligible phase per invocation, then checkpoint PAUSED with STEP_BOUNDARY if work remains. Use explicit resume for the next phase. An earlier blocker or gate takes precedence. |
| READ_ONLY | Permit authorized reads and protected ledger/design reports through P07. No branch/worktree creation, application edits, builds or tests. Pause with READ_ONLY_SCOPE_COMPLETE after P07. Start a fresh run for delivery. |

## Controller loop

1. Load the governing policy and repository/tool boundaries. Select validated authoritative state and reconcile prior effects, actual Git, approvals and current evidence. Resolve discrepancies before new work.
2. Derive the next eligible phase from the phase table and transition rules, including P13 after a failed P12 and explicitly reopened dependencies. Validate preconditions, repository alignment, permission, current budgets, scope and the active governance binding. Check protected artifact storage.
3. Assemble phase-specific context. Load the specialist instructions and invoke only tools needed within actual runtime permission. Persist and reread entry, intent and budget reservation before each monitored dispatch. Confirm authorization and preconditions again just before dispatch.
4. Record observed results and linked evidence. Reconcile uncertainty before another dispatch. For a known recoverable outcome use the approved recovery edge and the bounded repair policy. Record phase exit, checkpoint and next eligible action.
5. If completion or a stop condition applies, persist its disposition and report evidence. Otherwise continue in this invocation according to mode. A host or user interruption can prevent any final write. On resume, record only the interruption and effects you can establish.

## Run state and stops

Run state is separate from phase rows. Begin INITIALIZED, then RUNNING on eligible phase entry. Move to RECOVERING for verified reconciliation or bounded repair and back to RUNNING when prerequisites hold. Any active state may enter a stop below. A resumable stop returns through RECOVERING only with an observed resolution and available budget. COMPLETED and CANCELLED are closed to execution. A closed FAILED run remains evidence; start another run. A failed attempt within an active run stays in the phase history.

| State | Stop reason examples and next action |
|---|---|
| WAITING_FOR_APPROVAL | AUTHORIZATION_REQUIRED or CLIENT_CONSENT_REQUIRED. Identify exact unresolved decision or consent and which operation waits. |
| PAUSED | STEP_BOUNDARY, READ_ONLY_SCOPE_COMPLETE, HOST_INTERRUPTED or BUDGET_EXHAUSTED. Preserve unresolved effects, next action and the bound that was reached. Resume an interrupted run from actual evidence. Budget extension requires an explicit scoped operator update and never resets counts. READ_ONLY scope completion has no next executable action. |
| BLOCKED | BUSINESS_BLOCKER, REPOSITORY_MISMATCH, UNSAFE_WORKTREE, UNVERIFIED_STATE, JIRA_RETRIEVAL_FAILED, GOVERNANCE_PROFILE_INVALID, GOVERNANCE_AUTHORIZATION_EXPIRED or TOOL_UNAVAILABLE. Record actual blocker, required resolution and earliest eligible action if known. |
| FAILED | COMPLETION_REJECTED or terminal observed execution failure. Preserve partial evidence and failed predicates. |
| CANCELLED | USER_CANCELLED. Stop dispatch and record what can be verified. |
| COMPLETED | COMPLETION_VERIFIED after P18 and the completion contract. Record evidence mode even for a full rehearsal. |

Record these fields in schema 2. If the ledger is untrustworthy, stop writes and report in chat. A visible runtime call limit or unavailable host can end the invocation before the controller can write or qualify. No background execution is provided.

## Budgets and repair

At bootstrap bind an absolute UTC deadline and maximum monitored dispatches with finite positive values approved for the run. After bootstrap, a monitored dispatch is an external Jira MCP call, Git mutation, application source/test edit or shell/build command initiated by the workflow, including read-only shell commands. Record minimum read-only root and storage preflight before bootstrap separately as observed setup calls. No Jira calls, Git writes, application edits or builds occur in preflight. Local evidence/file reads and ledger maintenance via native file tools are excluded from this limit. Reserve one monotonic dispatch slot in a verified intent before each call, even when its result is uncertain. A verification probe has its own intent, approved root and read-only command. Use its observed result for the subsequent action, avoiding recursive verification calls. Unresolved effects may be inspected with separately journaled reconciliation reads; retain the original unresolved effect ID until confirmed. Record observed tool calls separately from reservations. Ledger validation and reconciliation reads are allowed at a stop only through permitted native read tools or a specifically authorized read-only Git verification command with fresh budget. If time cannot be verified or further monitored calls would exceed the deadline or count, pause safely. Counts exclude invisible runtime internals.

For compile, JUnit, review and acceptance repairs, record failure category, changed paths, rationale and before/after evidence. Default ceiling is three per category and three total, with lower project limits allowed. Pause for exhausted corrective budget when another repair is needed. Verification of an already completed repair may continue within the execution budget. Consume before the first corrective edit of an attempt, verify non-completion before reissuing any uncertain operation, and rerun affected checks on the current revision. Jira transport retries use the independent retrieval limit and still consume monitored slots. Never weaken tests or criteria, or broaden scope automatically.

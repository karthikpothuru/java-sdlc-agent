# Recovery implementation

Verify the same canonical root, Jira key and execution ID before looking up state. Confirm the former writer stopped. Cross-check newest valid chain, unresolved effect, actual branch/HEAD/index/worktree, trusted approval and attempts. A prior message or fixture cannot establish that a pending build finished.

````markdown
# Recovery and resume

In a fresh Copilot chat, invoke the orchestrator or the [resume prompt](../../.github/prompts/resume-sdlc.prompt.md). Rebind native file tools to the operator-authorized canonical repository root before reading state. Apply the [workspace boundary](../tools/workspace-boundary.md) and [memory isolation rules](../memory/model.md) throughout.

1. Confirm the Jira key and exact execution ID. Locate only that run in the approved artifact root. Confirm the previous orchestrator writer has stopped. If ownership is disputed, pause without modifying that memory. Read the [validated checkpoint chain](../memory/checkpoints.md), then the referenced working context, approvals and relevant episodic records. Account for tail events and incomplete drafts. Repair a missing or stale 09 only after validating the chain and current evidence. If no trusted generation exists, preserve the records and request restoration or a separately authorized fresh execution.
2. Compare repository identity, expected branch, HEAD, approved base ref/SHA, index, staged and unstaged diffs and untracked files with the checkpoint and any pending postcondition. For pending P09 the expected postcondition can explain a branch change. Otherwise block an unexpected branch or unknown edit and preserve user work. Inspect linked worktree ownership when relevant. Never switch, reset, stash, stage or overwrite to force a match.
3. Verify each required approval against trusted operator evidence and actual current scope revision, operation/target, branch, base SHA, paths or command, actor, expiry and revocation where applicable. If the original authority cannot be independently confirmed or the scope has changed, stop the affected action and renew the approval. Follow [governance](../policies/governance.md). Record invalidations and reenter P08 when a workflow approval needs renewal.
4. Match pending or already-recorded operations to observed effects. Apply the table below. Preserve consumed corrective attempts, invalidate stale evidence and reopen affected phases through the [state contract](../workflows/state.md). If a prior effect is verified, record a recovered outcome using its original operation ID. Advance only when the phase exit and all dependencies are evidenced. Where a retry is eligible, use a new linked operation ID and commit its own intent.
5. Write and verify a RECOVERY checkpoint and refresh 09 after reconciliation. Rebuild the smallest [context manifest](../context/selection.md) and enter the earliest valid incomplete phase. When evidence remains ambiguous, persist a blocker and interim report if the ledger is trustworthy and writable. Otherwise keep suspect records intact and report the blocker in chat.
````

| Observation | Eligible response |
|---|---|
| Approved Java edit already present with exact verified diff | Adopt original effect, use the same operation ID, write recovery. Perform only separately authorized missing work. |
| JUnit process still running | Identify the old invocation and observe completion or pause. No competing run. |
| Exited process plus fresh matching report, unchanged revision and valid approval | Recover outcome under original ID, compare actual required suites. Continue with missing wider verification. |
| Missing exit, stale report, or ambiguous diff | Keep uncertainty. Establish actual evidence or stop; qualified safe retry has a new linked intent. |
| Stale approval or wrong branch | Invalidate and stop. Preserve work and obtain operator resolution rather than switching blindly. |

The live bounded JUnit trial used an externally launched focused command, debugger pause, Copilot Stop and a fresh chat. The same JVM completed and was adopted; broader P12 stayed open. That evidence does not qualify stale-report recovery or all current-schema phases. [Recovery source](../12-source-walkthrough/recovery/resume.md) · [observed trial](../../artifacts/phase4-live-validation-20261208.md) · [synthetic records](09-memory-implementation.md).

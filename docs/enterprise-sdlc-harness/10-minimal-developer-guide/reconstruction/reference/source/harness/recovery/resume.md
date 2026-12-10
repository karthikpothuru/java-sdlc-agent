# Recovery and resume

For schema 2 also reconcile [controller state](../memory/controller-state.md), elapsed budget, reservations and selected Jira evidence. Resume in the persisted [mode](../workflows/controller.md) and reuse verified Jira retrieval unless the operator requests refresh.

In a fresh Copilot chat, invoke the orchestrator or the [resume prompt](../../.github/prompts/resume-sdlc.prompt.md). Rebind native file tools to the operator-authorized canonical repository root before reading state. Apply the [workspace boundary](../tools/workspace-boundary.md) and [memory isolation rules](../memory/model.md) throughout.

1. Confirm the Jira key and exact execution ID. Locate only that run in the approved artifact root. Confirm the previous orchestrator writer has stopped. If ownership is disputed, pause without modifying that memory. Read the [validated checkpoint chain](../memory/checkpoints.md), then the referenced working context, approvals and relevant episodic records. Account for tail events and incomplete drafts. Validate the [pinned governance binding](../memory/controller-state.md#governance-profile-binding) and current operator authorization before recovery or refreshing 09. Repair a missing or stale 09 only after validating the chain and current evidence. If no trusted generation exists, preserve the records and request restoration or a separately authorized fresh execution.
2. Compare repository identity, expected branch, HEAD, approved base ref/SHA, index, staged and unstaged diffs and untracked files with the checkpoint and any pending postcondition. For pending P09 the expected postcondition can explain a branch change. Otherwise block an unexpected branch or unknown edit and preserve user work. Inspect linked worktree ownership when relevant. Never switch, reset, stash, stage or overwrite to force a match.
3. Verify each required approval against trusted operator evidence and actual current scope revision, operation/target, branch, base SHA, paths or command, actor, expiry and revocation where applicable. If the original authority cannot be independently confirmed or the scope has changed, stop the affected action and renew the approval. Follow [governance](../policies/governance.md). Record invalidations and reenter P08 when a workflow approval needs renewal.
4. Match pending or already-recorded operations to observed effects. Apply the table below. Preserve consumed corrective attempts, invalidate stale evidence and reopen affected phases through the [state contract](../workflows/state.md). If a prior effect is verified, record a recovered outcome using its original operation ID. Advance only when the phase exit and all dependencies are evidenced. Where a retry is eligible, use a new linked operation ID and commit its own intent.
5. Write and verify a RECOVERY checkpoint and refresh 09 after reconciliation. Rebuild the smallest [context manifest](../context/selection.md) and enter the earliest valid incomplete phase. When evidence remains ambiguous, persist a blocker and interim report if the ledger is trustworthy and writable. Otherwise keep suspect records intact and report the blocker in chat.

| Observed case | Decision and evidence |
|---|---|
| Branch operation completed | Verify exact ref, SHA, worktree ownership and checkout. Adopt the observed result without a second branch creation or switch. A collision, owning worktree mismatch or wrong SHA blocks. |
| Development interrupted | Inspect approved paths and staged, unstaged and relevant untracked content against the recorded baseline and intended behavior. Verify completed edits, continue only the missing work under a new intent when a safe boundary can be proved, and block unexplained edits or ambiguous partial effects. |
| JUnit or required build interrupted | Confirm the old process is stopped or observe its completion through an authorized tool. Match command/module, invocation, input fingerprint (including dirty and relevant untracked inputs), terminal exit and fresh suite reports to the intent. Adopt only the independently verified outcome. If the old process is stopped and a rerun is safe, authorized and needed, rerun only unverifiable required checks with a fresh intent. Partial or stale reports do not prove success. |
| Known operation with no side effect | Verify the pre-state and absence of the effect. Retry only when safe and approved, after closing the old intent with the verified outcome. |
| Missing or inconsistent state | Distinguish a missing view, a recoverable incomplete suffix and missing canonical state. Apply checkpoint validation. Do not infer intent, attempts or approvals from artifact filenames. |
| Unauthorized or competing edits | Stop writes and reliance on affected memory. Preserve evidence, report a sanitized incident, and require independently verified restoration and writer ownership. Markdown is unable to authenticate a writer. |
| Jira, Git or mandatory tool unavailable | Use a documented authorized equivalent where it provides the required evidence. Otherwise pause for access or operator resolution. |
| Context constrained | Persist a minimal referenced summary and resume in a fresh chat. |
| Specialist unavailable | Use the same contract sequentially in the orchestrator session. |

```mermaid
sequenceDiagram
  actor O as Operator
  participant A as Orchestrator in fresh chat
  participant S as Isolated checkpoint chain
  participant G as Git and build evidence
  O->>A: Resume exact story key and execution ID
  A->>S: Validate chain, referenced approvals and pending intents
  A->>G: Check branch, HEAD, diff and observed outcomes
  G-->>A: Current repository and execution evidence
  alt Ownership, approvals and postconditions verified
    A->>S: Persist reconciled generation and refresh 09
    A-->>O: Continue at earliest eligible incomplete phase
  else Required proof or authorization missing
    A-->>O: Report blocker and preserve work
  end
```

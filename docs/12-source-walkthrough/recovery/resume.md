# Recovery and resume · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [resume.md](../../../harness/recovery/resume.md) |
| Relative path | `harness/recovery/resume.md` |
| Type / layer | Operational memory contract / state, context and recovery |
| Primary responsibility | Operational memory contract for Recovery and resume. |
| Runtime owner | SDLC Orchestrator, with actual repository and operator evidence |
| Referenced by | [.github/prompts/resume-sdlc.prompt.md](../../../.github/prompts/resume-sdlc.prompt.md), [.github/skills/execution-recovery/SKILL.md](../../../.github/skills/execution-recovery/SKILL.md), [harness/architecture/overview.md](../../../harness/architecture/overview.md), [harness/guardrails/checklist.md](../../../harness/guardrails/checklist.md), [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/memory/model.md](../../../harness/memory/model.md), [harness/workflows/sdlc.md](../../../harness/workflows/sdlc.md), [tests/scenarios.md](../../../tests/scenarios.md), [.github/prompts/refresh-requirements.prompt.md](../../../.github/prompts/refresh-requirements.prompt.md) |
| Depends on | [harness/memory/controller-state.md](../../../harness/memory/controller-state.md), [harness/workflows/controller.md](../../../harness/workflows/controller.md), [.github/prompts/resume-sdlc.prompt.md](../../../.github/prompts/resume-sdlc.prompt.md), [harness/tools/workspace-boundary.md](../../../harness/tools/workspace-boundary.md), [harness/memory/model.md](../../../harness/memory/model.md), [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/policies/governance.md](../../../harness/policies/governance.md), [harness/workflows/state.md](../../../harness/workflows/state.md), [harness/context/selection.md](../../../harness/context/selection.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies state, context and recovery to the declarative SDLC extension. It supplies the contract used at fresh-chat reconciliation. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [resume.md](../../../harness/recovery/resume.md), lines 1–41. Line endings are normalized for display.

~~~~~markdown
# Recovery and resume

For schema 2 also reconcile [controller state](../memory/controller-state.md), elapsed budget, reservations and selected Jira evidence. Resume in the persisted [mode](../workflows/controller.md) and reuse verified Jira retrieval unless the operator requests refresh.

In a fresh Copilot chat, invoke the orchestrator or the [resume prompt](../../.github/prompts/resume-sdlc.prompt.md). Rebind native file tools to the operator-authorized canonical repository root before reading state. Apply the [workspace boundary](../tools/workspace-boundary.md) and [memory isolation rules](../memory/model.md) throughout.

1. Confirm the Jira key and exact execution ID. Locate only that run in the approved artifact root. Confirm the previous orchestrator writer has stopped. If ownership is disputed, pause without modifying that memory. Read the [validated checkpoint chain](../memory/checkpoints.md), then the referenced working context, approvals and relevant episodic records. Account for tail events and incomplete drafts. Repair a missing or stale 09 only after validating the chain and current evidence. If no trusted generation exists, preserve the records and request restoration or a separately authorized fresh execution.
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
~~~~~

## D. Block-by-block explanation

### 01 · Recovery and resume

Source lines 1–41. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Dependencies**. [.github/prompts/resume-sdlc.prompt.md](../../../.github/prompts/resume-sdlc.prompt.md), [harness/tools/workspace-boundary.md](../../../harness/tools/workspace-boundary.md), [harness/memory/model.md](../../../harness/memory/model.md), [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/policies/governance.md](../../../harness/policies/governance.md), [harness/workflows/state.md](../../../harness/workflows/state.md), [harness/context/selection.md](../../../harness/context/selection.md).

**Identity and repository.** Rebind root and exact story/run before reading files. Check old writer, chain, base, branch, index, HEAD and actual effects. A valid pending P09 can account for a changed checkout; an unknown change blocks.

**Approval and expectation.** Independently verify operator authority and applicability. Compare intent to observed result with actual evidence; use original operation ID upon adoption. Reopen downstream only after explicit invalidation.

**JUnit, tail and blocker.** A terminal exit and matching fresh report bound to unchanged inputs justify adoption. Partial outputs or a still-running process cannot. Unknown scope, competing writers or unexplained tail require a safe blocker rather than guessed state.

## E. Runtime behaviour

Copilot uses native file tools to read and write Markdown. Integrity, sequence and ownership are checked procedurally.  Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Run identity, current head and verified operational facts |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Bounded context, ledger update, reconciled outcome or blocker |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Preserve prior records and block uncertain effects. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["SDLC Orchestrator, with actual repository and operator evidence"] --> F["harness/recovery/resume.md"]
  F --> D0[".github/prompts/resume-sdlc.prompt.md"]
  F --> D1["harness/tools/workspace-boundary.md"]
  F --> O["Bounded context, ledger update, reconciled outcome or blocker"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At fresh-chat reconciliation, SDLC Orchestrator, with actual repository and operator evidence loads `harness/recovery/resume.md` with run identity, current head and verified operational facts. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is bounded context, ledger update, reconciled outcome or blocker. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Recovery and resume**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
In a fresh Copilot chat, invoke the orchestrator or the [resume prompt](../../.github/prompts/resume-sdlc.prompt.md). Rebind native file tools to the operator-authorized canonical repository root before reading state. Apply the [workspace boundary](../tools/workspace-boundary.md) and [memory isolation rules](../memory/model.md) throughout.
````
 
Proposed addition:

````markdown
Keep a concise reference to the independent observation used for each recovered effect.
````

This adds an explicit evidence check to this file’s contract. Review [.github/skills/execution-recovery/SKILL.md](../../../.github/skills/execution-recovery/SKILL.md), [.github/prompts/resume-sdlc.prompt.md](../../../.github/prompts/resume-sdlc.prompt.md), [harness/workflows/sdlc.md](../../../harness/workflows/sdlc.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

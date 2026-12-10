# Workflow state and transitions · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [state.md](../../../harness/workflows/state.md) |
| Relative path | `harness/workflows/state.md` |
| Type / layer | Workflow specification / phase control |
| Primary responsibility | Workflow specification for Workflow state and transitions. |
| Runtime owner | SDLC Orchestrator and relevant role |
| Referenced by | [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/recovery/resume.md](../../../harness/recovery/resume.md), [harness/workflows/sdlc.md](../../../harness/workflows/sdlc.md), [harness/workflows/controller.md](../../../harness/workflows/controller.md) |
| Depends on | [harness/workflows/controller.md](../../../harness/workflows/controller.md), [harness/workflows/jira-retrieval.md](../../../harness/workflows/jira-retrieval.md), [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/templates/execution-state.md](../../../harness/templates/execution-state.md), [harness/workflows/sdlc.md](../../../harness/workflows/sdlc.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies phase control to the declarative SDLC extension. It supplies the contract used at phase control. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [state.md](../../../harness/workflows/state.md), lines 1–43. Line endings are normalized for display.

~~~~~markdown
# Workflow state and transitions

The [controller](controller.md#run-state-and-stops) defines execution-wide states separately from these phase transitions. Refresh invalidation follows the [Jira revision procedure](jira-retrieval.md#resume-and-refresh).

The orchestrator writes one phase row per ID in each [checkpoint](../memory/checkpoints.md) and refreshes the [09 state projection](../templates/execution-state.md). Record mode (live, rehearsal, simulated, or static), current phase, planned next action, base SHA, branch, scope revision, retry counter and evidence. An execution is successful only when P18 is completed, mandatory phases have satisfied exits, the evaluation is PASS and no blockers remain.

| Current | Allowed next | Meaning |
|---|---|---|
| NOT_STARTED | IN_PROGRESS, SKIPPED | Start after dependency validation. SKIPPED requires the workflow to explicitly allow omission. |
| IN_PROGRESS | WAITING_FOR_APPROVAL, PASSED, FAILED, BLOCKED, COMPLETED, SKIPPED | Record gate, check result, observed failure, blocker, finished deliverable, or approved conditional omission. |
| WAITING_FOR_APPROVAL | IN_PROGRESS, BLOCKED | Valid approval lets work continue. Denial or an invalidated gate blocks. |
| FAILED | IN_PROGRESS, BLOCKED | Retry within policy with linked failure evidence, or stop. |
| BLOCKED | IN_PROGRESS | Resume only after recorded blocker resolution and reconciliation. |
| PASSED | IN_PROGRESS | Reopen only after explicit evidence invalidation. |
| COMPLETED | IN_PROGRESS | Reopen only after explicit evidence invalidation. |
| SKIPPED | IN_PROGRESS | Reopen if the condition that justified omission changes. |

Use PASSED for checks and COMPLETED for deliverable-producing phases. Keep prior events append-only. Invalidate affected exit evidence and transitive dependents as soon as scope or inputs change, recording reason, affected phases and superseding evidence. An invalidated row retains its previous status for history and cannot satisfy dependencies. Move it to IN_PROGRESS only when actually reentered with prerequisites. Evaluate conditional transitions including the P12/P13 repair loop, P08 reapproval and P09 branch reconciliation under the [phase table](sdlc.md).

The earliest eligible incomplete phase is the first reachable phase whose current exit is absent or invalidated and whose dependencies and approvals are current. Apply the documented P13 repair edge on observed P12 failure, and resume an active unresolved operation through reconciliation before selecting any next action. Keep waiting or blocked rows in place until the blocker is resolved. When P18 already has a valid exit, report the recorded disposition without replay. Never advance from a stored next-action field alone.

Write an interim report at a pause or interruption. If the operator closes a halted run or recovery is exhausted, write 17 with the final FAILED or BLOCKED disposition and record which phases never qualified to run. This reporting action does not advance P18. A completed P17 evaluation of FAIL or REVIEW_REQUIRED proceeds to P18 for final reporting with a non-successful outcome.

```mermaid
stateDiagram-v2
  [*] --> NOT_STARTED
  NOT_STARTED --> IN_PROGRESS
  NOT_STARTED --> SKIPPED
  IN_PROGRESS --> WAITING_FOR_APPROVAL
  WAITING_FOR_APPROVAL --> IN_PROGRESS
  WAITING_FOR_APPROVAL --> BLOCKED
  IN_PROGRESS --> PASSED
  IN_PROGRESS --> COMPLETED
  IN_PROGRESS --> FAILED
  IN_PROGRESS --> BLOCKED
  IN_PROGRESS --> SKIPPED
  FAILED --> IN_PROGRESS
  FAILED --> BLOCKED
  BLOCKED --> IN_PROGRESS
  PASSED --> IN_PROGRESS
  COMPLETED --> IN_PROGRESS
  SKIPPED --> IN_PROGRESS
```
~~~~~

## D. Block-by-block explanation

### 01 · Workflow state and transitions

Source lines 1–43. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Dependencies**. [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/templates/execution-state.md](../../../harness/templates/execution-state.md), [harness/workflows/sdlc.md](../../../harness/workflows/sdlc.md).

**State vocabulary.** PASSED is a check result, COMPLETED means work/deliverable is complete, and SKIPPED needs documented applicability. An IN_PROGRESS phase may pause at WAITING_FOR_APPROVAL. A blocked phase can reenter only after reconciliation.

**Invalidation and retry.** Superseded status is retained for history but its evidence stops satisfying dependencies. Reopen only when the phase is again eligible. An unresolved effect must be reconciled before a next action. A completed P17 with FAIL/REVIEW_REQUIRED may still enter P18, which reports a non-successful disposition.

**Reporting and graph.** An authorized halted report can exist without advancing P18. The Mermaid graph shows 16 permitted status edges, independent of the phase dependency graph.

## E. Runtime behaviour

The model follows the phase/role contract. Mermaid is a diagram. Git/runner observations and permissions are external results.  Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Current phase, evidence, prerequisites and approval |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Eligible next state and verified phase exit or blocker |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Stop or take the documented conditional, invalidation or recovery edge. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["SDLC Orchestrator and relevant role"] --> F["harness/workflows/state.md"]
  F --> D0["harness/memory/checkpoints.md"]
  F --> D1["harness/templates/execution-state.md"]
  F --> O["Eligible next state and verified phase exit or blocker"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At phase control, SDLC Orchestrator and relevant role loads `harness/workflows/state.md` with current phase, evidence, prerequisites and approval. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is eligible next state and verified phase exit or blocker. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Workflow state and transitions**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
The orchestrator writes one phase row per ID in each [checkpoint](../memory/checkpoints.md) and refreshes the [09 state projection](../templates/execution-state.md). Record mode (live, rehearsal, simulated, or static), current phase, planned next action, base SHA, branch, scope revision, retry counter and evidence. An execution is successful only when P18 is completed, mandatory phases have satisfied exits, the evaluation is PASS and no blockers remain.
````
 
Proposed addition:

````markdown
Cite the dependency evidence and explicit invalidation record whenever a previously completed phase is reopened.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [harness/workflows/sdlc.md](../../../harness/workflows/sdlc.md), [harness/recovery/resume.md](../../../harness/recovery/resume.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

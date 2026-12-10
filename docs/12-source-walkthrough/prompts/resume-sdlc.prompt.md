# Resume Sdlc · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [resume-sdlc.prompt.md](../../../.github/prompts/resume-sdlc.prompt.md) |
| Relative path | `.github/prompts/resume-sdlc.prompt.md` |
| Type / layer | Request template / operator entry |
| Primary responsibility | Request template for Resume Sdlc. |
| Runtime owner | Operator invokes; assigned role or orchestrator interprets |
| Referenced by | [harness/recovery/resume.md](../../../harness/recovery/resume.md) |
| Depends on | [harness/workflows/controller.md](../../../harness/workflows/controller.md), [harness/workflows/jira-retrieval.md](../../../harness/workflows/jira-retrieval.md), [harness/tools/workspace-boundary.md](../../../harness/tools/workspace-boundary.md), [harness/recovery/resume.md](../../../harness/recovery/resume.md), [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies operator entry to the declarative SDLC extension. It supplies the contract used at fresh-chat reconciliation. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Optional shortcut; the workflow still requires its governing entry and gates. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [resume-sdlc.prompt.md](../../../.github/prompts/resume-sdlc.prompt.md), lines 1–7. Line endings are normalized for display.

~~~~~markdown
# Resume Sdlc

After reconciliation follow the [persisted mode and controller](../../harness/workflows/controller.md). Reuse the verified Jira revision unless the operator requests an [explicit refresh](../../harness/workflows/jira-retrieval.md#resume-and-refresh).

Before accessing any file, pin the canonical operator-authorized sandbox root using trusted root evidence. Pass absolute in-root paths or an explicit pinned root to workspace tools. Stop on unresolved containment. Apply the [workspace boundary](../../harness/tools/workspace-boundary.md) after binding the root.

Ask for Jira key and execution ID if absent. Read the [resume procedure](../../harness/recovery/resume.md) and [orchestrator](../agents/sdlc-orchestrator.agent.md). Validate the selected run's checkpoint chain. Confirm sole writer ownership and reconcile approvals, current branch, HEAD, working-tree changes, prior effects and consumed attempts. Persist recovery before the earliest eligible incomplete phase and avoid replay of verified operations.
~~~~~

## D. Block-by-block explanation

### 01 · Resume Sdlc

Source lines 1–7. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Dependencies**. [harness/tools/workspace-boundary.md](../../../harness/tools/workspace-boundary.md), [harness/recovery/resume.md](../../../harness/recovery/resume.md), [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md).

## E. Runtime behaviour

Runtime discovery is conditional on host, client version and customization type. Explicit reading follows the appropriate entry path. A client can discover the reusable prompt. The content is read as instructions, and direct file reference is the fallback. Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Authorized root and task-specific operator input |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Scoped draft or eligible start/resume |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Stop on missing mandatory inputs or unsafe scope. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Operator invokes; assigned role or orchestrator interprets"] --> F[".github/prompts/resume-sdlc.prompt.md"]
  F --> D0["harness/tools/workspace-boundary.md"]
  F --> D1["harness/recovery/resume.md"]
  F --> O["Scoped draft or eligible start/resume"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At fresh-chat reconciliation, Operator invokes; assigned role or orchestrator interprets loads `.github/prompts/resume-sdlc.prompt.md` with authorized root and task-specific operator input. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is scoped draft or eligible start/resume. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Resume Sdlc**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Before accessing any file, pin the canonical operator-authorized sandbox root using trusted root evidence. Pass absolute in-root paths or an explicit pinned root to workspace tools. Stop on unresolved containment. Apply the [workspace boundary](../../harness/tools/workspace-boundary.md) after binding the root.
````
 
Proposed addition:

````markdown
Ask for the original evidence reference when a supplied summary cannot support the requested action.
````

This adds an explicit evidence check to this file’s contract. Review [harness/recovery/resume.md](../../../harness/recovery/resume.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

An operator shortcut still requires applicable authority and canonical root binding. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

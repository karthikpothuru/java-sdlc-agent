# Execution state and next eligible action · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [execution-state.md](../../../../harness/templates/execution-state.md) |
| Relative path | `harness/templates/execution-state.md` |
| Type / layer | Artifact layout / evidence interchange |
| Primary responsibility | Artifact layout for Execution state and next eligible action. |
| Runtime owner | Owning phase role proposes content; orchestrator owns persistence |
| Referenced by | [harness/templates/README.md](../../../../harness/templates/README.md), [harness/workflows/state.md](../../../../harness/workflows/state.md) |
| Depends on | [harness/memory/checkpoints.md](../../../../harness/memory/checkpoints.md), [harness/memory/controller-state.md](../../../../harness/memory/controller-state.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies evidence interchange to the declarative SDLC extension. It supplies the contract used at artifact creation and verification. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required when the corresponding mandatory artifact applies; supplementary records depend on the scenario. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [execution-state.md](../../../../harness/templates/execution-state.md), lines 1–20. Line endings are normalized for display.

~~~~~markdown
# Execution state and next eligible action

This is the latest verified checkpoint projection (`09-execution-state.md`). Follow [checkpoint selection](../memory/checkpoints.md) for recovery.

## Identity

Record story key, execution ID, phase, authoring role, evidence mode and UTC timestamp. Mark unknown values explicitly.

## Record

Record selected checkpoint generation and link, run mode, repository root, Jira source, client/session if visible, approved ref and SHA, branch and observed HEAD, working-tree/index evidence, current phase, scope revision, approvals, retries used/limit, context manifest and evidence revision. Project exactly one row per phase P01–P18. Capture invalidated exits, pending operation, modified paths and next eligible action.

| Phase ID | Status | Started UTC | Ended UTC | Approval/intent | Evidence and next action |
|---|---|---|---|---|---|

Project the current [schema 2 fields](../memory/controller-state.md) when applicable. Keep execution mode and evidence mode distinct.

## Disposition

Summarize observed outcome, unresolved items and the next permitted action. Link supporting evidence.
~~~~~

## D. Block-by-block explanation

### 01 · Execution state and next eligible action

Source lines 1–4. Read this block together with the following contract sections. It provides the artifact context for the named inputs and outputs.

- **Dependencies**. [harness/memory/checkpoints.md](../../../../harness/memory/checkpoints.md).

### 02 · Identify this record before it can be used

Source lines 5–7. Bind fields to the exact run, authoring role, phase, UTC and evidence mode. A mismatched identity makes the record unusable for the current run.


### 03 · Capture structured facts for downstream readers

Source lines 9–14. Use the named columns to separate identifiers, action, evidence and status. Redact and preserve current revision information.


### 04 · Close the record with an evidence-backed next decision

Source lines 18–18. State observed result, unresolved work and next authorized action. The final state belongs to the orchestrator.


### Current contract sections

- **Identity** (line 5). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Record** (line 9). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Disposition** (line 18). See the linked canonical procedure for the current inputs, scope and evidence requirements.

## E. Runtime behaviour

The file is a copyable Markdown form. Neither template fields nor links supply authorization or automatic validation.  Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Verified identity, phase and matching upstream observations |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Run-local Markdown artifact using the given fields |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Record unknown explicitly and avoid claiming a missing result. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Owning phase role proposes content; orchestrator owns persistence"] --> F["harness/templates/execution-state.md"]
  F --> D0["harness/memory/checkpoints.md"]
  F --> O["Run-local Markdown artifact using the given fields"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At artifact creation and verification, Owning phase role proposes content; orchestrator owns persistence loads `harness/templates/execution-state.md` with verified identity, phase and matching upstream observations. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is run-local markdown artifact using the given fields. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Record**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Record selected checkpoint generation and link, run mode, repository root, Jira source, client/session if visible, approved ref and SHA, branch and observed HEAD, working-tree/index evidence, current phase, scope revision, approvals, retries used/limit, context manifest and evidence revision. Project exactly one row per phase P01–P18. Capture invalidated exits, pending operation, modified paths and next eligible action.
````
 
Proposed addition:

````markdown
Keep original evidence references when a later record supersedes this artifact.
````

This adds an explicit evidence check to this file’s contract. Review [harness/workflows/state.md](../../../../harness/workflows/state.md), [harness/templates/README.md](../../../../harness/templates/README.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Verify identity and revision before reusing any artifact. A completed-looking template is not evidence by itself. See [shared verification rules](../../README.md#shared-verification-rules).

Return to [the source coverage matrix](../../README.md) or [the static checklist](../../../../tests/static-validation.md).

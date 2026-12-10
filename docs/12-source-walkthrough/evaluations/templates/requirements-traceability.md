# Requirements traceability matrix · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [requirements-traceability.md](../../../../harness/templates/requirements-traceability.md) |
| Relative path | `harness/templates/requirements-traceability.md` |
| Type / layer | Artifact layout / evidence interchange |
| Primary responsibility | Artifact layout for Requirements traceability matrix. |
| Runtime owner | Owning phase role proposes content; orchestrator owns persistence |
| Referenced by | [harness/evaluations/rubric.md](../../../../harness/evaluations/rubric.md), [harness/templates/README.md](../../../../harness/templates/README.md) |
| Depends on | No direct package link |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies evidence interchange to the declarative SDLC extension. It supplies the contract used at artifact creation and verification. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required when the corresponding mandatory artifact applies; supplementary records depend on the scenario. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [requirements-traceability.md](../../../../harness/templates/requirements-traceability.md), lines 1–16. Line endings are normalized for display.

````markdown
# Requirements traceability matrix

## Identity

Record story key, execution ID, phase, authoring role, evidence mode and UTC timestamp. Mark unknown values explicitly.

## Record

Use one row per acceptance criterion. Use PASS, FAIL or UNVERIFIED for the observed result. Record current revision in every acceptance evidence reference.

| Requirement | Criterion | Source and expected behavior | HLD/LLD reference | Changed path | Test ID | Evidence | Result |
|---|---|---|---|---|---|---|---|

## Disposition

Summarize observed outcome, unresolved items and the next permitted action. Link supporting evidence.
````

## D. Block-by-block explanation

### 01 · Requirements traceability matrix

Source lines 1–5. Read this block together with the following contract sections. It provides the artifact context for the named inputs and outputs.


### 02 · Capture structured facts for downstream readers

Source lines 7–12. Use the named columns to separate identifiers, action, evidence and status. Redact and preserve current revision information.


### 03 · Close the record with an evidence-backed next decision

Source lines 14–16. State observed result, unresolved work and next authorized action. The final state belongs to the orchestrator.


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
  H["Owning phase role proposes content; orchestrator owns persistence"] --> F["harness/templates/requirements-traceability.md"]
  F --> O["Run-local Markdown artifact using the given fields"]
```

The arrows show the reader, file and its output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At artifact creation and verification, Owning phase role proposes content; orchestrator owns persistence loads `harness/templates/requirements-traceability.md` with verified identity, phase and matching upstream observations. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is run-local markdown artifact using the given fields. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Record**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Use one row per acceptance criterion. Use PASS, FAIL or UNVERIFIED for the observed result. Record current revision in every acceptance evidence reference.
````
 
Proposed addition:

````markdown
Keep original evidence references when a later record supersedes this artifact.
````

This adds an explicit evidence check to this file’s contract. Review [harness/templates/README.md](../../../../harness/templates/README.md), [harness/evaluations/rubric.md](../../../../harness/evaluations/rubric.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Verify identity and revision before reusing any artifact. A completed-looking template is not evidence by itself. See [shared verification rules](../../README.md#shared-verification-rules).

Return to [the source coverage matrix](../../README.md) or [the static checklist](../../../../tests/static-validation.md).

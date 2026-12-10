# Execution artifacts · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [README.md](../../../../artifacts/README.md) |
| Relative path | `artifacts/README.md` |
| Type / layer | Supporting architecture or evidence guidance / operational documentation |
| Primary responsibility | Supporting architecture or evidence guidance for Execution artifacts. |
| Runtime owner | Maintainer or orchestrator reads the referenced contract |
| Referenced by | None listed. |
| Depends on | [harness/memory/model.md](../../../../harness/memory/model.md), [harness/memory/checkpoints.md](../../../../harness/memory/checkpoints.md), [harness/templates/README.md](../../../../harness/templates/README.md), [harness/observability/evidence.md](../../../../harness/observability/evidence.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies operational documentation to the declarative SDLC extension. It supplies the contract used at operational documentation. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [README.md](../../../../artifacts/README.md), lines 1–3. Line endings are normalized for display.

````markdown
# Execution artifacts

Create a protected local folder at `artifacts/<validated-story-key>/<UTC-timestamp>-<unique-suffix>/` for each attempt, and report its path to the operator. The last path segment is the execution ID. Reuse the exact folder for a verified resume. See the [memory model](../harness/memory/model.md) and [checkpoint layout](../harness/memory/checkpoints.md). Inspect local ignore rules before writing, and use an authorized storage location within the pinned root if the project has stricter retention or data residency requirements. Follow the [artifact catalog](../harness/templates/README.md) and [evidence policy](../harness/observability/evidence.md).
````

## D. Block-by-block explanation

### 01 · Execution artifacts

Source lines 1–3. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Dependencies**. [harness/memory/model.md](../../../../harness/memory/model.md), [harness/memory/checkpoints.md](../../../../harness/memory/checkpoints.md), [harness/templates/README.md](../../../../harness/templates/README.md), [harness/observability/evidence.md](../../../../harness/observability/evidence.md).

## E. Runtime behaviour

Read explicitly as Markdown. Any executable action happens in actual installed tools.  Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Qualified environment, related contracts or observed evidence |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Correctly attributed, bounded guidance and traceable records |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Record unresolved capability/inputs and retain paths. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Maintainer or orchestrator reads the referenced contract"] --> F["artifacts/README.md"]
  F --> D0["harness/memory/model.md"]
  F --> D1["harness/memory/checkpoints.md"]
  F --> O["Correctly attributed, bounded guidance and traceable records"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At operational documentation, Maintainer or orchestrator reads the referenced contract loads `artifacts/README.md` with qualified environment, related contracts or observed evidence. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is correctly attributed, bounded guidance and traceable records. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Execution artifacts**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Create a protected local folder at `artifacts/<validated-story-key>/<UTC-timestamp>-<unique-suffix>/` for each attempt, and report its path to the operator. The last path segment is the execution ID. Reuse the exact folder for a verified resume. See the [memory model](../harness/memory/model.md) and [checkpoint layout](../harness/memory/checkpoints.md). Inspect local ignore rules before writing, and use an authorized storage location within the pinned root if the project has stricter retention or data residency requirements. Follow the [artifact catalog](../harness/templates/README.md) and [evidence policy](../harness/observability/evidence.md).
````
 
Proposed addition:

````markdown
Keep version-dependent limitations next to the relevant guidance.
````

This adds an explicit evidence check to this file’s contract. Review No direct package link, verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../../README.md#shared-verification-rules).

Return to [the source coverage matrix](../../README.md) or [the static checklist](../../../../tests/static-validation.md).

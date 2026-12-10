# Evaluate Execution · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [evaluate-execution.prompt.md](../../../.github/prompts/evaluate-execution.prompt.md) |
| Relative path | `.github/prompts/evaluate-execution.prompt.md` |
| Type / layer | Request template / operator entry |
| Primary responsibility | Request template for Evaluate Execution. |
| Runtime owner | Operator invokes; assigned role or orchestrator interprets |
| Referenced by | None listed. |
| Depends on | [harness/evaluations/rubric.md](../../../harness/evaluations/rubric.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies operator entry to the declarative SDLC extension. It supplies the contract used at operator entry. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Optional shortcut; the workflow still requires its governing entry and gates. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [evaluate-execution.prompt.md](../../../.github/prompts/evaluate-execution.prompt.md), lines 1–3. Line endings are normalized for display.

````markdown
# Evaluate Execution

Request the execution folder or supplied evidence. Use the [evaluation rubric](../../harness/evaluations/rubric.md), record evidence mode and apply hard-failure overrides. Produce the evaluation in chat or in the approved artifact directory.
````

## D. Block-by-block explanation

### 01 · Evaluate Execution

Source lines 1–3. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Dependencies**. [harness/evaluations/rubric.md](../../../harness/evaluations/rubric.md).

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
  H["Operator invokes; assigned role or orchestrator interprets"] --> F[".github/prompts/evaluate-execution.prompt.md"]
  F --> D0["harness/evaluations/rubric.md"]
  F --> O["Scoped draft or eligible start/resume"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At operator entry, Operator invokes; assigned role or orchestrator interprets loads `.github/prompts/evaluate-execution.prompt.md` with authorized root and task-specific operator input. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is scoped draft or eligible start/resume. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Evaluate Execution**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Request the execution folder or supplied evidence. Use the [evaluation rubric](../../harness/evaluations/rubric.md), record evidence mode and apply hard-failure overrides. Produce the evaluation in chat or in the approved artifact directory.
````
 
Proposed addition:

````markdown
Ask for the original evidence reference when a supplied summary cannot support the requested action.
````

This adds an explicit evidence check to this file’s contract. Review No direct package link, verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

An operator shortcut still requires applicable authority and canonical root binding. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

# junit guidance · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [junit.instructions.md](../../../.github/instructions/junit.instructions.md) |
| Relative path | `.github/instructions/junit.instructions.md` |
| Type / layer | Workspace instruction / instruction and scope |
| Primary responsibility | Workspace instruction for junit guidance. |
| Runtime owner | Copilot host supplies context; model and maintainers apply rules |
| Referenced by | [.github/instructions/README.md](../../../.github/instructions/README.md) |
| Depends on | No direct package link |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies instruction and scope to the declarative SDLC extension. It supplies the contract used at P11. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [junit.instructions.md](../../../.github/instructions/junit.instructions.md), lines 1–7. Line endings are normalized for display.

````markdown
---
applyTo: '**/src/test/java/**/*.java'
---

# junit guidance

Use the installed JUnit version and local fixtures. Assert visible behavior and specific error outcomes. Keep tests deterministic, isolate external services and map new cases to criteria. Preserve existing assertion strength and test discovery.
````

## D. Block-by-block explanation

### 01 · Metadata boundary

Source lines 1–3. `applyTo` selects candidate paths where scoped instructions are supported. Preserve the pattern and check a matching and nonmatching path.

- **Tools and memory**. The host reads metadata when discovering a supported customization; this block does not launch a tool or write state.
- **Validation**. Parse delimiters, validate the fields and manually exercise explicit loading when discovery fails.

### 02 · junit guidance

Source lines 5–7. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.


## E. Runtime behaviour

Runtime discovery is conditional on host, client version and customization type. Explicit reading follows the appropriate entry path. Applicable workspace/scoped instruction metadata can be matched by the host. The instruction body is interpreted by the agent. Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | approved test source |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Preserve existing assertion coverage while adding the requested case. |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Resolve conflicts before acting and use explicit reference if discovery is absent. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Copilot host supplies context; model and maintainers apply rules"] --> F[".github/instructions/junit.instructions.md"]
  F --> O["Preserve existing assertion coverage while adding the requested case"]
```

The arrows show the reader, file and its output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At P11, Copilot host supplies context; model and maintainers apply rules loads `.github/instructions/junit.instructions.md` with approved test source. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is preserve existing assertion coverage while adding the requested case.. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **junit guidance**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Use the installed JUnit version and local fixtures. Assert visible behavior and specific error outcomes. Keep tests deterministic, isolate external services and map new cases to criteria. Preserve existing assertion strength and test discovery.
````
 
Proposed addition:

````markdown
Record which applicable instruction source was loaded if there is a scope conflict.
````

This adds an explicit evidence check to this file’s contract. Review [.github/instructions/README.md](../../../.github/instructions/README.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

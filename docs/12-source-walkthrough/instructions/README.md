# File guidance · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [README.md](../../../.github/instructions/README.md) |
| Relative path | `.github/instructions/README.md` |
| Type / layer | Workspace instruction / instruction and scope |
| Primary responsibility | Workspace instruction for File guidance. |
| Runtime owner | Copilot host supplies context; model and maintainers apply rules |
| Referenced by | [.github/copilot-instructions.md](../../../.github/copilot-instructions.md) |
| Depends on | [.github/instructions/java.instructions.md](../../../.github/instructions/java.instructions.md), [.github/instructions/spring-boot.instructions.md](../../../.github/instructions/spring-boot.instructions.md), [.github/instructions/junit.instructions.md](../../../.github/instructions/junit.instructions.md), [.github/instructions/security.instructions.md](../../../.github/instructions/security.instructions.md), [.github/instructions/documentation.instructions.md](../../../.github/instructions/documentation.instructions.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies instruction and scope to the declarative SDLC extension. It supplies the contract used at instruction and scope. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [README.md](../../../.github/instructions/README.md), lines 1–3. Line endings are normalized for display.

````markdown
# File guidance

Load [Java](java.instructions.md) for production Java, [Spring Boot](spring-boot.instructions.md) for active Spring Boot modules, [JUnit](junit.instructions.md) for test creation and review, [security](security.instructions.md) for changes to source or build/configuration, and [documentation](documentation.instructions.md) for SDLC artifacts. In JetBrains, the orchestrator and specialists read these files explicitly.
````

## D. Block-by-block explanation

### 01 · File guidance

Source lines 1–3. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Dependencies**. [.github/instructions/java.instructions.md](../../../.github/instructions/java.instructions.md), [.github/instructions/spring-boot.instructions.md](../../../.github/instructions/spring-boot.instructions.md), [.github/instructions/junit.instructions.md](../../../.github/instructions/junit.instructions.md), [.github/instructions/security.instructions.md](../../../.github/instructions/security.instructions.md), [.github/instructions/documentation.instructions.md](../../../.github/instructions/documentation.instructions.md).

## E. Runtime behaviour

Runtime discovery is conditional on host, client version and customization type. Explicit reading follows the appropriate entry path. Applicable workspace/scoped instruction metadata can be matched by the host. The instruction body is interpreted by the agent. Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Workspace or affected path, task and applicable authority |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Scoped conventions or workspace control |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Resolve conflicts before acting and use explicit reference if discovery is absent. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Copilot host supplies context; model and maintainers apply rules"] --> F[".github/instructions/README.md"]
  F --> D0[".github/instructions/java.instructions.md"]
  F --> D1[".github/instructions/spring-boot.instructions.md"]
  F --> O["Scoped conventions or workspace control"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At instruction and scope, Copilot host supplies context; model and maintainers apply rules loads `.github/instructions/README.md` with workspace or affected path, task and applicable authority. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is scoped conventions or workspace control. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **File guidance**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Load [Java](java.instructions.md) for production Java, [Spring Boot](spring-boot.instructions.md) for active Spring Boot modules, [JUnit](junit.instructions.md) for test creation and review, [security](security.instructions.md) for changes to source or build/configuration, and [documentation](documentation.instructions.md) for SDLC artifacts. In JetBrains, the orchestrator and specialists read these files explicitly.
````
 
Proposed addition:

````markdown
Record which applicable instruction source was loaded if there is a scope conflict.
````

This adds an explicit evidence check to this file’s contract. Review [.github/copilot-instructions.md](../../../.github/copilot-instructions.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

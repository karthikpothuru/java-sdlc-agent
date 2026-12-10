# Environment configuration · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [environment-config.md](../../../configuration/environment-config.md) |
| Relative path | `configuration/environment-config.md` |
| Type / layer | Configuration guidance / tool setup and configuration |
| Primary responsibility | Configuration guidance for Environment configuration. |
| Runtime owner | Operator or project owner supplies values; orchestrator checks capabilities |
| Referenced by | [harness/tools/capabilities.md](../../../harness/tools/capabilities.md) |
| Depends on | No direct package link |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies tool setup and configuration to the declarative SDLC extension. It supplies the contract used at P01 preflight or reviewed setup. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [environment-config.md](../../../configuration/environment-config.md), lines 1–5. Line endings are normalized for display.

````markdown
# Environment configuration

Use Windows 11 with PowerShell, IntelliJ IDEA, a current enterprise-approved Copilot plugin, Git and the JDK required by the Java repository. Select Copilot Agent mode and a permitted model. Use repository wrappers where present, resolve the Git root and keep approvals enabled for terminal and external tools.

Record visible versions and feature availability in execution state, including prompt, skill and subagent discovery. Verify wrapper paths and existing CI build commands at the repository root. Resolve configuration differences through trusted project owners.
````

## D. Block-by-block explanation

### 01 · Environment configuration

Source lines 1–5. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.


## E. Runtime behaviour

Markdown configuration is read as guidance. Any separately installed IDE or MCP configuration is parsed by that platform.  Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Resolved root, trusted settings, permissions and available tools |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Approved configuration or explicit unavailable capability |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Hold the affected action on missing authorization or conflict. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Operator or project owner supplies values; orchestrator checks capab"] --> F["configuration/environment-config.md"]
  F --> O["Approved configuration or explicit unavailable capability"]
```

The arrows show the reader, file and its output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At P01 preflight or reviewed setup, Operator or project owner supplies values; orchestrator checks capabilities loads `configuration/environment-config.md` with resolved root, trusted settings, permissions and available tools. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is approved configuration or explicit unavailable capability. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Environment configuration**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Use Windows 11 with PowerShell, IntelliJ IDEA, a current enterprise-approved Copilot plugin, Git and the JDK required by the Java repository. Select Copilot Agent mode and a permitted model. Use repository wrappers where present, resolve the Git root and keep approvals enabled for terminal and external tools.
````
 
Proposed addition:

````markdown
Record a trusted value source when an operator override differs from the reviewed project default.
````

This adds an explicit evidence check to this file’s contract. Review [harness/tools/capabilities.md](../../../harness/tools/capabilities.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

# Project configuration · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [project-config.md](../../../configuration/project-config.md) |
| Relative path | `configuration/project-config.md` |
| Type / layer | Configuration guidance / tool setup and configuration |
| Primary responsibility | Configuration guidance for Project configuration. |
| Runtime owner | Operator or project owner supplies values; orchestrator checks capabilities |
| Referenced by | [docs/installation.md](../../installation.md), [harness/tools/capabilities.md](../../../harness/tools/capabilities.md) |
| Depends on | [harness/tools/capabilities.md](../../../harness/tools/capabilities.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies tool setup and configuration to the declarative SDLC extension. It supplies the contract used at P01 preflight or reviewed setup. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [project-config.md](../../../configuration/project-config.md), lines 1–19. Line endings are normalized for display.

~~~~~markdown
# Project configuration

These are operator inputs. Resolve them from approved chat instructions or a reviewed, nonsecret `project-config.local.md` file in this directory. Treat conflicts as blockers.

| Setting | Required decision |
|---|---|
| Repository | Approved IntelliJ project root and repository identity |
| Base | Explicit approved fully qualified Git ref, such as `refs/heads/main` |
| Branch | Approved naming policy and exact run branch at the gate |
| Modules | Allowed source/test paths and owning teams |
| Build | JDK range, module selection, commands and required suites |
| Jira | Approved project and source, or operator-supplied export |
| Data | Authorized ignored local artifact root, classification, access, retention owner and policy or expiry, and any authorized archive or disposal rules |
| Repair | Up to three automatic corrective attempts per category and three total by default. Lower limits are allowed. |
| Controller | AUTONOMOUS, STEP_BY_STEP or READ_ONLY, absolute UTC deadline and maximum monitored dispatches |
| Alignment | Expected product/modules and behavior, root/base identity and approved branch or isolation strategy |
| Jira live | Exact Jira Cloud HTTPS site and permitted project, official MCP server and read-only OAuth/tool authorization |

Validate the inputs through [tool discovery](../harness/tools/capabilities.md). Example values are illustrative and do not authorize a repository or operation.
~~~~~

## D. Block-by-block explanation

### 01 · Project configuration

Source lines 1–19. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Repository**. Compare the operator-authorized canonical path and Git identity before traversing relative links.
- **Base**. Use an explicitly approved, fully qualified ref and record its observed SHA; do not derive authorization from branch naming.
- **Branch**. Use project naming guidance when drafting. The exact branch and pinned SHA still require an operation-specific decision.
- **Modules**. Translate approved modules to exact paths or bounded patterns and check the resulting diff.
- **Build**. Bind JDK, suite, command and report location to a verified project. Wrapper content is inspected before approved execution.
- **Jira**. Check tenant/project scope and authorized source, including provenance for a sanitized export.
- **Data**. Pin access, retention and storage policy to the run; a Git ignore rule only affects tracking.
- **Repair**. A project may lower the default maximum of three; counts persist across sessions and are consumed before edits.

- **Dependencies**. [harness/tools/capabilities.md](../../../harness/tools/capabilities.md).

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
  H["Operator or project owner supplies values; orchestrator checks capab"] --> F["configuration/project-config.md"]
  F --> D0["harness/tools/capabilities.md"]
  F --> O["Approved configuration or explicit unavailable capability"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At P01 preflight or reviewed setup, Operator or project owner supplies values; orchestrator checks capabilities loads `configuration/project-config.md` with resolved root, trusted settings, permissions and available tools. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is approved configuration or explicit unavailable capability. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Project configuration**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
These are operator inputs. Resolve them from approved chat instructions or a reviewed, nonsecret `project-config.local.md` file in this directory. Treat conflicts as blockers.
````
 
Proposed addition:

````markdown
Record a trusted value source when an operator override differs from the reviewed project default.
````

This adds an explicit evidence check to this file’s contract. Review [harness/tools/capabilities.md](../../../harness/tools/capabilities.md), [docs/installation.md](../../installation.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

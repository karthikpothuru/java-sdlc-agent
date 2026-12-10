# Capability discovery and tool authorization · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [capabilities.md](../../../harness/tools/capabilities.md) |
| Relative path | `harness/tools/capabilities.md` |
| Type / layer | Policy contract / authorization and containment |
| Primary responsibility | Policy contract for Capability discovery and tool authorization. |
| Runtime owner | SDLC Orchestrator and every scoped role; independent operator/administrator controls |
| Referenced by | [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [configuration/project-config.md](../../../configuration/project-config.md), [harness/memory/model.md](../../../harness/memory/model.md), [harness/workflows/sdlc.md](../../../harness/workflows/sdlc.md) |
| Depends on | [harness/tools/workspace-boundary.md](../../../harness/tools/workspace-boundary.md), [configuration/project-config.md](../../../configuration/project-config.md), [configuration/environment-config.md](../../../configuration/environment-config.md), [configuration/tool-config.md](../../../configuration/tool-config.md), [harness/memory/model.md](../../../harness/memory/model.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies authorization and containment to the declarative SDLC extension. It supplies the contract used at authorization and containment. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [capabilities.md](../../../harness/tools/capabilities.md), lines 1–11. Line endings are normalized for display.

````markdown
# Capability discovery and tool authorization

Pin and validate the Git root before reading any configuration. Apply the [workspace boundary](workspace-boundary.md) to every capability probe and all subsequent file operations.

1. Read [project configuration](../../configuration/project-config.md), [environment configuration](../../configuration/environment-config.md), [tool configuration](../../configuration/tool-config.md) and permitted local overrides. Ask for any missing authorization inputs before acting.
2. Verify the story key uses a bounded safe form such as `^[A-Z][A-Z0-9]{0,29}-[1-9][0-9]{0,9}$`. Ensure the repository root matches the authorized project and artifact storage is local, writable and ignored. For storage inside Git, check the intended artifact path with `git check-ignore` and verify the run folder contains no tracked entries. Validate the execution ID and storage as described by the [memory model](../memory/model.md). Allocate a unique attempt folder without overwriting on start and reopen only the exact named run on resume.
3. Inventory the actual native file/search/edit/terminal tools and any approved MCP read tools exposed by this session. Verify Git and JDK with `git --version` and `java -version` in PowerShell. Locate the repository wrapper and build manifests through file tools. Delay executing wrapper/build code until its scope and commands are authorized.
4. Record each capability as available, unavailable or pending authorization. Verify active repo with `git rev-parse --show-toplevel`. Record `git status --porcelain=v1 --untracked-files=all` and verify the operator-provided base ref resolves to a commit without guessing from branch naming.
5. Use file reads/search for analysis, authorized edits for scoped changes, terminal for approved Git/build commands, MCP for approved Jira reads, and the chat for business decisions. An unavailable mandatory capability blocks the relevant phase unless the documented fallback provides equivalent approved evidence.

For a new run, perform read-only preflight and bootstrap the authorized state ledger before any other side effect. Record client/runtime and selected model only if visible. Do not probe credentials, connect to an unapproved service, fetch refs or run installations as a capability test.
````

## D. Block-by-block explanation

### 01 · Capability discovery and tool authorization

Source lines 1–11. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Dependencies**. [harness/tools/workspace-boundary.md](../../../harness/tools/workspace-boundary.md), [configuration/project-config.md](../../../configuration/project-config.md), [configuration/environment-config.md](../../../configuration/environment-config.md), [configuration/tool-config.md](../../../configuration/tool-config.md), [harness/memory/model.md](../../../harness/memory/model.md).

**Identifiers and storage.** Validate story key pattern and execution ID separately. Verify approved storage is writable, ignored, in-root and untracked. Allocate an unused directory only on start.

**Native checks.** Use actual native inventory plus verified Git/JDK and build config. Classify tools as available, unavailable or awaiting authorization. Inspect wrapper sources and defer code execution until the applicable gate.

**Restriction.** The preflight does not use credentials, unapproved services or installs. A mandatory capability without approved equivalent evidence blocks the affected phase.

## E. Runtime behaviour

The model interprets policy. OS, IDE settings, service entitlements and Git protections can independently enforce permissions.  Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Requested operation, resolved root and current trusted approval |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Allowed scoped action or explicit blocker |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Preserve evidence, stop the affected action and resolve authorization. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["SDLC Orchestrator and every scoped role; independent operator/admini"] --> F["harness/tools/capabilities.md"]
  F --> D0["harness/tools/workspace-boundary.md"]
  F --> D1["configuration/project-config.md"]
  F --> O["Allowed scoped action or explicit blocker"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At authorization and containment, SDLC Orchestrator and every scoped role; independent operator/administrator controls loads `harness/tools/capabilities.md` with requested operation, resolved root and current trusted approval. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is allowed scoped action or explicit blocker. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Capability discovery and tool authorization**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Pin and validate the Git root before reading any configuration. Apply the [workspace boundary](workspace-boundary.md) to every capability probe and all subsequent file operations.
````
 
Proposed addition:

````markdown
When the operation is blocked, record the exact unmet precondition without copying sensitive source text.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [harness/workflows/sdlc.md](../../../harness/workflows/sdlc.md), [harness/memory/model.md](../../../harness/memory/model.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

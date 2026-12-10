# Workspace root boundary · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [workspace-boundary.md](../../../harness/tools/workspace-boundary.md) |
| Relative path | `harness/tools/workspace-boundary.md` |
| Type / layer | Policy contract / authorization and containment |
| Primary responsibility | Policy contract for Workspace root boundary. |
| Runtime owner | SDLC Orchestrator and every scoped role; independent operator/administrator controls |
| Referenced by | [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [.github/copilot-instructions.md](../../../.github/copilot-instructions.md), [.github/prompts/execute-sdlc.prompt.md](../../../.github/prompts/execute-sdlc.prompt.md), [.github/prompts/resume-sdlc.prompt.md](../../../.github/prompts/resume-sdlc.prompt.md), [harness/context/selection.md](../../../harness/context/selection.md), [harness/memory/model.md](../../../harness/memory/model.md), [harness/recovery/resume.md](../../../harness/recovery/resume.md), [harness/tools/capabilities.md](../../../harness/tools/capabilities.md), [.github/prompts/refresh-requirements.prompt.md](../../../.github/prompts/refresh-requirements.prompt.md) |
| Depends on | No direct package link |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies authorization and containment to the declarative SDLC extension. It supplies the contract used at authorization and containment. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [workspace-boundary.md](../../../harness/tools/workspace-boundary.md), lines 1–10. Line endings are normalized for display.

````markdown
# Workspace root boundary

Begin every start and resume by binding file tools to the exact operator-authorized repository root. IDE workspace selection and a file tool's default directory can differ. A successful read of a familiar filename is insufficient evidence of the root.

1. Before the first file read, search or write, obtain the canonical root and repository identity from an authorized native root probe or explicit operator-supplied evidence. Use the runtime's resolved workspace path or a Git root check run by the operator. Do not guess from the chat title or probe the process directory, parent workspace or sibling repositories. If the root cannot be established, stop before accessing files.
2. Give every file tool an explicit absolute path inside the pinned root or set the tool's explicit root/cwd to that root. For absolute inputs, resolve and reject traversal, junctions, symlinks or drive/path changes that escape the root. Use segment-aware comparison, with Windows case-insensitive matching. A textual prefix alone is insufficient. Where the tool cannot demonstrate containment, use an approved equivalent or stop.
3. Convert Markdown link targets to repository-relative paths from the file containing the link, normalize them, then resolve under the pinned root and confirm containment before invoking a tool. Keep links portable in documents. Never pass a bare relative path to a tool that uses an implicit root. If an absolute read fails, inspect only that path or query a tightly scoped directory inside the root. Do not search upward or retry against another project.
4. Scope search, diff review and specialist inputs to approved directories. Exclude prior run directories and reference worktrees unless explicitly included. Writes additionally require the approved run directory or exact approved edit paths. Use the same checks after a new chat, handoff or resume. Record the pinned root, origin of root evidence, and any actual scope deviation.

Use workspace-only filesystem permissions where available. These instructions guide tool use and do not provide an operating-system access boundary.
````

## D. Block-by-block explanation

### 01 · Workspace root boundary

Source lines 1–10. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.


**Canonical root.** Verify root identity from authorized evidence before workspace operations, then pass an absolute in-root path or an explicitly pinned tool root. Textual prefix checks alone cannot account for aliases, symlinks or sibling paths.

**Failure behavior.** Resolve relative Markdown links from their source document inside the pinned root. If a read fails, inspect only the authorized path or stop. Repeat containment checks after resume or handoff.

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
  H["SDLC Orchestrator and every scoped role; independent operator/admini"] --> F["harness/tools/workspace-boundary.md"]
  F --> O["Allowed scoped action or explicit blocker"]
```

The arrows show the reader, file and its output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At authorization and containment, SDLC Orchestrator and every scoped role; independent operator/administrator controls loads `harness/tools/workspace-boundary.md` with requested operation, resolved root and current trusted approval. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is allowed scoped action or explicit blocker. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Workspace root boundary**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Begin every start and resume by binding file tools to the exact operator-authorized repository root. IDE workspace selection and a file tool's default directory can differ. A successful read of a familiar filename is insufficient evidence of the root.
````
 
Proposed addition:

````markdown
When the operation is blocked, record the exact unmet precondition without copying sensitive source text.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [.github/prompts/resume-sdlc.prompt.md](../../../.github/prompts/resume-sdlc.prompt.md), [.github/prompts/execute-sdlc.prompt.md](../../../.github/prompts/execute-sdlc.prompt.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

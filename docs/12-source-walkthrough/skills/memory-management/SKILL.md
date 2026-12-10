# memory-management · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [SKILL.md](../../../../.github/skills/memory-management/SKILL.md) |
| Relative path | `.github/skills/memory-management/SKILL.md` |
| Type / layer | Reusable procedure / phase execution |
| Primary responsibility | Manage run-scoped working and episodic memory and reference reviewed semantic and procedural memory. |
| Runtime owner | SDLC Orchestrator |
| Referenced by | [.github/agents/sdlc-orchestrator.agent.md](../../../../.github/agents/sdlc-orchestrator.agent.md), [harness/architecture/skills.md](../../../../harness/architecture/skills.md) |
| Depends on | [harness/memory/model.md](../../../../harness/memory/model.md), [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies phase execution to the declarative SDLC extension. Reviewed semantic references can be reused; run-local approval cannot. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required when the workflow or invoking role selects this procedure. Native auto-discovery is optional. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [SKILL.md](../../../../.github/skills/memory-management/SKILL.md), lines 1–52. Line endings are normalized for display.

````markdown
---
name: memory-management
description: Manage run-scoped working and episodic memory and reference reviewed semantic and procedural memory.
---

# Memory Management

## Purpose

Manage the lifecycle, ownership and retention of file-based SDLC memory.

## Trigger conditions

Before bootstrap, phase entry and exit, pause, resume or closure.

## Required inputs

Authorized root, Jira key, execution ID, data policy, selected generation and phase evidence.

## Preconditions

Run identity, path containment, approved local storage and single writer are established.

## Required tools

Native Copilot file read, search, create and edit tools scoped to the run.

## Execution instructions

Follow the [memory model](../../../harness/memory/model.md). Refresh working facts and append relevant episodic events with stable IDs and evidence. Reference reviewed semantic and procedural sources by revision. Apply redaction before writing and review retention on closure.

## Expected outputs

Working snapshot, relevant episodic events and project retention reference.

## Verification criteria

Check each record belongs to the selected Jira key and execution ID and remains traceable to current evidence.

## Guardrails

Prevent cross-run reads or writes, unauthorized promotion to shared guidance and persistence of sensitive data.

## Failure handling

Pause on disputed ownership or suspect memory. Report a sanitized incident and preserve affected records.

## Completion conditions

Phase memory is ready for checkpointing, or the unresolved memory blocker is recorded.

Follow the [shared governance policy](../../../harness/policies/governance.md) and [workflow](../../../harness/workflows/sdlc.md).
````

## D. Block-by-block explanation

### 01 · Metadata boundary

Source lines 1–4. `name` names the role or skill. Keep the folder name aligned for skills and verify profile display on the target client. `description` describes purpose so the host can present the profile or select relevant skills. It does not grant permissions.

- **Tools and memory**. The host reads metadata when discovering a supported customization; this block does not launch a tool or write state.
- **Validation**. Parse delimiters, validate the fields and manually exercise explicit loading when discovery fails.

### 02 · Memory Management

Source lines 6–10. This block defines the scope of memory-management. The execution block explains its main decision.


### 03 · Determine who enters this procedure and when

Source lines 12–14. Selection follows the actual phase or lifecycle condition above. Relevant wording alone cannot make this operation eligible.


### 04 · Bound the evidence supplied to this procedure

Source lines 16–18. Validate story and execution IDs, ignored local storage and the single-writer boundary.


### 05 · Stop work on unverified prerequisites

Source lines 20–22. Establish the inputs above before acting. If a precondition is uncertain, follow the failure route.


### 06 · Enumerate the capabilities this procedure may need

Source lines 24–26. Treat the listed capabilities as an inventory requirement. Confirm the selected tool can perform this specific action inside its scope before relying on it.


### 07 · Direct the concrete work and its evidence checks

Source lines 28–30. Keep active working facts and episodic events separate from reviewed semantic and procedural sources. Redact before writing.

- **Dependencies**. [harness/memory/model.md](../../../../harness/memory/model.md).

### 08 · Define what the receiving role can consume

Source lines 32–34. This is the handoff payload. The verification block explains how the caller confirms it.


### 09 · Qualify the output before it can satisfy a gate

Source lines 36–38. Preserve identifiers, evidence and retention ownership so a later reader can verify the record independently. Compare the reported output with the actual source, report or tool result.


### 10 · Restrict the operation even when the capability is available

Source lines 40–42. Apply current workspace, scope and role restrictions. The following failure section identifies this skill’s specific stop condition.


### 11 · Choose the allowed alternative or blocker

Source lines 44–46. Memory files do not authorize operations. Separate run directories alone do not isolate concurrent worktree or build writes.


### 12 · Hand back only complete or explicitly blocked results

Source lines 48–52. Apply the verification criteria to the actual result. A blocker with preserved evidence is a valid handoff, without advancing the phase.

- **Dependencies**. [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md).

## E. Runtime behaviour

Runtime discovery is conditional on host, client version and customization type. Explicit reading follows the appropriate entry path. Native skill discovery on a compatible client can select the folder. Explicit loading delivers the same prose context. The host still owns tool execution. Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Run ID, scope and verified observations |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Keep working, episodic, semantic and procedural data distinct |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Hold or use the skill-specific failure route. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["SDLC Orchestrator"] --> F[".github/skills/memory-management/SKILL.md"]
  F --> D0["harness/memory/model.md"]
  F --> D1["harness/policies/governance.md"]
  F --> O["Keep working, episodic, semantic and procedural data distinct"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At start, boundaries, pause and resume, SDLC Orchestrator loads `.github/skills/memory-management/SKILL.md` with run id, scope and verified observations. Apply the block above after matching the current scope. Reviewed semantic references can be reused; run-local approval cannot. An example result is keep working, episodic, semantic and procedural data distinct. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Execution instructions**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Follow the [memory model](../../../harness/memory/model.md). Refresh working facts and append relevant episodic events with stable IDs and evidence. Reference reviewed semantic and procedural sources by revision. Apply redaction before writing and review retention on closure.
````
 
Proposed addition:

````markdown
Store a concise evidence reference when a raw report would add sensitive detail.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/sdlc-orchestrator.agent.md](../../../../.github/agents/sdlc-orchestrator.agent.md), [harness/architecture/skills.md](../../../../harness/architecture/skills.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Memory files do not authorize operations. Separate run directories alone do not isolate concurrent worktree or build writes. See [shared verification rules](../../README.md#shared-verification-rules).

Return to [the source coverage matrix](../../README.md) or [the static checklist](../../../../tests/static-validation.md).

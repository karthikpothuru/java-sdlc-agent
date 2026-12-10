# git-operations · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [SKILL.md](../../../../.github/skills/git-operations/SKILL.md) |
| Relative path | `.github/skills/git-operations/SKILL.md` |
| Type / layer | Reusable procedure / phase execution |
| Primary responsibility | Inspect Git and create or resume an approved local feature branch. |
| Runtime owner | Java Code Analyst / SDLC Orchestrator |
| Referenced by | [.github/agents/code-analysis.agent.md](../../../../.github/agents/code-analysis.agent.md) |
| Depends on | [harness/policies/upfront-authorization.md](../../../../harness/policies/upfront-authorization.md), [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies phase execution to the declarative SDLC extension. Branch existence at the wrong SHA is a blocker rather than a successful prior operation. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required when the workflow or invoking role selects this procedure. Native auto-discovery is optional. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [SKILL.md](../../../../.github/skills/git-operations/SKILL.md), lines 1–52. Line endings are normalized for display.

~~~~~markdown
---
name: git-operations
description: Inspect Git and create or resume an approved local feature branch.
---

# Git Operations

## Purpose

Inspect Git and create or resume an approved local feature branch.

## Trigger conditions

A Git baseline check or approved branch operation is needed.

## Required inputs

Repo root, pinned SHA, validated branch name, approval and run state.

## Preconditions

Git authorization is verified. Branch writes require passing P08.

## Required tools

Approved native terminal and Git.

## Execution instructions

For explicitly approved isolated worktrees use the [worktree protocol](../../../harness/policies/upfront-authorization.md). For ordinary branch creation, report current symbolic branch, HEAD and porcelain status including untracked files. Before branch creation require clean status, validate name with git check-ref-format --branch, verify the name does not exist, and resolve the exact approved start SHA. Record intent, then run git switch -c <approved-branch> <pinned-SHA>. Verify branch, HEAD and status afterward. On resume reconcile existing branch instead of recreating it.

## Expected outputs

Before/after Git evidence and branch decision in 09 and 11.

## Verification criteria

Branch and SHA match the approved intent and local changes are preserved.

## Guardrails

No implicit fetch, stash, reset, commit, force, push or merge.

## Failure handling

Stop on dirty state for ordinary branch creation, collision, unexpected HEAD or Git error. Reconcile first.

## Completion conditions

Approved branch checked out or blocker checkpointed.

Follow the [shared governance policy](../../../harness/policies/governance.md) and [workflow](../../../harness/workflows/sdlc.md).
~~~~~

## D. Block-by-block explanation

### 01 · Metadata boundary

Source lines 1–4. `name` names the role or skill. Keep the folder name aligned for skills and verify profile display on the target client. `description` describes purpose so the host can present the profile or select relevant skills. It does not grant permissions.

- **Tools and memory**. The host reads metadata when discovering a supported customization; this block does not launch a tool or write state.
- **Validation**. Parse delimiters, validate the fields and manually exercise explicit loading when discovery fails.

### 02 · Git Operations

Source lines 6–7. This block defines the scope of git-operations. The execution block explains its main decision.


### 03 · Determine who enters this procedure and when

Source lines 12–14. Selection follows the actual phase or lifecycle condition above. Relevant wording alone cannot make this operation eligible.


### 04 · Bound the evidence supplied to this procedure

Source lines 16–18. Use validated root, exact authorized ref and observed SHA. Verify initial worktree and index status before branch creation.


### 05 · Stop work on unverified prerequisites

Source lines 20–22. Establish the inputs above before acting. If a precondition is uncertain, follow the failure route.


### 06 · Enumerate the capabilities this procedure may need

Source lines 24–26. Treat the listed capabilities as an inventory requirement. Confirm the selected tool can perform this specific action inside its scope before relying on it.


### 07 · Direct the concrete work and its evidence checks

Source lines 28–30. After authorization, match the exact local branch and HEAD. When resuming, inspect the existing ref and actual prior effects first.


### 08 · Define what the receiving role can consume

Source lines 32–34. This is the handoff payload. The verification block explains how the caller confirms it.


### 09 · Qualify the output before it can satisfy a gate

Source lines 36–38. Record independent pre/post Git facts and verify approved branch/base; use the existing intent when recovering a completed effect. Compare the reported output with the actual source, report or tool result.


### 10 · Restrict the operation even when the capability is available

Source lines 40–42. Apply current workspace, scope and role restrictions. The following failure section identifies this skill’s specific stop condition.


### 11 · Choose the allowed alternative or blocker

Source lines 44–46. Preserve uncommitted changes. A collision or reused name at another SHA is a blocker.


### 12 · Hand back only complete or explicitly blocked results

Source lines 48–52. Apply the verification criteria to the actual result. A blocker with preserved evidence is a valid handoff, without advancing the phase.

- **Dependencies**. [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md).

### Current contract sections

- **Purpose** (line 8). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Trigger conditions** (line 12). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Required inputs** (line 16). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Preconditions** (line 20). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Required tools** (line 24). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Execution instructions** (line 28). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Expected outputs** (line 32). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Verification criteria** (line 36). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Guardrails** (line 40). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Failure handling** (line 44). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Completion conditions** (line 48). See the linked canonical procedure for the current inputs, scope and evidence requirements.

## E. Runtime behaviour

Runtime discovery is conditional on host, client version and customization type. Explicit reading follows the appropriate entry path. Native skill discovery on a compatible client can select the folder. Explicit loading delivers the same prose context. The host still owns tool execution. Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Approved root, base ref, branch and local Git observations |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Verify actual identity before any permitted branch action |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Hold or use the skill-specific failure route. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Java Code Analyst / SDLC Orchestrator"] --> F[".github/skills/git-operations/SKILL.md"]
  F --> D0["harness/policies/governance.md"]
  F --> D1["harness/workflows/sdlc.md"]
  F --> O["Verify actual identity before any permitted branch action"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At P03 or P09, Java Code Analyst / SDLC Orchestrator loads `.github/skills/git-operations/SKILL.md` with approved root, base ref, branch and local git observations. Apply the block above after matching the current scope. Branch existence at the wrong SHA is a blocker rather than a successful prior operation. An example result is verify actual identity before any permitted branch action. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Execution instructions**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
description: Inspect Git and create or resume an approved local feature branch.
````
 
Proposed addition:

````markdown
Record separate pre/post Git observations when create and switch are separate effects.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/code-analysis.agent.md](../../../../.github/agents/code-analysis.agent.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Preserve uncommitted changes. A collision or reused name at another SHA is a blocker. See [shared verification rules](../../README.md#shared-verification-rules).

Return to [the source coverage matrix](../../README.md) or [the static checklist](../../../../tests/static-validation.md).

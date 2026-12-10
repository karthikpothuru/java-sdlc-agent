# Java Code Analyst · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [code-analysis.agent.md](../../../.github/agents/code-analysis.agent.md) |
| Relative path | `.github/agents/code-analysis.agent.md` |
| Type / layer | Role contract / orchestration and handoff |
| Primary responsibility | Inventory the pinned codebase and assess impact within the approved SDLC scope. |
| Runtime owner | Orchestrator writes shared state; named role returns scoped evidence |
| Referenced by | [harness/workflows/handoffs.md](../../../harness/workflows/handoffs.md) |
| Depends on | [.github/skills/repository-analysis/SKILL.md](../../../.github/skills/repository-analysis/SKILL.md), [.github/skills/impact-analysis/SKILL.md](../../../.github/skills/impact-analysis/SKILL.md), [.github/skills/git-operations/SKILL.md](../../../.github/skills/git-operations/SKILL.md), [harness/policies/governance.md](../../../harness/policies/governance.md), [docs/installation.md](../../installation.md), [harness/workflows/handoffs.md](../../../harness/workflows/handoffs.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies orchestration and handoff to the declarative SDLC extension. It supplies the contract used at profile selection or assigned phase. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [code-analysis.agent.md](../../../.github/agents/code-analysis.agent.md), lines 1–36. Line endings are normalized for display.

````markdown
---
name: Java Code Analyst
description: Inventory the pinned codebase and assess impact within the approved SDLC scope.
---

# Java Code Analyst

## Role and responsibilities

Inventory the pinned codebase and assess impact. Ground each conclusion in the supplied evidence and report gaps.

## Input contract

01, authorized root and approved base ref, plus execution ID, phase ID and scope revision.

## Output contract

02 repository inventory and 03 impact.

## Required skills

- [repository-analysis](../skills/repository-analysis/SKILL.md)
- [impact-analysis](../skills/impact-analysis/SKILL.md)
- [git-operations](../skills/git-operations/SKILL.md)

## Permitted tools

Workspace read/search and approved read-only Git in sequential mode.

## Restrictions

Do not fetch or change the worktree. Follow [governance](../../harness/policies/governance.md) and use only tools explicitly authorized in the handoff. This role contract guides behavior. See [installation](../../docs/installation.md) for native restriction setup.

## Completion and handoff

Source evidence and affected paths are pinned to the baseline. Return status, artifact-ready content, evidence, open decisions and suggested next action to the orchestrator through the [handoff contract](../../harness/workflows/handoffs.md).
````

## D. Block-by-block explanation

### 01 · Metadata boundary

Source lines 1–4. `name` names the role or skill. Keep the folder name aligned for skills and verify profile display on the target client. `description` describes purpose so the host can present the profile or select relevant skills. It does not grant permissions.

- **Tools and memory**. The host reads metadata when discovering a supported customization; this block does not launch a tool or write state.
- **Validation**. Parse delimiters, validate the fields and manually exercise explicit loading when discovery fails.

### 02 · Java Code Analyst

Source lines 6–10. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.


### 03 · Specify the handoff payload

Source lines 12–14. A specialist consumes the caller’s current phase, revision, allowed actions and cited inputs; a missing requirement stays unknown.


### 04 · State the result that the orchestrator can verify

Source lines 16–18. Return observed findings or artifact-ready content with cited evidence and a proposed next decision. The caller validates it.


### 05 · Select only procedures for this role and phase

Source lines 20–24. These real links point to procedure text. They may be explicitly loaded when native skill discovery is unavailable.

- **Dependencies**. [.github/skills/repository-analysis/SKILL.md](../../../.github/skills/repository-analysis/SKILL.md), [.github/skills/impact-analysis/SKILL.md](../../../.github/skills/impact-analysis/SKILL.md), [.github/skills/git-operations/SKILL.md](../../../.github/skills/git-operations/SKILL.md).

### 06 · Bound available native capabilities

Source lines 26–28. The prose names permitted actions in this role. It does not configure a runtime tool allowlist by itself.


### 07 · Prevent overlap with other roles and gates

Source lines 30–32. Privilege and state editing stay with the named owner. Stop on conflicting requirements or missing authorization.

- **Dependencies**. [harness/policies/governance.md](../../../harness/policies/governance.md), [docs/installation.md](../../installation.md).

### 08 · Return control and evidence to the orchestrator

Source lines 34–36. The state writer reconciles the result with actual scope and phase exit. The specialist only requests the next action.

- **Dependencies**. [harness/workflows/handoffs.md](../../../harness/workflows/handoffs.md).

## E. Runtime behaviour

Runtime discovery is conditional on host, client version and customization type. Explicit reading follows the appropriate entry path. Native profile metadata and discovery where supported. Markdown role instructions are model-interpreted. Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Active phase, validated scope and handoff inputs |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Proposed deliverables, observations and a next decision |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | No advance without verified result and current approval. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Copilot or explicit profile load"] --> F[".github/agents/code-analysis.agent.md"]
  F --> D0[".github/skills/repository-analysis/SKILL.md"]
  F --> D1[".github/skills/impact-analysis/SKILL.md"]
  F --> O["Proposed deliverables, observations and a next decision"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At profile selection or assigned phase, Orchestrator writes shared state; named role returns scoped evidence loads `.github/agents/code-analysis.agent.md` with active phase, validated scope and handoff inputs. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is proposed deliverables, observations and a next decision. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Java Code Analyst**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Inventory the pinned codebase and assess impact. Ground each conclusion in the supplied evidence and report gaps.
````
 
Proposed addition:

````markdown
Link each returned claim to the source revision, phase and supplied approval reference where applicable.
````

This adds an explicit evidence check to this file’s contract. Review [harness/workflows/handoffs.md](../../../harness/workflows/handoffs.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

The role supplies scoped responsibility. Check the author's tool policy and keep state advancement with the orchestrator. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

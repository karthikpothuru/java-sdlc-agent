# implementation-planning · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [SKILL.md](../../../../.github/skills/implementation-planning/SKILL.md) |
| Relative path | `.github/skills/implementation-planning/SKILL.md` |
| Type / layer | Reusable procedure / phase execution |
| Primary responsibility | Prepare an ordered change plan and the approval package. |
| Runtime owner | Solution Architect |
| Referenced by | [.github/agents/architecture.agent.md](../../../../.github/agents/architecture.agent.md) |
| Depends on | [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies phase execution to the declarative SDLC extension. A bounded path pattern is a proposal until P08. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required when the workflow or invoking role selects this procedure. Native auto-discovery is optional. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [SKILL.md](../../../../.github/skills/implementation-planning/SKILL.md), lines 1–52. Line endings are normalized for display.

````markdown
---
name: implementation-planning
description: Prepare an ordered change plan and the approval package.
---

# Implementation Planning

## Purpose

Prepare an ordered change plan and the approval package.

## Trigger conditions

Reviewable HLD and LLD exist.

## Required inputs

Artifacts 01–05, config and pinned base.

## Preconditions

Approved project constraints are known.

## Required tools

Read/search, chat and artifact writing.

## Execution instructions

List file path or bounded pattern, intended behavior, criterion, risk and verification per step. Include test edits, feature branch, commands, prerequisites and separate approval requests.

## Expected outputs

Artifact 06 and scope revision for P08.

## Verification criteria

Every proposed mutation maps to a criterion and a concrete approval scope.

## Guardrails

Production edits, schema and dependency changes require their own applicable approval.

## Failure handling

Return to design or ask for missing decisions before presenting approval.

## Completion conditions

Plan is ready for P07 and explicit approval.

Follow the [shared governance policy](../../../harness/policies/governance.md) and [workflow](../../../harness/workflows/sdlc.md).
````

## D. Block-by-block explanation

### 01 · Metadata boundary

Source lines 1–4. `name` names the role or skill. Keep the folder name aligned for skills and verify profile display on the target client. `description` describes purpose so the host can present the profile or select relevant skills. It does not grant permissions.

- **Tools and memory**. The host reads metadata when discovering a supported customization; this block does not launch a tool or write state.
- **Validation**. Parse delimiters, validate the fields and manually exercise explicit loading when discovery fails.

### 02 · Implementation Planning

Source lines 6–10. This block defines the scope of implementation-planning. The execution block explains its main decision.


### 03 · Determine who enters this procedure and when

Source lines 12–14. Selection follows the actual phase or lifecycle condition above. Relevant wording alone cannot make this operation eligible.


### 04 · Bound the evidence supplied to this procedure

Source lines 16–18. Use requirements, impact, HLD and LLD at the current revision.


### 05 · Stop work on unverified prerequisites

Source lines 20–22. Establish the inputs above before acting. If a precondition is uncertain, follow the failure route.


### 06 · Enumerate the capabilities this procedure may need

Source lines 24–26. Treat the listed capabilities as an inventory requirement. Confirm the selected tool can perform this specific action inside its scope before relying on it.


### 07 · Direct the concrete work and its evidence checks

Source lines 28–30. Order work and report exact or bounded changed paths. Separate branch, source, tests, commands, dependencies and schemas as applicable.


### 08 · Define what the receiving role can consume

Source lines 32–34. This is the handoff payload. The verification block explains how the caller confirms it.


### 09 · Qualify the output before it can satisfy a gate

Source lines 36–38. Record the scope package in 06 for P08 and link design and verification work. Compare the reported output with the actual source, report or tool result.


### 10 · Restrict the operation even when the capability is available

Source lines 40–42. Apply current workspace, scope and role restrictions. The following failure section identifies this skill’s specific stop condition.


### 11 · Choose the allowed alternative or blocker

Source lines 44–46. A plan cannot approve itself. Any scope expansion requires the documented approval path.


### 12 · Hand back only complete or explicitly blocked results

Source lines 48–52. Apply the verification criteria to the actual result. A blocker with preserved evidence is a valid handoff, without advancing the phase.

- **Dependencies**. [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md).

## E. Runtime behaviour

Runtime discovery is conditional on host, client version and customization type. Explicit reading follows the appropriate entry path. Native skill discovery on a compatible client can select the folder. Explicit loading delivers the same prose context. The host still owns tool execution. Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Approved requirements and design drafts |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Order changes, scope paths and identify separate gates |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Hold or use the skill-specific failure route. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Solution Architect"] --> F[".github/skills/implementation-planning/SKILL.md"]
  F --> D0["harness/policies/governance.md"]
  F --> D1["harness/workflows/sdlc.md"]
  F --> O["Order changes, scope paths and identify separate gates"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At P06, Solution Architect loads `.github/skills/implementation-planning/SKILL.md` with approved requirements and design drafts. Apply the block above after matching the current scope. A bounded path pattern is a proposal until P08. An example result is order changes, scope paths and identify separate gates. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Execution instructions**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
List file path or bounded pattern, intended behavior, criterion, risk and verification per step. Include test edits, feature branch, commands, prerequisites and separate approval requests.
````
 
Proposed addition:

````markdown
Distinguish production, test and dependency changes in the proposed approval package.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/architecture.agent.md](../../../../.github/agents/architecture.agent.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

A plan cannot approve itself. Any scope expansion requires the documented approval path. See [shared verification rules](../../README.md#shared-verification-rules).

Return to [the source coverage matrix](../../README.md) or [the static checklist](../../../../tests/static-validation.md).

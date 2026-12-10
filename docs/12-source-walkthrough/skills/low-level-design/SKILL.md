# low-level-design · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [SKILL.md](../../../../.github/skills/low-level-design/SKILL.md) |
| Relative path | `.github/skills/low-level-design/SKILL.md` |
| Type / layer | Reusable procedure / phase execution |
| Primary responsibility | Translate HLD into implementation-level behavior and tests. |
| Runtime owner | Solution Architect |
| Referenced by | [.github/agents/architecture.agent.md](../../../../.github/agents/architecture.agent.md) |
| Depends on | [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies phase execution to the declarative SDLC extension. An unapproved interface change opens a planning decision, not a source edit. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required when the workflow or invoking role selects this procedure. Native auto-discovery is optional. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [SKILL.md](../../../../.github/skills/low-level-design/SKILL.md), lines 1–52. Line endings are normalized for display.

````markdown
---
name: low-level-design
description: Translate HLD into implementation-level behavior and tests.
---

# Low Level Design

## Purpose

Translate HLD into implementation-level behavior and tests.

## Trigger conditions

The HLD has a viable approach.

## Required inputs

Artifacts 01, 03, 04 and concrete source references.

## Preconditions

Interfaces and module ownership are known.

## Required tools

Read/search and artifact writing by the orchestrator.

## Execution instructions

Specify paths, symbols, signatures and data flow. Define validation, error mapping, compatibility, edge cases and state transitions. Trace each behavior to criteria and planned tests.

## Expected outputs

Artifact 05 with implementable changes and open questions.

## Verification criteria

Compare signatures and assumptions with the pinned source.

## Guardrails

Flag dependency, data or schema changes for separate approval.

## Failure handling

Return to HLD if interfaces or constraints conflict.

## Completion conditions

Developer can implement each mandatory criterion from design and references.

Follow the [shared governance policy](../../../harness/policies/governance.md) and [workflow](../../../harness/workflows/sdlc.md).
````

## D. Block-by-block explanation

### 01 · Metadata boundary

Source lines 1–4. `name` names the role or skill. Keep the folder name aligned for skills and verify profile display on the target client. `description` describes purpose so the host can present the profile or select relevant skills. It does not grant permissions.

- **Tools and memory**. The host reads metadata when discovering a supported customization; this block does not launch a tool or write state.
- **Validation**. Parse delimiters, validate the fields and manually exercise explicit loading when discovery fails.

### 02 · Low Level Design

Source lines 6–10. This block defines the scope of low-level-design. The execution block explains its main decision.


### 03 · Determine who enters this procedure and when

Source lines 12–14. Selection follows the actual phase or lifecycle condition above. Relevant wording alone cannot make this operation eligible.


### 04 · Bound the evidence supplied to this procedure

Source lines 16–18. Use reviewed HLD, actual APIs/behavior and confirmed criteria.


### 05 · Stop work on unverified prerequisites

Source lines 20–22. Establish the inputs above before acting. If a precondition is uncertain, follow the failure route.


### 06 · Enumerate the capabilities this procedure may need

Source lines 24–26. Treat the listed capabilities as an inventory requirement. Confirm the selected tool can perform this specific action inside its scope before relying on it.


### 07 · Direct the concrete work and its evidence checks

Source lines 28–30. Specify method or API contracts, errors, edge cases and testability without making source changes.


### 08 · Define what the receiving role can consume

Source lines 32–34. This is the handoff payload. The verification block explains how the caller confirms it.


### 09 · Qualify the output before it can satisfy a gate

Source lines 36–38. Link 05 interfaces and failure handling to criteria and the corresponding HLD choice. Compare the reported output with the actual source, report or tool result.


### 10 · Restrict the operation even when the capability is available

Source lines 40–42. Apply current workspace, scope and role restrictions. The following failure section identifies this skill’s specific stop condition.


### 11 · Choose the allowed alternative or blocker

Source lines 44–46. An unresolved interface assumption needs a design decision before planning or approval.


### 12 · Hand back only complete or explicitly blocked results

Source lines 48–52. Apply the verification criteria to the actual result. A blocker with preserved evidence is a valid handoff, without advancing the phase.

- **Dependencies**. [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md).

## E. Runtime behaviour

Runtime discovery is conditional on host, client version and customization type. Explicit reading follows the appropriate entry path. Native skill discovery on a compatible client can select the folder. Explicit loading delivers the same prose context. The host still owns tool execution. Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | HLD, requirements and existing interfaces |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Specify implementation behavior, errors, interfaces and tests |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Hold or use the skill-specific failure route. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Solution Architect"] --> F[".github/skills/low-level-design/SKILL.md"]
  F --> D0["harness/policies/governance.md"]
  F --> D1["harness/workflows/sdlc.md"]
  F --> O["Specify implementation behavior, errors, interfaces and tests"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At P05, Solution Architect loads `.github/skills/low-level-design/SKILL.md` with hld, requirements and existing interfaces. Apply the block above after matching the current scope. An unapproved interface change opens a planning decision, not a source edit. An example result is specify implementation behavior, errors, interfaces and tests. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Execution instructions**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Specify paths, symbols, signatures and data flow. Define validation, error mapping, compatibility, edge cases and state transitions. Trace each behavior to criteria and planned tests.
````
 
Proposed addition:

````markdown
Name the existing error mapping for each newly affected method.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/architecture.agent.md](../../../../.github/agents/architecture.agent.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

An unresolved interface assumption needs a design decision before planning or approval. See [shared verification rules](../../README.md#shared-verification-rules).

Return to [the source coverage matrix](../../README.md) or [the static checklist](../../../../tests/static-validation.md).

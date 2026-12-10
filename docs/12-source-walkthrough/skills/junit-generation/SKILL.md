# junit-generation · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [SKILL.md](../../../../.github/skills/junit-generation/SKILL.md) |
| Relative path | `.github/skills/junit-generation/SKILL.md` |
| Type / layer | Reusable procedure / phase execution |
| Primary responsibility | Create or update JUnit tests that verify approved behavior. |
| Runtime owner | Test Engineer |
| Referenced by | [.github/agents/testing.agent.md](../../../../.github/agents/testing.agent.md), [.github/prompts/generate-junit.prompt.md](../../../../.github/prompts/generate-junit.prompt.md) |
| Depends on | [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies phase execution to the declarative SDLC extension. Creating a test does not establish that the configured runner discovered it. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required when the workflow or invoking role selects this procedure. Native auto-discovery is optional. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [SKILL.md](../../../../.github/skills/junit-generation/SKILL.md), lines 1–52. Line endings are normalized for display.

~~~~~markdown
---
name: junit-generation
description: Create or update JUnit tests that verify approved behavior.
---

# Junit Generation

## Purpose

Create or update JUnit tests that verify approved behavior.

## Trigger conditions

Test design is needed or P11 is authorized.

## Required inputs

For P07, use 01 and 05–06, criteria and existing test conventions to create 07. For P11, also use approved 07, edit scope and current branch.

## Preconditions

Read-only suggestions can precede P08. File edits require P08 and the feature branch.

## Required tools

Native read/search and scoped edit after approval.

## Execution instructions

Match JUnit version and fixtures. Add positive, boundary, invalid-input and regression cases as appropriate. Use meaningful assertions and link test symbols to criteria.

## Expected outputs

Planned cases or approved tests with 08 mapping.

## Verification criteria

At P07 verify planned cases cover the criteria and name the expected runner and evidence. At P11 verify assertions, mapping and test structure. Observed discovery and results belong to P12.

## Guardrails

Do not delete or weaken tests, add dependencies without approval, or change production code here.

## Failure handling

Record missing harness or fixtures and request a design/config decision.

## Completion conditions

P07 exits with planned IDs and fixture/runner references or explicit gaps. P11 exits with implemented test references or a blocker.

Follow the [shared governance policy](../../../harness/policies/governance.md) and [workflow](../../../harness/workflows/sdlc.md).
~~~~~

## D. Block-by-block explanation

### 01 · Metadata boundary

Source lines 1–4. `name` names the role or skill. Keep the folder name aligned for skills and verify profile display on the target client. `description` describes purpose so the host can present the profile or select relevant skills. It does not grant permissions.

- **Tools and memory**. The host reads metadata when discovering a supported customization; this block does not launch a tool or write state.
- **Validation**. Parse delimiters, validate the fields and manually exercise explicit loading when discovery fails.

### 02 · Junit Generation

Source lines 6–7. This block defines the scope of junit-generation. The execution block explains its main decision.


### 03 · Determine who enters this procedure and when

Source lines 12–14. Selection follows the actual phase or lifecycle condition above. Relevant wording alone cannot make this operation eligible.


### 04 · Bound the evidence supplied to this procedure

Source lines 16–18. Use planned scenarios, active implementation, approved test paths and existing assertions.


### 05 · Stop work on unverified prerequisites

Source lines 20–22. Establish the inputs above before acting. If a precondition is uncertain, follow the failure route.


### 06 · Enumerate the capabilities this procedure may need

Source lines 24–26. Treat the listed capabilities as an inventory requirement. Confirm the selected tool can perform this specific action inside its scope before relying on it.


### 07 · Direct the concrete work and its evidence checks

Source lines 28–30. Choose meaningful positive, boundary, invalid-input and regression tests where the plan requires them. Bind each new test to a criterion.


### 08 · Define what the receiving role can consume

Source lines 32–34. This is the handoff payload. The verification block explains how the caller confirms it.


### 09 · Qualify the output before it can satisfy a gate

Source lines 36–38. Record test symbols and paths without assigning a pass before the configured runner actually discovers them. Compare the reported output with the actual source, report or tool result.


### 10 · Restrict the operation even when the capability is available

Source lines 40–42. Apply current workspace, scope and role restrictions. The following failure section identifies this skill’s specific stop condition.


### 11 · Choose the allowed alternative or blocker

Source lines 44–46. Approval to change tests does not permit production edits or weakened regression assertions.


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
| Required inputs | P07 scenarios, approved paths, framework and source contract |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Create tests preserving old assertions and link IDs to 08 |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Hold or use the skill-specific failure route. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Test Engineer"] --> F[".github/skills/junit-generation/SKILL.md"]
  F --> D0["harness/policies/governance.md"]
  F --> D1["harness/workflows/sdlc.md"]
  F --> O["Create tests preserving old assertions and link IDs to 08"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At P11, Test Engineer loads `.github/skills/junit-generation/SKILL.md` with p07 scenarios, approved paths, framework and source contract. Apply the block above after matching the current scope. Creating a test does not establish that the configured runner discovered it. An example result is create tests preserving old assertions and link ids to 08. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Execution instructions**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Match JUnit version and fixtures. Add positive, boundary, invalid-input and regression cases as appropriate. Use meaningful assertions and link test symbols to criteria.
````
 
Proposed addition:

````markdown
Add a boundary case to the planned stable test inventory when required by a criterion.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/testing.agent.md](../../../../.github/agents/testing.agent.md), [.github/prompts/generate-junit.prompt.md](../../../../.github/prompts/generate-junit.prompt.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Approval to change tests does not permit production edits or weakened regression assertions. See [shared verification rules](../../README.md#shared-verification-rules).

Return to [the source coverage matrix](../../README.md) or [the static checklist](../../../../tests/static-validation.md).

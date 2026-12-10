# security-review · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [SKILL.md](../../../../.github/skills/security-review/SKILL.md) |
| Relative path | `.github/skills/security-review/SKILL.md` |
| Type / layer | Reusable procedure / phase execution |
| Primary responsibility | Review changed application code and configuration defensively. |
| Runtime owner | Security Reviewer |
| Referenced by | [.github/agents/security-review.agent.md](../../../../.github/agents/security-review.agent.md) |
| Depends on | [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies phase execution to the declarative SDLC extension. The skill supplies defensive inspection rather than an automated scan. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required when the workflow or invoking role selects this procedure. Native auto-discovery is optional. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [SKILL.md](../../../../.github/skills/security-review/SKILL.md), lines 1–52. Line endings are normalized for display.

````markdown
---
name: security-review
description: Review changed application code and configuration defensively.
---

# Security Review

## Purpose

Review changed application code and configuration defensively.

## Trigger conditions

Code review passed and the changed boundaries are identified.

## Required inputs

Current diff, design, data classification and approved checks.

## Preconditions

Review scope and revision are known.

## Required tools

Authorized read/search and Git diff. Approved existing defensive scan evidence when available.

## Execution instructions

Inspect authorization checks, input validation, dependency changes, safe logging, privacy, error behavior and data boundaries. Record location, impact, severity and mitigation. Link approved existing scan output if observed.

## Expected outputs

Artifact 14 with control coverage, findings and disposition.

## Verification criteria

Trace findings to changed code or observed defensive checks, with unknowns labeled.

## Guardrails

Keep review defensive and read-only. Avoid secrets, attack execution and exploit construction.

## Failure handling

Block unresolved critical findings and route fixes through the approved workflow.

## Completion conditions

All applicable controls reviewed and blocking disposition recorded.

Follow the [shared governance policy](../../../harness/policies/governance.md) and [workflow](../../../harness/workflows/sdlc.md).
````

## D. Block-by-block explanation

### 01 · Metadata boundary

Source lines 1–4. `name` names the role or skill. Keep the folder name aligned for skills and verify profile display on the target client. `description` describes purpose so the host can present the profile or select relevant skills. It does not grant permissions.

- **Tools and memory**. The host reads metadata when discovering a supported customization; this block does not launch a tool or write state.
- **Validation**. Parse delimiters, validate the fields and manually exercise explicit loading when discovery fails.

### 02 · Security Review

Source lines 6–10. This block defines the scope of security-review. The execution block explains its main decision.


### 03 · Determine who enters this procedure and when

Source lines 12–14. Selection follows the actual phase or lifecycle condition above. Relevant wording alone cannot make this operation eligible.


### 04 · Bound the evidence supplied to this procedure

Source lines 16–18. Verify current trust boundaries, approved diff and the defensive review scope.


### 05 · Stop work on unverified prerequisites

Source lines 20–22. Establish the inputs above before acting. If a precondition is uncertain, follow the failure route.


### 06 · Enumerate the capabilities this procedure may need

Source lines 24–26. Treat the listed capabilities as an inventory requirement. Confirm the selected tool can perform this specific action inside its scope before relying on it.


### 07 · Direct the concrete work and its evidence checks

Source lines 28–30. Inspect changed code/configuration for validation, authorization and sensitive material handling in read-only mode.


### 08 · Define what the receiving role can consume

Source lines 32–34. This is the handoff payload. The verification block explains how the caller confirms it.


### 09 · Qualify the output before it can satisfy a gate

Source lines 36–38. Return 14 with finding location, severity, impact and suggested mitigation. Compare the reported output with the actual source, report or tool result.


### 10 · Restrict the operation even when the capability is available

Source lines 40–42. Apply current workspace, scope and role restrictions. The following failure section identifies this skill’s specific stop condition.


### 11 · Choose the allowed alternative or blocker

Source lines 44–46. Do not treat a review as a scanner run or exercise offensive actions.


### 12 · Hand back only complete or explicitly blocked results

Source lines 48–52. Apply the verification criteria to the actual result. A blocker with preserved evidence is a valid handoff, without advancing the phase.

- **Dependencies**. [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md).

## E. Runtime behaviour

Runtime discovery is conditional on host, client version and customization type. Explicit reading follows the appropriate entry path. Native skill discovery on a compatible client can select the folder. Explicit loading delivers the same prose context. The host still owns tool execution. Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Current diff, trust boundaries and scope |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Identify risks and defensive mitigations with evidence |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Hold or use the skill-specific failure route. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Security Reviewer"] --> F[".github/skills/security-review/SKILL.md"]
  F --> D0["harness/policies/governance.md"]
  F --> D1["harness/workflows/sdlc.md"]
  F --> O["Identify risks and defensive mitigations with evidence"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At P15, Security Reviewer loads `.github/skills/security-review/SKILL.md` with current diff, trust boundaries and scope. Apply the block above after matching the current scope. The skill supplies defensive inspection rather than an automated scan. An example result is identify risks and defensive mitigations with evidence. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Execution instructions**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Inspect authorization checks, input validation, dependency changes, safe logging, privacy, error behavior and data boundaries. Record location, impact, severity and mitigation. Link approved existing scan output if observed.
````
 
Proposed addition:

````markdown
Require a redacted citation when reviewing a changed data flow.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/security-review.agent.md](../../../../.github/agents/security-review.agent.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Do not treat a review as a scanner run or exercise offensive actions. See [shared verification rules](../../README.md#shared-verification-rules).

Return to [the source coverage matrix](../../README.md) or [the static checklist](../../../../tests/static-validation.md).

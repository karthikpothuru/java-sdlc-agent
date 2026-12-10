# execution-recovery · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [SKILL.md](../../../../.github/skills/execution-recovery/SKILL.md) |
| Relative path | `.github/skills/execution-recovery/SKILL.md` |
| Type / layer | Reusable procedure / phase execution |
| Primary responsibility | Reconcile interrupted or resumed GitHub Copilot executions against actual repository and approval evidence. |
| Runtime owner | SDLC Orchestrator |
| Referenced by | [.github/agents/sdlc-orchestrator.agent.md](../../../../.github/agents/sdlc-orchestrator.agent.md), [.github/skills/test-execution/SKILL.md](../../../../.github/skills/test-execution/SKILL.md), [harness/architecture/skills.md](../../../../harness/architecture/skills.md) |
| Depends on | [harness/recovery/resume.md](../../../../harness/recovery/resume.md), [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies phase execution to the declarative SDLC extension. No intent marker can prove an interrupted tool was never started. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required when the workflow or invoking role selects this procedure. Native auto-discovery is optional. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [SKILL.md](../../../../.github/skills/execution-recovery/SKILL.md), lines 1–52. Line endings are normalized for display.

````markdown
---
name: execution-recovery
description: Reconcile interrupted or resumed GitHub Copilot executions against actual repository and approval evidence.
---

# Execution Recovery

## Purpose

Recover the next valid incomplete phase while preserving existing effects and work.

## Trigger conditions

Fresh Copilot session, interruption, inconsistent state or uncertain operation outcome.

## Required inputs

Exact Jira key and execution ID, canonical root, authorized scope, chain, approval evidence and current Git/tool results.

## Preconditions

Repository identity is independently established and the prior writer has stopped.

## Required tools

Native Copilot file tools and approved read-only Git or build-evidence inspection. Retried operations use normally approved tools.

## Execution instructions

Apply the [resume procedure](../../../harness/recovery/resume.md). Validate the latest chain and actual Git state, independently verify approvals, then classify pending effects. Record verified prior work, reconcile attempts and invalidations, and checkpoint before reentry.

## Expected outputs

RECOVERY checkpoint and earliest eligible incomplete phase, or a sanitized blocker.

## Verification criteria

Correlate each prior result with an exact effect or test invocation and current revision.

## Guardrails

Never repeat a verified completed operation or override user changes to match persisted state.

## Failure handling

If effect, authority, ownership or canonical state is uncertain, preserve records and pause for resolution.

## Completion conditions

Reenter with validated prerequisites and approval, or report the precise blocker.

Follow the [shared governance policy](../../../harness/policies/governance.md) and [workflow](../../../harness/workflows/sdlc.md).
````

## D. Block-by-block explanation

### 01 · Metadata boundary

Source lines 1–4. `name` names the role or skill. Keep the folder name aligned for skills and verify profile display on the target client. `description` describes purpose so the host can present the profile or select relevant skills. It does not grant permissions.

- **Tools and memory**. The host reads metadata when discovering a supported customization; this block does not launch a tool or write state.
- **Validation**. Parse delimiters, validate the fields and manually exercise explicit loading when discovery fails.

### 02 · Execution Recovery

Source lines 6–10. This block defines the scope of execution-recovery. The execution block explains its main decision.


### 03 · Determine who enters this procedure and when

Source lines 12–14. Selection follows the actual phase or lifecycle condition above. Relevant wording alone cannot make this operation eligible.


### 04 · Bound the evidence supplied to this procedure

Source lines 16–18. Bind the canonical root and exact run identity, and verify the prior writer has stopped.


### 05 · Stop work on unverified prerequisites

Source lines 20–22. Establish the inputs above before acting. If a precondition is uncertain, follow the failure route.


### 06 · Enumerate the capabilities this procedure may need

Source lines 24–26. Treat the listed capabilities as an inventory requirement. Confirm the selected tool can perform this specific action inside its scope before relying on it.


### 07 · Direct the concrete work and its evidence checks

Source lines 28–30. Match unresolved intent, actual branch/index/working tree and independently verified approvals before accepting a postcondition.

- **Dependencies**. [harness/recovery/resume.md](../../../../harness/recovery/resume.md).

### 08 · Define what the receiving role can consume

Source lines 32–34. This is the handoff payload. The verification block explains how the caller confirms it.


### 09 · Qualify the output before it can satisfy a gate

Source lines 36–38. Use the same operation ID for a verified effect and a new linked ID for an eligible retry. Do not reset consumed attempts. Compare the reported output with the actual source, report or tool result.


### 10 · Restrict the operation even when the capability is available

Source lines 40–42. Apply current workspace, scope and role restrictions. The following failure section identifies this skill’s specific stop condition.


### 11 · Choose the allowed alternative or blocker

Source lines 44–46. Pause if ownership, scope or old process state cannot be established. An older valid head cannot erase an uncertain later effect.


### 12 · Hand back only complete or explicitly blocked results

Source lines 48–52. Apply the verification criteria to the actual result. A blocker with preserved evidence is a valid handoff, without advancing the phase.

- **Dependencies**. [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md).

## E. Runtime behaviour

Runtime discovery is conditional on host, client version and customization type. Explicit reading follows the appropriate entry path. Native skill discovery on a compatible client can select the folder. Explicit loading delivers the same prose context. The host still owns tool execution. Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Exact run IDs, current Git facts, approval and pending intents |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Adopt a verified postcondition or block uncertain effects |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Hold or use the skill-specific failure route. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["SDLC Orchestrator"] --> F[".github/skills/execution-recovery/SKILL.md"]
  F --> D0["harness/recovery/resume.md"]
  F --> D1["harness/policies/governance.md"]
  F --> O["Adopt a verified postcondition or block uncertain effects"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At fresh chat or interrupted effect, SDLC Orchestrator loads `.github/skills/execution-recovery/SKILL.md` with exact run ids, current git facts, approval and pending intents. Apply the block above after matching the current scope. No intent marker can prove an interrupted tool was never started. An example result is adopt a verified postcondition or block uncertain effects. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Execution instructions**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Apply the [resume procedure](../../../harness/recovery/resume.md). Validate the latest chain and actual Git state, independently verify approvals, then classify pending effects. Record verified prior work, reconcile attempts and invalidations, and checkpoint before reentry.
````
 
Proposed addition:

````markdown
Record whether the old process has exited before considering another build.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/sdlc-orchestrator.agent.md](../../../../.github/agents/sdlc-orchestrator.agent.md), [.github/skills/test-execution/SKILL.md](../../../../.github/skills/test-execution/SKILL.md), [harness/architecture/skills.md](../../../../harness/architecture/skills.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Pause if ownership, scope or old process state cannot be established. An older valid head cannot erase an uncertain later effect. See [shared verification rules](../../README.md#shared-verification-rules).

Return to [the source coverage matrix](../../README.md) or [the static checklist](../../../../tests/static-validation.md).

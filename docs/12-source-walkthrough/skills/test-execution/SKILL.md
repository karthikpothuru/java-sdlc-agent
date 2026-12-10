# test-execution · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [SKILL.md](../../../../.github/skills/test-execution/SKILL.md) |
| Relative path | `.github/skills/test-execution/SKILL.md` |
| Type / layer | Reusable procedure / phase execution |
| Primary responsibility | Run required JUnit suites and Maven or Gradle verification with fresh evidence. |
| Runtime owner | Test Engineer |
| Referenced by | [.github/agents/testing.agent.md](../../../../.github/agents/testing.agent.md) |
| Depends on | [harness/memory/checkpoints.md](../../../../harness/memory/checkpoints.md), [.github/skills/execution-recovery/SKILL.md](../../../../.github/skills/execution-recovery/SKILL.md), [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies phase execution to the declarative SDLC extension. A previous report with matching test names is stale if it predates the invocation. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required when the workflow or invoking role selects this procedure. Native auto-discovery is optional. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [SKILL.md](../../../../.github/skills/test-execution/SKILL.md), lines 1–54. Line endings are normalized for display.

````markdown
---
name: test-execution
description: Run required JUnit suites and Maven or Gradle verification with fresh evidence.
---

# Test Execution

## Purpose

Run required JUnit suites and Maven or Gradle verification with fresh evidence.

## Trigger conditions

P11 is complete or P13 has a repair to verify.

## Required inputs

Approved commands, module, JDK, branch and planned tests.

## Preconditions

Trusted wrapper and build files have been inspected and command approval is valid.

## Required tools

Approved PowerShell terminal and generated reports.

## Execution instructions

Record pre-run report state and an input fingerprint from HEAD and the changed source, test and build files, including relevant untracked files. Before each configured focused check or required build command, have the orchestrator verify its [intent checkpoint](../../../harness/memory/checkpoints.md). Use a unique operation ID and preserve invocation-specific evidence and outcome before the next command. For interruption, follow [execution recovery](../execution-recovery/SKILL.md). Capture exit codes and inspect fresh per-suite reports for discovered, passed, failed, skipped and errored tests. Confirm the inputs still match after execution. If they changed, identify the affected results as stale.

Use the repository's configured command lines. Typical Windows Maven wrapper commands are `.\mvnw.cmd -Dtest=ProductControllerTest test` and `.\mvnw.cmd verify`. Typical Gradle wrapper commands are `.\gradlew.bat test --tests '*ProductControllerTest'` and `.\gradlew.bat build`. Qualify the modules and task names when the repository requires it. Check Maven Surefire/Failsafe and Gradle test XML reports where configured, and record any required command prevented by an earlier failure.

## Expected outputs

Artifact 12 and test evidence in 08 and 11.

## Verification criteria

Confirm reports were produced by the current run and mandatory suites executed. Validate report scope against the plan.

## Guardrails

Do not use skipped tests or stale artifacts as proof. Do not widen network access.

## Failure handling

Classify build or test failure and hand off to P13. Mark unknown or unavailable measurements explicitly.

## Completion conditions

All required checks have observed outcomes tied to the current revision.

Follow the [shared governance policy](../../../harness/policies/governance.md) and [workflow](../../../harness/workflows/sdlc.md).
````

## D. Block-by-block explanation

### 01 · Metadata boundary

Source lines 1–4. `name` names the role or skill. Keep the folder name aligned for skills and verify profile display on the target client. `description` describes purpose so the host can present the profile or select relevant skills. It does not grant permissions.

- **Tools and memory**. The host reads metadata when discovering a supported customization; this block does not launch a tool or write state.
- **Validation**. Parse delimiters, validate the fields and manually exercise explicit loading when discovery fails.

### 02 · Test Execution

Source lines 6–10. This block defines the scope of test-execution. The execution block explains its main decision.


### 03 · Determine who enters this procedure and when

Source lines 12–14. Selection follows the actual phase or lifecycle condition above. Relevant wording alone cannot make this operation eligible.


### 04 · Bound the evidence supplied to this procedure

Source lines 16–18. Verify the approved command, tested revision and baseline report state before invoking a runner.


### 05 · Stop work on unverified prerequisites

Source lines 20–22. Establish the inputs above before acting. If a precondition is uncertain, follow the failure route.


### 06 · Enumerate the capabilities this procedure may need

Source lines 24–26. Treat the listed capabilities as an inventory requirement. Confirm the selected tool can perform this specific action inside its scope before relying on it.


### 07 · Direct the concrete work and its evidence checks

Source lines 28–32. Persist intent, run the approved focused and required wider verification, and inspect report freshness, discovery and counts separately from exit status.

- **Dependencies**. [harness/memory/checkpoints.md](../../../../harness/memory/checkpoints.md), [.github/skills/execution-recovery/SKILL.md](../../../../.github/skills/execution-recovery/SKILL.md).

### 08 · Define what the receiving role can consume

Source lines 34–36. This is the handoff payload. The verification block explains how the caller confirms it.


### 09 · Qualify the output before it can satisfy a gate

Source lines 38–40. Record 12 and the operation outcome. Keep P12 open while a required command or result is outstanding. Compare the reported output with the actual source, report or tool result.


### 10 · Restrict the operation even when the capability is available

Source lines 42–44. Apply current workspace, scope and role restrictions. The following failure section identifies this skill’s specific stop condition.


### 11 · Choose the allowed alternative or blocker

Source lines 46–48. A previous report with matching suite names cannot be adopted. Reconcile uncertain process state before retrying.


### 12 · Hand back only complete or explicitly blocked results

Source lines 50–54. Apply the verification criteria to the actual result. A blocker with preserved evidence is a valid handoff, without advancing the phase.

- **Dependencies**. [harness/policies/governance.md](../../../../harness/policies/governance.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md).

## E. Runtime behaviour

Runtime discovery is conditional on host, client version and customization type. Explicit reading follows the appropriate entry path. Native skill discovery on a compatible client can select the folder. Explicit loading delivers the same prose context. The host still owns tool execution. Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Approved build commands, tested revision and report paths |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Collect exits and fresh reports bound to the inputs |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Hold or use the skill-specific failure route. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Test Engineer"] --> F[".github/skills/test-execution/SKILL.md"]
  F --> D0["harness/memory/checkpoints.md"]
  F --> D1[".github/skills/execution-recovery/SKILL.md"]
  F --> O["Collect exits and fresh reports bound to the inputs"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At P12, Test Engineer loads `.github/skills/test-execution/SKILL.md` with approved build commands, tested revision and report paths. Apply the block above after matching the current scope. A previous report with matching test names is stale if it predates the invocation. An example result is collect exits and fresh reports bound to the inputs. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Execution instructions**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Record pre-run report state and an input fingerprint from HEAD and the changed source, test and build files, including relevant untracked files. Before each configured focused check or required build command, have the orchestrator verify its [intent checkpoint](../../../harness/memory/checkpoints.md). Use a unique operation ID and preserve invocation-specific evidence and outcome before the next command. For interruption, follow [execution recovery](../execution-recovery/SKILL.md). Capture exit codes and inspect fresh per-suite reports for discovered, passed, failed, skipped and errored tests. Confirm the inputs still match after execution. If they changed, identify the affected results as stale.
````
 
Proposed addition:

````markdown
Record the invocation ID in the evidence accompanying the required-suite report.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/testing.agent.md](../../../../.github/agents/testing.agent.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

A previous report with matching suite names cannot be adopted. Reconcile uncertain process state before retrying. See [shared verification rules](../../README.md#shared-verification-rules).

Return to [the source coverage matrix](../../README.md) or [the static checklist](../../../../tests/static-validation.md).

# Guardrail checklist · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [checklist.md](../../../harness/guardrails/checklist.md) |
| Relative path | `harness/guardrails/checklist.md` |
| Type / layer | Policy contract / authorization and containment |
| Primary responsibility | Policy contract for Guardrail checklist. |
| Runtime owner | SDLC Orchestrator and every scoped role; independent operator/administrator controls |
| Referenced by | None listed. |
| Depends on | [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/policies/governance.md](../../../harness/policies/governance.md), [harness/recovery/resume.md](../../../harness/recovery/resume.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies authorization and containment to the declarative SDLC extension. It supplies the contract used at authorization and containment. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [checklist.md](../../../harness/guardrails/checklist.md), lines 1–3. Line endings are normalized for display.

````markdown
# Guardrail checklist

Before tools, confirm scope, workspace trust, resolved paths, permitted tool/command, data classification and outbound destinations. Before an operation with side effects, verify applicable approval ID, scope revision and current branch/HEAD, then verify its [persisted intent](../memory/checkpoints.md). Review false-success risks after builds, including skipped suites, stale reports and partial output. At a blocker, preserve user work, persist observed evidence, and state the smallest decision or remediation needed. Use [policy](../policies/governance.md) for gate rules and [recovery](../recovery/resume.md) for reconciliation.
````

## D. Block-by-block explanation

### 01 · Guardrail checklist

Source lines 1–3. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Dependencies**. [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/policies/governance.md](../../../harness/policies/governance.md), [harness/recovery/resume.md](../../../harness/recovery/resume.md).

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
  H["SDLC Orchestrator and every scoped role; independent operator/admini"] --> F["harness/guardrails/checklist.md"]
  F --> D0["harness/memory/checkpoints.md"]
  F --> D1["harness/policies/governance.md"]
  F --> O["Allowed scoped action or explicit blocker"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At authorization and containment, SDLC Orchestrator and every scoped role; independent operator/administrator controls loads `harness/guardrails/checklist.md` with requested operation, resolved root and current trusted approval. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is allowed scoped action or explicit blocker. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Guardrail checklist**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Before tools, confirm scope, workspace trust, resolved paths, permitted tool/command, data classification and outbound destinations. Before an operation with side effects, verify applicable approval ID, scope revision and current branch/HEAD, then verify its [persisted intent](../memory/checkpoints.md). Review false-success risks after builds, including skipped suites, stale reports and partial output. At a blocker, preserve user work, persist observed evidence, and state the smallest decision or remediation needed. Use [policy](../policies/governance.md) for gate rules and [recovery](../recovery/resume.md) for reconciliation.
````
 
Proposed addition:

````markdown
When the operation is blocked, record the exact unmet precondition without copying sensitive source text.
````

This adds an explicit evidence check to this file’s contract. Review No direct package link, verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

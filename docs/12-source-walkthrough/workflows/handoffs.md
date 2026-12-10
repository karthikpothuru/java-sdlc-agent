# Specialist handoffs · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [handoffs.md](../../../harness/workflows/handoffs.md) |
| Relative path | `harness/workflows/handoffs.md` |
| Type / layer | Workflow specification / phase control |
| Primary responsibility | Workflow specification for Specialist handoffs. |
| Runtime owner | SDLC Orchestrator and relevant role |
| Referenced by | [.github/agents/architecture.agent.md](../../../.github/agents/architecture.agent.md), [.github/agents/code-analysis.agent.md](../../../.github/agents/code-analysis.agent.md), [.github/agents/code-review.agent.md](../../../.github/agents/code-review.agent.md), [.github/agents/development.agent.md](../../../.github/agents/development.agent.md), [.github/agents/evaluation.agent.md](../../../.github/agents/evaluation.agent.md), [.github/agents/reporting.agent.md](../../../.github/agents/reporting.agent.md), [.github/agents/requirements.agent.md](../../../.github/agents/requirements.agent.md), [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [.github/agents/security-review.agent.md](../../../.github/agents/security-review.agent.md), [.github/agents/testing.agent.md](../../../.github/agents/testing.agent.md), [harness/architecture/skills.md](../../../harness/architecture/skills.md), [harness/workflows/sdlc.md](../../../harness/workflows/sdlc.md) |
| Depends on | [.github/agents/requirements.agent.md](../../../.github/agents/requirements.agent.md), [.github/agents/code-analysis.agent.md](../../../.github/agents/code-analysis.agent.md), [.github/agents/architecture.agent.md](../../../.github/agents/architecture.agent.md), [.github/agents/testing.agent.md](../../../.github/agents/testing.agent.md), [.github/agents/development.agent.md](../../../.github/agents/development.agent.md), [.github/agents/code-review.agent.md](../../../.github/agents/code-review.agent.md), [.github/agents/security-review.agent.md](../../../.github/agents/security-review.agent.md), [.github/agents/evaluation.agent.md](../../../.github/agents/evaluation.agent.md), [.github/agents/reporting.agent.md](../../../.github/agents/reporting.agent.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies phase control to the declarative SDLC extension. It supplies the contract used at phase control. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [handoffs.md](../../../harness/workflows/handoffs.md), lines 1–18. Line endings are normalized for display.

~~~~~markdown
# Specialist handoffs

| Phase | Owner | Scoped input | Returned artifact |
|---|---|---|---|
| P02 | [Requirements](../../.github/agents/requirements.agent.md) | Validated story key, Jira entitlement, approved source | Versioned Jira receipts, 01 and 08 criteria |
| P03–P04 | [Code analysis](../../.github/agents/code-analysis.agent.md) | Pinned base, requirements and repository boundary | 02, 03 |
| P05–P06 | [Architecture](../../.github/agents/architecture.agent.md) | Requirements, inventory, impact and conventions | 04, 05, 06 |
| P07 | [Testing](../../.github/agents/testing.agent.md) | 01, 05–06, criteria and bounded test context | 07 and planned 08 test IDs |
| P11–P12 | [Testing](../../.github/agents/testing.agent.md) | Approved 07, criteria, current diff, paths and commands | 08 test mappings and 12 observed results |
| P10, P13 | [Development](../../.github/agents/development.agent.md) | Signed-off scope, LLD, diff and observed failure | 15 and repair notes |
| P14 | [Code review](../../.github/agents/code-review.agent.md) | Current diff, design and test evidence | 13 |
| P15 | [Security review](../../.github/agents/security-review.agent.md) | Current diff, boundaries and controls | 14 |
| P16–P17 | [Evaluation](../../.github/agents/evaluation.agent.md) | Traceability and revision-scoped evidence | 08, 16 |
| P18 or interim | [Reporting](../../.github/agents/reporting.agent.md) | Redacted state, evidence and outcomes | 15, 17 or interim report |

The orchestrator directly owns P01, P08 and P09 and every state update. Each request includes Jira key, execution ID, phase ID, selected checkpoint generation, relevant context references, scope revision and allowed tools/actions. Each response returns role, phase ID, result, artifact-ready content or approved file paths, evidence references, risks, and next decision. A specialist cannot widen scope, grant authorization or advance state.

For native use, confirm the JetBrains subagent setting and observed invocation first. Delegate only bounded read-only work with enforceable tool scope, such as architecture or review. Use the same contract in the main session for all other work. The orchestrator verifies results and writes shared artifacts. Record observed native invocation or sequential role execution for each handoff. Concurrent write ownership is prohibited.
~~~~~

## D. Block-by-block explanation

### 01 · Specialist handoffs

Source lines 1–18. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Dependencies**. [.github/agents/requirements.agent.md](../../../.github/agents/requirements.agent.md), [.github/agents/code-analysis.agent.md](../../../.github/agents/code-analysis.agent.md), [.github/agents/architecture.agent.md](../../../.github/agents/architecture.agent.md), [.github/agents/testing.agent.md](../../../.github/agents/testing.agent.md), [.github/agents/development.agent.md](../../../.github/agents/development.agent.md), [.github/agents/code-review.agent.md](../../../.github/agents/code-review.agent.md), [.github/agents/security-review.agent.md](../../../.github/agents/security-review.agent.md), [.github/agents/evaluation.agent.md](../../../.github/agents/evaluation.agent.md), [.github/agents/reporting.agent.md](../../../.github/agents/reporting.agent.md).

**Role interface.** The named specialist receives Jira key, execution ID, phase, selected generation, scope revision, input and allowed actions. It returns artifact-ready findings or permitted paths and evidence, risks and next decision.

**Ownership.** P01/P08/P09 and shared state stay with the orchestrator. Native delegation needs supported, enforceable read-only access and observed invocation. A proposed behavior or specialist's approval claim cannot broaden scope.

## E. Runtime behaviour

The model follows the phase/role contract. Mermaid is a diagram. Git/runner observations and permissions are external results.  Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Current phase, evidence, prerequisites and approval |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Eligible next state and verified phase exit or blocker |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Stop or take the documented conditional, invalidation or recovery edge. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["SDLC Orchestrator and relevant role"] --> F["harness/workflows/handoffs.md"]
  F --> D0[".github/agents/requirements.agent.md"]
  F --> D1[".github/agents/code-analysis.agent.md"]
  F --> O["Eligible next state and verified phase exit or blocker"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At phase control, SDLC Orchestrator and relevant role loads `harness/workflows/handoffs.md` with current phase, evidence, prerequisites and approval. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is eligible next state and verified phase exit or blocker. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Specialist handoffs**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
The orchestrator directly owns P01, P08 and P09 and every state update. Each request includes Jira key, execution ID, phase ID, selected checkpoint generation, relevant context references, scope revision and allowed tools/actions. Each response returns role, phase ID, result, artifact-ready content or approved file paths, evidence references, risks, and next decision. A specialist cannot widen scope, grant authorization or advance state.
````
 
Proposed addition:

````markdown
Cite the dependency evidence and explicit invalidation record whenever a previously completed phase is reopened.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/testing.agent.md](../../../.github/agents/testing.agent.md), [.github/agents/security-review.agent.md](../../../.github/agents/security-review.agent.md), [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

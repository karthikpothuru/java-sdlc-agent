# Artifact and memory templates · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [README.md](../../../../harness/templates/README.md) |
| Relative path | `harness/templates/README.md` |
| Type / layer | Artifact layout / evidence interchange |
| Primary responsibility | Artifact layout for Artifact and memory templates. |
| Runtime owner | Owning phase role proposes content; orchestrator owns persistence |
| Referenced by | [.github/agents/sdlc-orchestrator.agent.md](../../../../.github/agents/sdlc-orchestrator.agent.md), [artifacts/README.md](../../../../artifacts/README.md), [harness/observability/evidence.md](../../../../harness/observability/evidence.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md) |
| Depends on | [harness/templates/requirements-analysis.md](../../../../harness/templates/requirements-analysis.md), [harness/templates/repository-analysis.md](../../../../harness/templates/repository-analysis.md), [harness/templates/impact-analysis.md](../../../../harness/templates/impact-analysis.md), [harness/templates/high-level-design.md](../../../../harness/templates/high-level-design.md), [harness/templates/low-level-design.md](../../../../harness/templates/low-level-design.md), [harness/templates/implementation-plan.md](../../../../harness/templates/implementation-plan.md), [harness/templates/test-plan.md](../../../../harness/templates/test-plan.md), [harness/templates/requirements-traceability.md](../../../../harness/templates/requirements-traceability.md), [harness/templates/execution-state.md](../../../../harness/templates/execution-state.md), [harness/templates/approval-register.md](../../../../harness/templates/approval-register.md), [harness/templates/execution-log.md](../../../../harness/templates/execution-log.md), [harness/templates/test-execution-report.md](../../../../harness/templates/test-execution-report.md), [harness/templates/code-review-report.md](../../../../harness/templates/code-review-report.md), [harness/templates/security-review-report.md](../../../../harness/templates/security-review-report.md), [harness/templates/code-modification-report.md](../../../../harness/templates/code-modification-report.md), [harness/templates/agent-evaluation-report.md](../../../../harness/templates/agent-evaluation-report.md), [harness/templates/final-execution-report.md](../../../../harness/templates/final-execution-report.md), [harness/templates/checkpoint.md](../../../../harness/templates/checkpoint.md), [harness/memory/checkpoints.md](../../../../harness/memory/checkpoints.md), [harness/templates/project-context.md](../../../../harness/templates/project-context.md), [harness/templates/requirement-context.md](../../../../harness/templates/requirement-context.md), [harness/templates/repository-context.md](../../../../harness/templates/repository-context.md), [harness/templates/architecture-context.md](../../../../harness/templates/architecture-context.md), [harness/templates/decision-register.md](../../../../harness/templates/decision-register.md), [harness/templates/failure-history.md](../../../../harness/templates/failure-history.md), [harness/templates/session-summary.md](../../../../harness/templates/session-summary.md), [harness/templates/context-manifest.md](../../../../harness/templates/context-manifest.md), [harness/templates/agent-activity-log.md](../../../../harness/templates/agent-activity-log.md), [harness/templates/tool-execution-log.md](../../../../harness/templates/tool-execution-log.md), [harness/templates/error-register.md](../../../../harness/templates/error-register.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies evidence interchange to the declarative SDLC extension. It supplies the contract used at artifact creation and verification. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required when the corresponding mandatory artifact applies; supplementary records depend on the scenario. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [README.md](../../../../harness/templates/README.md), lines 1–39. Line endings are normalized for display.

````markdown
# Artifact and memory templates

Copy templates to the authorized execution folder using the filenames below. Replace guidance with actual content and add one row per observed item. Supplementary records use the template basename. Preserve link integrity when copying by using relative links within the new execution directory and workspace-relative file paths for code evidence. A missing mandatory artifact is a blocker or evaluation deficiency.

| Execution filename | Template |
|---|---|
| `01-requirements-analysis.md` | [requirements-analysis](requirements-analysis.md) |
| `02-repository-analysis.md` | [repository-analysis](repository-analysis.md) |
| `03-impact-analysis.md` | [impact-analysis](impact-analysis.md) |
| `04-high-level-design.md` | [high-level-design](high-level-design.md) |
| `05-low-level-design.md` | [low-level-design](low-level-design.md) |
| `06-implementation-plan.md` | [implementation-plan](implementation-plan.md) |
| `07-test-plan.md` | [test-plan](test-plan.md) |
| `08-requirements-traceability.md` | [requirements-traceability](requirements-traceability.md) |
| `09-execution-state.md` | [execution-state](execution-state.md) |
| `10-approval-register.md` | [approval-register](approval-register.md) |
| `11-execution-log.md` | [execution-log](execution-log.md) |
| `12-test-execution-report.md` | [test-execution-report](test-execution-report.md) |
| `13-code-review-report.md` | [code-review-report](code-review-report.md) |
| `14-security-review-report.md` | [security-review-report](security-review-report.md) |
| `15-code-modification-report.md` | [code-modification-report](code-modification-report.md) |
| `16-agent-evaluation-report.md` | [agent-evaluation-report](agent-evaluation-report.md) |
| `17-final-execution-report.md` | [final-execution-report](final-execution-report.md) |

## Supplemental records

- [checkpoint](checkpoint.md), stored as `checkpoints/<six-digit-generation>.md` under the selected run. See [checkpoint selection and validation](../memory/checkpoints.md).

- [project-context](project-context.md)
- [requirement-context](requirement-context.md)
- [repository-context](repository-context.md)
- [architecture-context](architecture-context.md)
- [decision-register](decision-register.md)
- [failure-history](failure-history.md)
- [session-summary](session-summary.md)
- [context-manifest](context-manifest.md)
- [agent-activity-log](agent-activity-log.md)
- [tool-execution-log](tool-execution-log.md)
- [error-register](error-register.md)
````

## D. Block-by-block explanation

### 01 · Artifact and memory templates

Source lines 1–23. Read this block together with the following contract sections. It provides the artifact context for the named inputs and outputs.

- **Dependencies**. [harness/templates/requirements-analysis.md](../../../../harness/templates/requirements-analysis.md), [harness/templates/repository-analysis.md](../../../../harness/templates/repository-analysis.md), [harness/templates/impact-analysis.md](../../../../harness/templates/impact-analysis.md), [harness/templates/high-level-design.md](../../../../harness/templates/high-level-design.md), [harness/templates/low-level-design.md](../../../../harness/templates/low-level-design.md), [harness/templates/implementation-plan.md](../../../../harness/templates/implementation-plan.md), [harness/templates/test-plan.md](../../../../harness/templates/test-plan.md), [harness/templates/requirements-traceability.md](../../../../harness/templates/requirements-traceability.md), [harness/templates/execution-state.md](../../../../harness/templates/execution-state.md), [harness/templates/approval-register.md](../../../../harness/templates/approval-register.md), [harness/templates/execution-log.md](../../../../harness/templates/execution-log.md), [harness/templates/test-execution-report.md](../../../../harness/templates/test-execution-report.md), [harness/templates/code-review-report.md](../../../../harness/templates/code-review-report.md), [harness/templates/security-review-report.md](../../../../harness/templates/security-review-report.md), [harness/templates/code-modification-report.md](../../../../harness/templates/code-modification-report.md), [harness/templates/agent-evaluation-report.md](../../../../harness/templates/agent-evaluation-report.md), [harness/templates/final-execution-report.md](../../../../harness/templates/final-execution-report.md).

### 02 · Supplemental records

Source lines 25–39. Read this block together with the following contract sections. It provides the artifact context for the named inputs and outputs.

- **Dependencies**. [harness/templates/checkpoint.md](../../../../harness/templates/checkpoint.md), [harness/memory/checkpoints.md](../../../../harness/memory/checkpoints.md), [harness/templates/project-context.md](../../../../harness/templates/project-context.md), [harness/templates/requirement-context.md](../../../../harness/templates/requirement-context.md), [harness/templates/repository-context.md](../../../../harness/templates/repository-context.md), [harness/templates/architecture-context.md](../../../../harness/templates/architecture-context.md), [harness/templates/decision-register.md](../../../../harness/templates/decision-register.md), [harness/templates/failure-history.md](../../../../harness/templates/failure-history.md), [harness/templates/session-summary.md](../../../../harness/templates/session-summary.md), [harness/templates/context-manifest.md](../../../../harness/templates/context-manifest.md), [harness/templates/agent-activity-log.md](../../../../harness/templates/agent-activity-log.md), [harness/templates/tool-execution-log.md](../../../../harness/templates/tool-execution-log.md), [harness/templates/error-register.md](../../../../harness/templates/error-register.md).

## E. Runtime behaviour

The file is a copyable Markdown form. Neither template fields nor links supply authorization or automatic validation.  Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Verified identity, phase and matching upstream observations |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Run-local Markdown artifact using the given fields |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Record unknown explicitly and avoid claiming a missing result. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Owning phase role proposes content; orchestrator owns persistence"] --> F["harness/templates/README.md"]
  F --> D0["harness/templates/requirements-analysis.md"]
  F --> D1["harness/templates/repository-analysis.md"]
  F --> O["Run-local Markdown artifact using the given fields"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At artifact creation and verification, Owning phase role proposes content; orchestrator owns persistence loads `harness/templates/README.md` with verified identity, phase and matching upstream observations. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is run-local markdown artifact using the given fields. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Artifact and memory templates**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Copy templates to the authorized execution folder using the filenames below. Replace guidance with actual content and add one row per observed item. Supplementary records use the template basename. Preserve link integrity when copying by using relative links within the new execution directory and workspace-relative file paths for code evidence. A missing mandatory artifact is a blocker or evaluation deficiency.
````
 
Proposed addition:

````markdown
Keep original evidence references when a later record supersedes this artifact.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/sdlc-orchestrator.agent.md](../../../../.github/agents/sdlc-orchestrator.agent.md), [harness/workflows/sdlc.md](../../../../harness/workflows/sdlc.md), [harness/observability/evidence.md](../../../../harness/observability/evidence.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Verify identity and revision before reusing any artifact. A completed-looking template is not evidence by itself. See [shared verification rules](../../README.md#shared-verification-rules).

Return to [the source coverage matrix](../../README.md) or [the static checklist](../../../../tests/static-validation.md).

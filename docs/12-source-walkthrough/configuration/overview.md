# Enterprise architecture · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [overview.md](../../../harness/architecture/overview.md) |
| Relative path | `harness/architecture/overview.md` |
| Type / layer | Supporting architecture or evidence guidance / operational documentation |
| Primary responsibility | Supporting architecture or evidence guidance for Enterprise architecture. |
| Runtime owner | Maintainer or orchestrator reads the referenced contract |
| Referenced by | None listed. |
| Depends on | [harness/memory/model.md](../../../harness/memory/model.md), [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/context/selection.md](../../../harness/context/selection.md), [harness/recovery/resume.md](../../../harness/recovery/resume.md), [harness/observability/evidence.md](../../../harness/observability/evidence.md), [harness/workflows/controller.md](../../../harness/workflows/controller.md), [harness/workflows/jira-retrieval.md](../../../harness/workflows/jira-retrieval.md), [harness/memory/controller-state.md](../../../harness/memory/controller-state.md), [docs/02-architecture/autonomous-controller.md](../../02-architecture/autonomous-controller.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies operational documentation to the declarative SDLC extension. It supplies the contract used at operational documentation. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [overview.md](../../../harness/architecture/overview.md), lines 1–38. Line endings are normalized for display.

~~~~~markdown
# Enterprise architecture

Copilot Chat provides model selection, working context, native file and terminal tools and optional MCP. The orchestrator interprets reviewed Markdown procedures, resolves configuration, scopes context and owns approvals, evidence and checkpoints. Specialists receive bounded context and return evidence. No separate memory service is required.

```mermaid
flowchart LR
  U[Operator] --> C[Copilot Chat in IntelliJ]
  C --> O[SDLC orchestrator]
  P[Reviewed procedural memory] --> O
  S[Reviewed semantic memory] --> X[Phase context assembly]
  O --> X
  X --> R[Scoped specialist skills]
  O --> N[Native file tools]
  N --> A[Local Jira key and execution ID]
  A --> Q[Checkpoint chain and working state]
  A --> L[Episodic journal and approval references]
  Q --> X
  L --> X
  O --> G[Approved Git and build tools]
  R --> M[Approved Jira read tools]
  Q --> E[Evaluation and reporting]
  L --> E
```

| Component | Contract | Control layer |
|---|---|---|
| Copilot harness | Model, tool inventory, chat and approvals | Runtime and organization policy |
| Orchestrator | Orders work, verifies approvals and actual evidence, owns run memory | Markdown |
| Specialist and skills | Scoped phase operations and evidence handoff | Markdown and enforceable runtime restrictions where available |
| Semantic and procedural memory | Reviewed reusable facts and operating procedures | Project owners and repository maintainers |
| Jira connector | Read only, approved project and resource | MCP permissions and enterprise identity |
| Git worktree and build | Independent observed state, source changes and test results | Local permissions, Git and branch protection |
| Checkpoint and episodic storage | Isolated run history, working snapshot and 09 state view | Native file tools and protected local storage |
| Evaluation | Hard failures and evidence-linked scoring, including recovery integrity | Markdown with actual evidence supplied by runtime |

See [memory ownership and limitations](../memory/model.md), [checkpoint protocol](../memory/checkpoints.md), [context selection](../context/selection.md), [resume sequence](../recovery/resume.md) and [observability](../observability/evidence.md).

Fresh runs use the [autonomous controller](../workflows/controller.md), [Jira MCP retrieval](../workflows/jira-retrieval.md) and [schema 2 ledger extension](../memory/controller-state.md). See the [controller architecture diagrams](../../docs/02-architecture/autonomous-controller.md).
~~~~~

## D. Block-by-block explanation

### 01 · Enterprise architecture

Source lines 1–38. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Dependencies**. [harness/memory/model.md](../../../harness/memory/model.md), [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/context/selection.md](../../../harness/context/selection.md), [harness/recovery/resume.md](../../../harness/recovery/resume.md), [harness/observability/evidence.md](../../../harness/observability/evidence.md).

## E. Runtime behaviour

Read explicitly as Markdown. Any executable action happens in actual installed tools.  Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Qualified environment, related contracts or observed evidence |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Correctly attributed, bounded guidance and traceable records |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Record unresolved capability/inputs and retain paths. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Maintainer or orchestrator reads the referenced contract"] --> F["harness/architecture/overview.md"]
  F --> D0["harness/memory/model.md"]
  F --> D1["harness/memory/checkpoints.md"]
  F --> O["Correctly attributed, bounded guidance and traceable records"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At operational documentation, Maintainer or orchestrator reads the referenced contract loads `harness/architecture/overview.md` with qualified environment, related contracts or observed evidence. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is correctly attributed, bounded guidance and traceable records. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Enterprise architecture**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Copilot Chat provides model selection, working context, native file and terminal tools and optional MCP. The orchestrator interprets reviewed Markdown procedures, resolves configuration, scopes context and owns approvals, evidence and checkpoints. Specialists receive bounded context and return evidence. No separate memory service is required.
````
 
Proposed addition:

````markdown
Keep version-dependent limitations next to the relevant guidance.
````

This adds an explicit evidence check to this file’s contract. Review No direct package link, verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

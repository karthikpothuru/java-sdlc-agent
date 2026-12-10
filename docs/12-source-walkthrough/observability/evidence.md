# File-based observability · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [evidence.md](../../../harness/observability/evidence.md) |
| Relative path | `harness/observability/evidence.md` |
| Type / layer | Supporting architecture or evidence guidance / operational documentation |
| Primary responsibility | Supporting architecture or evidence guidance for File-based observability. |
| Runtime owner | Maintainer or orchestrator reads the referenced contract |
| Referenced by | [artifacts/README.md](../../../artifacts/README.md), [harness/architecture/overview.md](../../../harness/architecture/overview.md) |
| Depends on | [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/templates/README.md](../../../harness/templates/README.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies operational documentation to the declarative SDLC extension. It supplies the contract used at operational documentation. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [evidence.md](../../../harness/observability/evidence.md), lines 1–5. Line endings are normalized for display.

````markdown
# File-based observability

Write an execution event at start, phase transitions, approval decisions, observed errors, tool intents/outcomes and completion. Include execution and Jira IDs, session ID when visible, UTC start/end, role, phase, status and relevant artifact references. Record tools and redacted commands, approved scope, access/modification paths, exit code or tool result, report data and current-revision identity. Use actual records only. Mark unavailable fields explicitly.

Keep append-only event history with per-run event IDs and stable operation IDs. Link current [checkpoint generations](../memory/checkpoints.md) to intent and outcome evidence and preserve historical revisions needed for reconciliation. Distinguish tool intent from outcome so resume can identify uncertain side effects. Write concise decisions and citations. Exclude credentials, sensitive payloads, unrelated filenames and hidden model reasoning. Redact before writing. Use [templates](../templates/README.md) and project retention policy. Logs are local, manually produced by the agent, and can be incomplete after interruption. Markdown cannot guarantee event capture or tamper resistance. Enterprise audit and enforcement need independently configured controls.
````

## D. Block-by-block explanation

### 01 · File-based observability

Source lines 1–5. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Dependencies**. [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/templates/README.md](../../../harness/templates/README.md).

**Correlation and attribution.** Story/execution IDs select a run; event ID identifies the individual observation; operation ID joins intent, effect and recovery; generation connects the journal to selected state. Use timestamps only as observed. Link redacted command, exit and tested revision.

**Retention and telemetry.** Preserve superseded evidence with lineage. An append-only habit is procedural. Neither the logs nor a manifest provide automatic telemetry or tamper resistance.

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
  H["Maintainer or orchestrator reads the referenced contract"] --> F["harness/observability/evidence.md"]
  F --> D0["harness/memory/checkpoints.md"]
  F --> D1["harness/templates/README.md"]
  F --> O["Correctly attributed, bounded guidance and traceable records"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At operational documentation, Maintainer or orchestrator reads the referenced contract loads `harness/observability/evidence.md` with qualified environment, related contracts or observed evidence. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is correctly attributed, bounded guidance and traceable records. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **File-based observability**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Write an execution event at start, phase transitions, approval decisions, observed errors, tool intents/outcomes and completion. Include execution and Jira IDs, session ID when visible, UTC start/end, role, phase, status and relevant artifact references. Record tools and redacted commands, approved scope, access/modification paths, exit code or tool result, report data and current-revision identity. Use actual records only. Mark unavailable fields explicitly.
````
 
Proposed addition:

````markdown
Keep version-dependent limitations next to the relevant guidance.
````

This adds an explicit evidence check to this file’s contract. Review [harness/architecture/overview.md](../../../harness/architecture/overview.md), [artifacts/README.md](../../../artifacts/README.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

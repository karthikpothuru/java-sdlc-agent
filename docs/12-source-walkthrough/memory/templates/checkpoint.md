# Execution checkpoint · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [checkpoint.md](../../../../harness/templates/checkpoint.md) |
| Relative path | `harness/templates/checkpoint.md` |
| Type / layer | Artifact layout / evidence interchange |
| Primary responsibility | Artifact layout for Execution checkpoint. |
| Runtime owner | Owning phase role proposes content; orchestrator owns persistence |
| Referenced by | [harness/memory/checkpoints.md](../../../../harness/memory/checkpoints.md), [harness/templates/README.md](../../../../harness/templates/README.md) |
| Depends on | [harness/memory/checkpoints.md](../../../../harness/memory/checkpoints.md), [harness/memory/controller-state.md](../../../../harness/memory/controller-state.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies evidence interchange to the declarative SDLC extension. It supplies the contract used at artifact creation and verification. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required when the corresponding mandatory artifact applies; supplementary records depend on the scenario. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [checkpoint.md](../../../../harness/templates/checkpoint.md), lines 1–69. Line endings are normalized for display.

~~~~~markdown
# Execution checkpoint

Replace placeholders with structured values. Use this layout for `checkpoints/<six-digit-generation>.md` and apply the [checkpoint contract](../memory/checkpoints.md).

## Identity

| Field | Value |
|---|---|
| Schema version | 2 for new runs. Retain 1 for an existing schema 1 chain. |
| Story key / execution ID | |
| Canonical root / repository identity | |
| Generation / predecessor | |
| Kind | BOOTSTRAP, PHASE_ENTRY, INTENT, OUTCOME, PHASE_EXIT, PAUSE or RECOVERY |
| Writer / session if visible / UTC / evidence mode | |
| Bypassed generations with reason and evidence | NONE |

## Execution state

| Field | Value |
|---|---|
| Approved base ref / pinned SHA / observed ref SHA | |
| Expected branch / observed branch and HEAD / worktree and index evidence | |
| Scope revision / evidence revision / procedural baseline | |
| Active phase / disposition / next eligible phase and action | |
| Approval IDs / decisions and trusted evidence references | |
| Corrective attempts used / limit | |
| Unresolved operation ID / phase / approved target or command ID | NONE |
| Operation approval / pre-state / expected postcondition | NONE |
| Last outcome and linked log event / result evidence | NONE |

## Schema 2 controller fields

Copy all [controller checkpoint fields](../memory/controller-state.md) into each schema 2 generation and mirror them in the 09 projection. Omit this section for a legacy schema 1 chain.

## Phase rows

Keep exactly one row each for P01–P18. The initial rows below are for BOOTSTRAP. Replace values with the observed phase state in later generations. A superseded row retains its previous status until actual reentry and records the invalidation event.

| Phase ID | Status | Started UTC | Ended UTC | Current or invalidated evidence | Gate/intent references |
|---|---|---|---|---|---|
| P01 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P02 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P03 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P04 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P05 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P06 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P07 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P08 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P09 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P10 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P11 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P12 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P13 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P14 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P15 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P16 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P17 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P18 | NOT_STARTED | NONE | NONE | NONE | NONE |

## Working memory

| Field | Value |
|---|---|
| Active goal / constraints / open decisions or blockers | |
| Added, changed or removed paths and supporting evidence | |
| Context manifest / relevant evidence and episodic event IDs | |
| Session summary if needed / next prerequisites | |

END CHECKPOINT <generation>
~~~~~

## D. Block-by-block explanation

### 01 · Execution checkpoint

Source lines 1–4. Read this block together with the following contract sections. It provides the artifact context for the named inputs and outputs.

- **Dependencies**. [harness/memory/checkpoints.md](../../../../harness/memory/checkpoints.md).

### 02 · Identify this record before it can be used

Source lines 5–15. Bind fields to the exact run, authoring role, phase, UTC and evidence mode. A mismatched identity makes the record unusable for the current run.


### 03 · Record evidence and authorization lineage

Source lines 17–29. Compare expected and observed refs, scope/revision, unresolved operation, approvals and consumed/limit. Unknown remains insufficient to satisfy any applicable gate.


### 04 · Preserve a complete ordered cycle view

Source lines 35–54. Record exactly one row per P01–P18. Keep prior status with explicit invalidation until the phase actually reenters.


### 05 · Record the current goal and next prerequisite

Source lines 60–65. Keep open decisions, changed files and relevant context manifest/evidence pointers. It is read as a summary, then verified.


**Identity fields.** Schema and mode determine which record can be interpreted. Run IDs and canonical root are identity, while generation/predecessor references and marker identify the committed-looking snapshot. A bypass must refer to a verified rejected suffix.

**Execution fields.** Keep expected and observed Git state distinct. Scope and procedure revisions identify applicability. Close operation lineage only with observed evidence. Keep spent/limit monotonic, including after interruption.

**Phase and working rows.** All P01–P18 rows survive every generation. Only verified phase exits satisfy the next phase. The working facts point to a manifest and episode IDs, with unresolved actions and blockers retained for fresh-chat recovery.

### Current contract sections

- **Identity** (line 5). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Execution state** (line 17). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Schema 2 controller fields** (line 31). Record mode, state, budget, authorization, selected requirements and unresolved effects in every schema 2 generation. Legacy v1 omits the extension.
- **Phase rows** (line 35). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Working memory** (line 60). See the linked canonical procedure for the current inputs, scope and evidence requirements.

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
  H["Owning phase role proposes content; orchestrator owns persistence"] --> F["harness/templates/checkpoint.md"]
  F --> D0["harness/memory/checkpoints.md"]
  F --> O["Run-local Markdown artifact using the given fields"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At artifact creation and verification, Owning phase role proposes content; orchestrator owns persistence loads `harness/templates/checkpoint.md` with verified identity, phase and matching upstream observations. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is run-local markdown artifact using the given fields. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Execution checkpoint**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Replace placeholders with structured values. Use this layout for `checkpoints/<six-digit-generation>.md` and apply the [checkpoint contract](../memory/checkpoints.md).
````
 
Proposed addition:

````markdown
Keep original evidence references when a later record supersedes this artifact.
````

This adds an explicit evidence check to this file’s contract. Review [harness/templates/README.md](../../../../harness/templates/README.md), [harness/memory/checkpoints.md](../../../../harness/memory/checkpoints.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Verify identity and revision before reusing any artifact. A completed-looking template is not evidence by itself. See [shared verification rules](../../README.md#shared-verification-rules).

Return to [the source coverage matrix](../../README.md) or [the static checklist](../../../../tests/static-validation.md).

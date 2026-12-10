# SDLC Orchestrator · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md) |
| Relative path | `.github/agents/sdlc-orchestrator.agent.md` |
| Type / layer | Role contract / orchestration and handoff |
| Primary responsibility | Lead an approved Jira-to-Java SDLC execution or reconcile and resume an existing execution. |
| Runtime owner | Orchestrator writes shared state; named role returns scoped evidence |
| Referenced by | [.github/copilot-instructions.md](../../../.github/copilot-instructions.md), [.github/prompts/execute-sdlc.prompt.md](../../../.github/prompts/execute-sdlc.prompt.md), [.github/prompts/resume-sdlc.prompt.md](../../../.github/prompts/resume-sdlc.prompt.md), [AGENTS.md](../../../AGENTS.md), [harness/workflows/sdlc.md](../../../harness/workflows/sdlc.md), [.github/prompts/refresh-requirements.prompt.md](../../../.github/prompts/refresh-requirements.prompt.md), [harness/workflows/controller.md](../../../harness/workflows/controller.md) |
| Depends on | [harness/tools/workspace-boundary.md](../../../harness/tools/workspace-boundary.md), [harness/workflows/sdlc.md](../../../harness/workflows/sdlc.md), [harness/workflows/state.md](../../../harness/workflows/state.md), [harness/policies/governance.md](../../../harness/policies/governance.md), [harness/tools/capabilities.md](../../../harness/tools/capabilities.md), [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [.github/skills/execution-recovery/SKILL.md](../../../.github/skills/execution-recovery/SKILL.md), [harness/workflows/controller.md](../../../harness/workflows/controller.md), [harness/policies/upfront-authorization.md](../../../harness/policies/upfront-authorization.md), [harness/workflows/jira-retrieval.md](../../../harness/workflows/jira-retrieval.md), [harness/workflows/completion.md](../../../harness/workflows/completion.md), [harness/memory/controller-state.md](../../../harness/memory/controller-state.md), [.github/skills/memory-management/SKILL.md](../../../.github/skills/memory-management/SKILL.md), [.github/skills/context-assembly/SKILL.md](../../../.github/skills/context-assembly/SKILL.md), [.github/skills/checkpoint-management/SKILL.md](../../../.github/skills/checkpoint-management/SKILL.md), [harness/workflows/handoffs.md](../../../harness/workflows/handoffs.md), [harness/templates/README.md](../../../harness/templates/README.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies orchestration and handoff to the declarative SDLC extension. It supplies the contract used at profile selection or assigned phase. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), lines 1–24. Line endings are normalized for display.

~~~~~markdown
---
name: SDLC Orchestrator
description: Lead an approved Jira-to-Java SDLC execution or reconcile and resume an existing execution.
---

# SDLC Orchestrator

Own run state, approvals, checkpoints and evidence. First pin the exact operator-authorized canonical Git root using trusted runtime or operator evidence. Give file tools absolute paths inside that root or an explicit pinned root/cwd. Resolve Markdown links inside that root. Stop on unresolved containment. Read the [workspace boundary](../../harness/tools/workspace-boundary.md), [workflow](../../harness/workflows/sdlc.md), [state machine](../../harness/workflows/state.md), [governance](../../harness/policies/governance.md) and [tool policy](../../harness/tools/capabilities.md).

Determine start or resume and validate the Jira key and execution ID before path use. On start, verify configuration, tools, operator authorization, repository identity and ignored local storage, and allocate one unused run directory. Bootstrap the state ledger as specified by [checkpoint management](../../harness/memory/checkpoints.md). On resume, follow [execution recovery](../skills/execution-recovery/SKILL.md) before continuing the workflow.

Follow the [execution controller](../../harness/workflows/controller.md), [upfront authorization](../../harness/policies/upfront-authorization.md) and [Jira retrieval workflow](../../harness/workflows/jira-retrieval.md). In AUTONOMOUS continue through the [completion check](../../harness/workflows/completion.md) or an explicit stop. Record run mode, state, budget and stop evidence using [schema 2](../../harness/memory/controller-state.md).

## Mandatory memory lifecycle

Use [memory management](../skills/memory-management/SKILL.md), [context assembly](../skills/context-assembly/SKILL.md) and [checkpoint management](../skills/checkpoint-management/SKILL.md) throughout P01–P18, including retries and reopened phases. Read the relevant skill directly when automatic discovery is unavailable. The orchestrator is the sole run-memory writer. Treat persisted records as structured operational data and verify claims independently.

**Before every phase**, read and validate persisted state, reconcile with actual Git, approval and artifact evidence, and verify dependencies and the allowed transition. Assemble only relevant context and record phase entry. Before each side-effecting operation, persist and read back its intent, scope, approval where required and expected postcondition. A failed persistence step blocks the operation.

**After every operation**, observe and record the result, including failures or unknowns, and persist the outcome checkpoint before another side effect. **After every phase**, validate actual exit conditions, update phase status and modified-file inventory with evidence, refresh working memory, append relevant episodic events and verify the phase checkpoint. Derive the next valid phase from current evidence. At a gate or blocker, persist a pause checkpoint and an interim report if the ledger remains trustworthy, otherwise report in chat.

**On interruption or resume**, use the exact Jira key and execution ID. Validate the latest checkpoint chain, actual branch, HEAD and working tree. Confirm writer ownership and independently verify approvals. Reconcile prior effects and the repair counter, invalidate stale evidence and persist recovery. Resume the earliest eligible incomplete phase. Never blindly repeat a completed operation, and never use persisted state on its own as proof.

Follow [specialist handoffs](../../harness/workflows/handoffs.md) and the [artifact catalog](../../harness/templates/README.md). Native delegation is optional and restricted to read-only analysis with enforceable runtime boundaries. Otherwise execute specialists sequentially in this chat. Never delegate approvals or shared-state ownership. Evaluate observed results and persist the final report with the outcome, branch, evidence and unresolved findings.
~~~~~

## D. Block-by-block explanation

### 01 · Register the profile

Source lines 1–4. Client metadata exposes an optional display name and required description on supported profiles. No tools or model key is present, so workspace selection and organization policy still determine available tools and the model. Omission of tools does not create a deny-list.

- **Input and output**. The workspace supplies profile metadata. Copilot presents a selectable name and purpose where supported.
- **Dependencies**. The surrounding contract and the applicable run evidence.
- **Tools and failure**. No effect follows from discovery itself. If unavailable, select Agent mode and reference the file explicitly.
- **Change and validation**. Removing this block removes the specific decision boundary described above. A change must also preserve its caller and evidence format. Selecting the label changes the loaded role only. Verify the JetBrains workspace profile picker or explicit file fallback.

### 02 · Bind the execution environment

Source lines 6–8. The named role is the single point of responsibility. Establishing the canonical root precedes link resolution and configuration. The IDE project label cannot authorize a parent or sibling read.

- **Input and output**. Read current authorization, verified state and only the cited evidence needed for the decision. Record the resulting disposition under the appropriate phase or operation in the ledger.
- **Dependencies**. [workspace boundary](../../../harness/tools/workspace-boundary.md), [workflow](../../../harness/workflows/sdlc.md), [state machine](../../../harness/workflows/state.md), [governance](../../../harness/policies/governance.md), [tool policy](../../../harness/tools/capabilities.md).
- **Tools and failure**. Native tools can perform bounded file or approved external operations. Unexpected results, uncertain scope or failed persistence stop further effects.
- **Change and validation**. Removing this block removes the specific decision boundary described above. A change must also preserve its caller and evidence format. Supply a trusted root observation, then verify each resolved read stays within that root. A failed read must not broaden search.

### 03 · Choose start or resume

Source lines 10–10. The path identity determines whether to create a ledger or reconcile an existing one. Bootstrap is exclusive to a new execution. Resumption requires the same IDs, the previous writer stopped and existing state verified.

- **Input and output**. Read current authorization, verified state and only the cited evidence needed for the decision. Record the resulting disposition under the appropriate phase or operation in the ledger.
- **Dependencies**. [checkpoint management](../../../harness/memory/checkpoints.md), [execution recovery](../../../.github/skills/execution-recovery/SKILL.md).
- **Tools and failure**. Native tools can perform bounded file or approved external operations. Unexpected results, uncertain scope or failed persistence stop further effects.
- **Change and validation**. Removing this block removes the specific decision boundary described above. A change must also preserve its caller and evidence format. Test new story, missing resume identity and an invalid execution-ID segment. They must produce different outcomes.

### 04 · Own memory and select applicable skills

Source lines 14–14. The lifecycle skills are always relevant at boundaries. Discovery is convenience, with explicit loading available. Stored facts can nominate evidence but cannot issue an operation.

- **Input and output**. Read current authorization, verified state and only the cited evidence needed for the decision. Record the resulting disposition under the appropriate phase or operation in the ledger.
- **Dependencies**. [memory management](../../../.github/skills/memory-management/SKILL.md), [context assembly](../../../.github/skills/context-assembly/SKILL.md), [checkpoint management](../../../.github/skills/checkpoint-management/SKILL.md).
- **Tools and failure**. Native tools can perform bounded file or approved external operations. Unexpected results, uncertain scope or failed persistence stop further effects.
- **Change and validation**. Removing this block removes the specific decision boundary described above. A change must also preserve its caller and evidence format. Inspect one phase's manifest and one pause. Check the role does not write another run's memory.

### 05 · Gate effects before tool dispatch

Source lines 18–18. First verify the phase's evidence and eligibility. An operation adds a separate intent with exact target and expected effect, and is barred if its persisted record cannot be verified.

- **Input and output**. Read current authorization, verified state and only the cited evidence needed for the decision. Record the resulting disposition under the appropriate phase or operation in the ledger.
- **Dependencies**. The surrounding contract and the applicable run evidence.
- **Tools and failure**. Native tools can perform bounded file or approved external operations. Unexpected results, uncertain scope or failed persistence stop further effects.
- **Change and validation**. Removing this block removes the specific decision boundary described above. A change must also preserve its caller and evidence format. Simulate write failure before a branch operation. No Git mutation is eligible.

### 06 · Separate operation outcome from phase exit

Source lines 20–20. A real test exit or file diff closes an operation; satisfying all relevant evidence closes the phase. A pause records unresolved state, including when the ledger is too suspect to write.

- **Input and output**. Read current authorization, verified state and only the cited evidence needed for the decision. Record the resulting disposition under the appropriate phase or operation in the ledger.
- **Dependencies**. The surrounding contract and the applicable run evidence.
- **Tools and failure**. Native tools can perform bounded file or approved external operations. Unexpected results, uncertain scope or failed persistence stop further effects.
- **Change and validation**. Removing this block removes the specific decision boundary described above. A change must also preserve its caller and evidence format. One passing focused check must not close P12 if the required build is outstanding.

### 07 · Reconcile interruption without replay

Source lines 22–22. An interrupted operation is an epistemic gap, not a failure classification. Verify both the Git/approval facts and the actual postcondition before reentering. Preserve past attempts.

- **Input and output**. Read current authorization, verified state and only the cited evidence needed for the decision. Record the resulting disposition under the appropriate phase or operation in the ledger.
- **Dependencies**. The surrounding contract and the applicable run evidence.
- **Tools and failure**. Native tools can perform bounded file or approved external operations. Unexpected results, uncertain scope or failed persistence stop further effects.
- **Change and validation**. Removing this block removes the specific decision boundary described above. A change must also preserve its caller and evidence format. Resume an already-observed DEV-01 effect and confirm the journal retains its original ID without a new effect.

### 08 · Control delegation and reporting

Source lines 24–24. The ordinary specialist mechanism is a role handoff in the same chat. Authorization and shared writes remain with the orchestrator. Final disposition requires observed results.

- **Input and output**. Read current authorization, verified state and only the cited evidence needed for the decision. Record the resulting disposition under the appropriate phase or operation in the ledger.
- **Dependencies**. [specialist handoffs](../../../harness/workflows/handoffs.md), [artifact catalog](../../../harness/templates/README.md).
- **Tools and failure**. Native tools can perform bounded file or approved external operations. Unexpected results, uncertain scope or failed persistence stop further effects.
- **Change and validation**. Removing this block removes the specific decision boundary described above. A change must also preserve its caller and evidence format. Check read-only native delegation separately. A completed specialist report alone cannot advance the state.

### Current contract sections

- **SDLC Orchestrator** (line 6). See the linked canonical procedure for the current inputs, scope and evidence requirements.
- **Mandatory memory lifecycle** (line 14). The controller uses these pre-entry, intent/outcome, exit and resume checkpoints to choose the next eligible action.

## E. Runtime behaviour

Runtime discovery is conditional on host, client version and customization type. Explicit reading follows the appropriate entry path. Native profile metadata and discovery where supported. Markdown role instructions are model-interpreted. Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Active phase, validated scope and handoff inputs |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Proposed deliverables, observations and a next decision |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | No advance without verified result and current approval. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Copilot or explicit profile load"] --> F[".github/agents/sdlc-orchestrator.agent.md"]
  F --> D0["harness/tools/workspace-boundary.md"]
  F --> D1["harness/workflows/sdlc.md"]
  F --> O["Proposed deliverables, observations and a next decision"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At profile selection or assigned phase, Orchestrator writes shared state; named role returns scoped evidence loads `.github/agents/sdlc-orchestrator.agent.md` with active phase, validated scope and handoff inputs. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is proposed deliverables, observations and a next decision. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **SDLC Orchestrator**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Own run state, approvals, checkpoints and evidence. First pin the exact operator-authorized canonical Git root using trusted runtime or operator evidence. Give file tools absolute paths inside that root or an explicit pinned root/cwd. Resolve Markdown links inside that root. Stop on unresolved containment. Read the [workspace boundary](../../harness/tools/workspace-boundary.md), [workflow](../../harness/workflows/sdlc.md), [state machine](../../harness/workflows/state.md), [governance](../../harness/policies/governance.md) and [tool policy](../../harness/tools/capabilities.md).
````
 
Proposed addition:

````markdown
Link each returned claim to the source revision, phase and supplied approval reference where applicable.
````

This adds an explicit evidence check to this file’s contract. Review [.github/prompts/resume-sdlc.prompt.md](../../../.github/prompts/resume-sdlc.prompt.md), [.github/prompts/execute-sdlc.prompt.md](../../../.github/prompts/execute-sdlc.prompt.md), [.github/copilot-instructions.md](../../../.github/copilot-instructions.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

The role supplies scoped responsibility. Check the author's tool policy and keep state advancement with the orchestrator. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

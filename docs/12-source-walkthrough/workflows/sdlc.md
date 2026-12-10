# SDLC workflow · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [sdlc.md](../../../harness/workflows/sdlc.md) |
| Relative path | `harness/workflows/sdlc.md` |
| Type / layer | Workflow specification / phase control |
| Primary responsibility | Workflow specification for SDLC workflow. |
| Runtime owner | SDLC Orchestrator and relevant role |
| Referenced by | [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [.github/copilot-instructions.md](../../../.github/copilot-instructions.md), [.github/skills/acceptance-validation/SKILL.md](../../../.github/skills/acceptance-validation/SKILL.md), [.github/skills/agent-evaluation/SKILL.md](../../../.github/skills/agent-evaluation/SKILL.md), [.github/skills/checkpoint-management/SKILL.md](../../../.github/skills/checkpoint-management/SKILL.md), [.github/skills/code-review/SKILL.md](../../../.github/skills/code-review/SKILL.md), [.github/skills/context-assembly/SKILL.md](../../../.github/skills/context-assembly/SKILL.md), [.github/skills/execution-recovery/SKILL.md](../../../.github/skills/execution-recovery/SKILL.md), [.github/skills/execution-reporting/SKILL.md](../../../.github/skills/execution-reporting/SKILL.md), [.github/skills/failure-analysis/SKILL.md](../../../.github/skills/failure-analysis/SKILL.md), [.github/skills/git-operations/SKILL.md](../../../.github/skills/git-operations/SKILL.md), [.github/skills/high-level-design/SKILL.md](../../../.github/skills/high-level-design/SKILL.md), [.github/skills/impact-analysis/SKILL.md](../../../.github/skills/impact-analysis/SKILL.md), [.github/skills/implementation-planning/SKILL.md](../../../.github/skills/implementation-planning/SKILL.md), [.github/skills/java-development/SKILL.md](../../../.github/skills/java-development/SKILL.md), [.github/skills/jira-integration/SKILL.md](../../../.github/skills/jira-integration/SKILL.md), [.github/skills/junit-generation/SKILL.md](../../../.github/skills/junit-generation/SKILL.md), [.github/skills/low-level-design/SKILL.md](../../../.github/skills/low-level-design/SKILL.md), [.github/skills/memory-management/SKILL.md](../../../.github/skills/memory-management/SKILL.md), [.github/skills/repository-analysis/SKILL.md](../../../.github/skills/repository-analysis/SKILL.md), [.github/skills/requirements-analysis/SKILL.md](../../../.github/skills/requirements-analysis/SKILL.md), [.github/skills/security-review/SKILL.md](../../../.github/skills/security-review/SKILL.md), [.github/skills/test-execution/SKILL.md](../../../.github/skills/test-execution/SKILL.md), [harness/architecture/skills.md](../../../harness/architecture/skills.md), [harness/workflows/state.md](../../../harness/workflows/state.md), [harness/workflows/controller.md](../../../harness/workflows/controller.md) |
| Depends on | [harness/workflows/controller.md](../../../harness/workflows/controller.md), [harness/policies/upfront-authorization.md](../../../harness/policies/upfront-authorization.md), [harness/workflows/completion.md](../../../harness/workflows/completion.md), [harness/workflows/state.md](../../../harness/workflows/state.md), [harness/workflows/handoffs.md](../../../harness/workflows/handoffs.md), [harness/templates/README.md](../../../harness/templates/README.md), [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/context/selection.md](../../../harness/context/selection.md), [harness/recovery/resume.md](../../../harness/recovery/resume.md), [harness/tools/capabilities.md](../../../harness/tools/capabilities.md), [harness/workflows/jira-retrieval.md](../../../harness/workflows/jira-retrieval.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies phase control to the declarative SDLC extension. It supplies the contract used at phase control. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [sdlc.md](../../../harness/workflows/sdlc.md), lines 1–56. Line endings are normalized for display.

~~~~~markdown
# SDLC workflow

Follow the [controller](controller.md), [upfront authorization](../policies/upfront-authorization.md) and [completion contract](completion.md). P09 may provision an isolated worktree only under the authorized worktree protocol.

Start with P01. A row's predecessor must meet its stated exit condition before the row starts. Use the [state transitions](state.md), [handoffs](handoffs.md) and [artifact catalog](../templates/README.md). Apply the [mandatory memory lifecycle](../../.github/agents/sdlc-orchestrator.agent.md#mandatory-memory-lifecycle) to every phase, including P01 and P18. Validate the latest [checkpoint](../memory/checkpoints.md), reconcile actual prerequisites and load the minimum [context](../context/selection.md) before entry. Persist each operation intent before effects and its observed outcome afterward. At exit, verify evidence, update status, modified paths and working memory, append phase events, and verify the exit checkpoint before advancing. Use [recovery](../recovery/resume.md) to resume a run. Report blockers and interim outputs without advancing the dependency chain.

| ID and phase | Entry | Action | Exit and required evidence |
|---|---|---|---|
| P01 Initialization | User requests execution and supplies story key. The authorized run ledger is bootstrapped. | Verify project root, config, tools, storage, Git, JDK/build discovery and authorization with [capability checks](../tools/capabilities.md). | PASSED with sanitized configuration, capability outcomes and retention policy or pending owner decision. |
| P02 Requirements | P01 PASSED | Run [Jira retrieval](jira-retrieval.md) as the first story stage. Normalize requirements, criteria and Definition of Done. | COMPLETED with a verified selected revision, retrieval receipts, 01 and initial 08. Retrieval failure or unresolved mandatory gaps block downstream phases. |
| P03 Repository | P02 COMPLETED | Inspect Git identity, approved base, build manifests, bounded source and tests. Verify actual product and modules align with Jira and approved scope. | COMPLETED with 02, alignment evidence, pinned base SHA and worktree snapshot. |
| P04 Impact | P03 COMPLETED | Trace criteria to modules, APIs, data, consumers and tests. | COMPLETED with 03 and scope boundaries. |
| P05 Architecture | P04 COMPLETED | Create HLD and LLD with interfaces, errors, compatibility and data decisions. | COMPLETED with 04, 05 and design links in 08. |
| P06 Development planning | P05 COMPLETED | Order changes, declare exact paths or bounded path patterns and identify separate approval gates. | COMPLETED with 06 and scope revision. |
| P07 Test planning | P06 COMPLETED | Use the Testing role to identify normal, boundary, invalid and regression cases. Match each criterion to test IDs, test fixtures, runner, report paths and planned test/build commands. Identify authorized manual evidence for criteria that need it. | COMPLETED with 07 and test IDs in 08. |
| P08 Human approval | P07 COMPLETED | Match the actual plan to trusted upfront authorization and record the result. Ask only for uncovered operations. | PASSED with 10 and valid approval for P09–P12. Pause when a separate decision is pending. |
| P09 Branch creation | P08 PASSED and branch scope rechecked | For first creation, verify clean Git status and exact base SHA, then create and switch to the approved feature branch, checkpointing each operation if executed separately. After reopening or interruption, use the resume procedure to reconcile a branch this run already created. | COMPLETED with pre/post status, branch and HEAD, or reconciled prior branch outcome. |
| P10 Implementation | P09 COMPLETED and source gate valid | Implement approved changes and review interim diff against scope. | COMPLETED with diff inventory and criterion mapping in 15 and 08. |
| P11 JUnit generation | P10 COMPLETED and test edits approved | Add or update tests for the planned scenarios without weakening existing assertions. | COMPLETED with test symbols, files and 08 links. |
| P12 Test execution | P11 COMPLETED or P13 completed a repair | Run approved focused JUnit checks and required build. | PASSED with 12 and fresh report counts. FAILED with observed failure opens P13. |
| P13 Failure and repair | P12 FAILED, or P12 PASSED with no repair needed | Classify the failure, request any new approvals, and apply one scoped repair per iteration. A fresh P12 failure reopens P13 and retains all earlier attempt records. | COMPLETED per repair with before/after diff and retry record, then return to P12. SKIPPED only on first-pass success. |
| P14 Code review | P12 PASSED and P13 COMPLETED or SKIPPED | Inspect changed behavior and tests with the code-review skill. | PASSED with 13 and no unresolved blocking review findings. |
| P15 Security review | P14 PASSED | Inspect changed trust boundaries and security controls with the security-review skill. | PASSED with 14 and no unresolved blocking findings. |
| P16 Acceptance | P15 PASSED | Verify each mandatory criterion against observed behavior and current revision evidence. | PASSED with 08 complete. Block or fail if criteria remain unresolved. |
| P17 Evaluation | P16 PASSED | Apply hard failures and score the run against evidence. | COMPLETED with 16 and outcome. For halted runs use an interim evaluation without advancing P17. |
| P18 Final reporting | P17 COMPLETED | Reconcile artifact index, code changes, branch, build/test outcomes and evaluation. | COMPLETED with 15, 17 and overall outcome. |

For a review or acceptance defect, record severity and evidence. Reopen P10 or P11 for a scoped correction, using the same run-wide repair budget. Invalidate downstream evidence and rerun P12 through the relevant review and acceptance phases. For a scope change, reopen the earliest affected planning phase, obtain new approval at P08 and reconcile P09 with branch evidence before resuming edits. For exhausted retries or unsafe recovery, report the blocker with the current evidence.

```mermaid
flowchart TD
  P01 --> P02 --> P03 --> P04 --> P05 --> P06 --> P07 --> P08
  P08 -->|approved| P09 --> P10 --> P11 --> P12
  P08 -->|pending or denied| Pause[Checkpoint and interim report]
  P12 -->|failed| P13
  P13 -->|scoped repair| P12
  P13 -->|blocked or exhausted| Pause
  P12 -->|passed and P13 resolved| P14 --> P15 --> P16 --> P17 --> P18
```

```mermaid
flowchart LR
  V[Validate checkpoint and repository evidence] --> C[Load relevant phase context]
  C --> I[Persist phase entry and operation intent]
  I --> A[Perform approved operation and observe result]
  A --> R[Persist operation outcome]
  R -->|Another eligible operation| I
  R --> X[Validate phase exit and checkpoint memory]
  X --> V
  I -. Interruption .-> S[Resume and reconcile evidence]
  A -. Interruption .-> S
  R -. Interruption .-> S
  S --> V
```

A read-only phase can proceed from phase entry directly to exit validation. Apply operation intents to side effects, including build invocations, and use the checkpoint protocol for writes to the memory ledger itself.
~~~~~

## D. Block-by-block explanation

### 01 · SDLC workflow

Source lines 1–56. Use this section when handling phase control. Its decision point is “Start with P01. A row's predecessor must meet its stated exit condition before the row starts. Use the state transitions, handoffs and artifact catalog

- **Dependencies**. [harness/workflows/state.md](../../../harness/workflows/state.md), [harness/workflows/handoffs.md](../../../harness/workflows/handoffs.md), [harness/templates/README.md](../../../harness/templates/README.md), [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/context/selection.md](../../../harness/context/selection.md), [harness/recovery/resume.md](../../../harness/recovery/resume.md), [harness/tools/capabilities.md](../../../harness/tools/capabilities.md).

**P01–P08.** Bootstrap before normal effects. Confirm prerequisites, requirements, baseline, impact, design and tests, then obtain independent approval for each applicable operation. P08 is a decision gate.

**P09–P13.** Branch creation verifies clean initial Git status and exact SHA. Source and test changes are separately scoped. P12 requires the configured focused and wider verification. After observed failure, P13 may consume a repair attempt and return to P12. First-pass success may skip P13.

**P14–P18.** Review, security and acceptance use current evidence. A review/acceptance defect can reopen P10/P11 and invalidate dependent evidence. P17 scoring cannot override failed mandatory checks. P18 completion can record a non-successful outcome.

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
  H["SDLC Orchestrator and relevant role"] --> F["harness/workflows/sdlc.md"]
  F --> D0["harness/workflows/state.md"]
  F --> D1["harness/workflows/handoffs.md"]
  F --> O["Eligible next state and verified phase exit or blocker"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At phase control, SDLC Orchestrator and relevant role loads `harness/workflows/sdlc.md` with current phase, evidence, prerequisites and approval. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is eligible next state and verified phase exit or blocker. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **SDLC workflow**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Start with P01. A row's predecessor must meet its stated exit condition before the row starts. Use the [state transitions](state.md), [handoffs](handoffs.md) and [artifact catalog](../templates/README.md). Apply the [mandatory memory lifecycle](../../.github/agents/sdlc-orchestrator.agent.md#mandatory-memory-lifecycle) to every phase, including P01 and P18. Validate the latest [checkpoint](../memory/checkpoints.md), reconcile actual prerequisites and load the minimum [context](../context/selection.md) before entry. Persist each operation intent before effects and its observed outcome afterward. At exit, verify evidence, update status, modified paths and working memory, append phase events, and verify the exit checkpoint before advancing. Use [recovery](../recovery/resume.md) to resume a run. Report blockers and interim outputs without advancing the dependency chain.
````
 
Proposed addition:

````markdown
Cite the dependency evidence and explicit invalidation record whenever a previously completed phase is reopened.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [.github/skills/test-execution/SKILL.md](../../../.github/skills/test-execution/SKILL.md), [.github/skills/security-review/SKILL.md](../../../.github/skills/security-review/SKILL.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

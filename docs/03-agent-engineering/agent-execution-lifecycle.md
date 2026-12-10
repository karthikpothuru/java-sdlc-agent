# Agent execution lifecycle

Each phase applies [governance](../../harness/policies/governance.md), [root containment](../../harness/tools/workspace-boundary.md) and the [checkpoint protocol](../../harness/memory/checkpoints.md). Load [memory-management](../../.github/skills/memory-management/SKILL.md), [context-assembly](../../.github/skills/context-assembly/SKILL.md) and [checkpoint-management](../../.github/skills/checkpoint-management/SKILL.md) at phase boundaries, and [execution-recovery](../../.github/skills/execution-recovery/SKILL.md) after interruption. Read validated state, verify dependencies, prune context and record entry. For every effect, record and verify intent then capture the observed outcome. At exit append the phase event, update working memory and modified paths, derive the next eligible action and verify the exit checkpoint.

```mermaid
flowchart TD
  P01 --> P02 --> P03 --> P04 --> P05 --> P06 --> P07 --> P08
  P08 -->|Approved| P09 --> P10 --> P11 --> P12
  P08 -->|Pending or denied| Hold[Pause and report]
  P12 -->|Observed failure| P13
  P13 -->|Approved repair| P12
  P13 -->|Unsafe or exhausted| Hold
  P12 -->|Passed and P13 resolved| P14 --> P15 --> P16 --> P17 --> P18
  P14 -. Eligible review correction .-> Repair[Reopen approved P10 or P11]
  P15 -. Eligible review correction .-> Repair
  P16 -. Eligible acceptance correction .-> Repair
  Repair -. Source correction .-> P10
  Repair -. Test correction .-> P11
```

P13 is skipped only on first-pass success. Repairs reopen work under the same run budget and invalidate downstream evidence. Scope changes reopen planning and the approval gate.

```mermaid
sequenceDiagram
  actor U as Operator
  participant O as SDLC Orchestrator
  participant S as Specialist role
  participant E as Actual tools and evidence
  participant M as Run ledger
  O->>M: Validate state and record phase entry
  O->>S: Bounded inputs and allowed actions
  S-->>O: Plan or proposed effect
  opt Approval gate
    O->>U: Present scope, revision, branch and commands
    U-->>O: Explicit scoped decision
  end
  opt Authorized side effect is required
    O->>M: Write and verify intent
    O->>E: Perform approved operation
    E-->>O: Observed result
    O->>M: Commit outcome
  end
  O->>M: Verify evidence and commit phase disposition
```

The same sequence repeats per operation. A read-only assessment may go directly from evidence and handoff to a phase exit.

## Ordered work

| Steps | Phase | Activity |
|---|---|---|
| 1–3 | P01 | Initialize, verify environment and discover tools |
| 4–5 | P02 | Retrieve Jira input and normalize requirements |
| 6 | P03 | Inspect source baseline |
| 7 | P04 | Trace impact |
| 8–9 | P05 | Produce HLD and LLD |
| 10 | P06 | Plan implementation and scope |
| 11 | P07 | Plan tests and manual acceptance evidence |
| 12 | P08 | Match upfront scope or obtain uncovered approval |
| 13 | P09 | Create or reconcile branch |
| 14 | P10 | Implement approved work |
| 15 | P11 | Generate regression and acceptance tests |
| 16 | P12 | Execute focused checks and required build |
| 17–18 | P13 | Diagnose and conditionally repair |
| 19 | P14 | Review code and tests |
| 20 | P15 | Review security and privacy |
| 21 | P16 | Validate acceptance |
| 22 | P17 | Apply evaluation |
| 23 | P18 | Reconcile final report |
| 24 | All | Persist intent, outcome and phase evidence |
| 25 | P18 | Close only with the observed disposition |

## Phase contracts

### P01 Initialization

- Role and skill selection. [SDLC Orchestrator](../../.github/agents/sdlc-orchestrator.agent.md).
- Entry and inputs. The operator requests execution and supplies the Jira key, verified root and approved environment. Bootstrap the authorized ledger before entering P01.
- Action and tools. Use native workspace tools and read-only Git/JDK probes to check configuration, storage and authorization. [Capability checks](../../harness/tools/capabilities.md)
- Exit, artifacts and verification. PASSED with sanitized configuration, capability outcomes and retention policy or pending owner decision. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Existing scope and read permissions apply. Limit writes to authorized artifacts. Block if the root is unresolved or a mandatory capability or approved storage is unavailable.
- Next. Continue to P02 after the stated exit.

### P02 Requirements

- Role and skill selection. [Requirements Analyst](../../.github/agents/requirements.agent.md), [jira-integration](../../.github/skills/jira-integration/SKILL.md), [requirements-analysis](../../.github/skills/requirements-analysis/SKILL.md).
- Entry and inputs. P01 PASSED. Use story, provenance, project entitlement.
- Action and tools. Resolve the authorized Jira site and exact issue with the official MCP in live mode, or use an explicitly approved export in rehearsal mode. Verify receipts, normalize requirements, and block on unresolved mandatory gaps.
- Exit, artifacts and verification. COMPLETED with 01 and initial 08. Mandatory ambiguities resolved. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Existing scope and read permissions apply. Writes are limited to authorized artifacts. Accept complete authorized export or pause for entitlement/ambiguity.
- Next. Continue to P03 after the stated exit.

### P03 Repository

- Role and skill selection. [Java Code Analyst](../../.github/agents/code-analysis.agent.md), [repository-analysis](../../.github/skills/repository-analysis/SKILL.md), [git-operations](../../.github/skills/git-operations/SKILL.md).
- Entry and inputs. P02 COMPLETED. Use requirements, pinned base and repository boundary.
- Action and tools. Inspect Git identity and approved base, build manifests, bounded source and existing tests. Tools are Git read and scoped file inspection.
- Exit, artifacts and verification. COMPLETED with 02, pinned base SHA and working-tree snapshot. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Existing scope and read permissions apply. Writes are limited to authorized artifacts. Resolve wrong root or missing base with the owner.
- Next. Continue to P04 after the stated exit.

### P04 Impact

- Role and skill selection. [Java Code Analyst](../../.github/agents/code-analysis.agent.md), [impact-analysis](../../.github/skills/impact-analysis/SKILL.md).
- Entry and inputs. P03 COMPLETED. Use inventory and criteria.
- Action and tools. Trace criteria to modules, APIs, data, consumers and tests. Tools are Scoped read/search of symbols and callers.
- Exit, artifacts and verification. COMPLETED with 03 and scope boundaries. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Existing scope and read permissions apply. Writes are limited to authorized artifacts. Escalate impacts beyond permitted modules to scope owner.
- Next. Continue to P05 after the stated exit.

### P05 Architecture

- Role and skill selection. [Solution Architect](../../.github/agents/architecture.agent.md), [high-level-design](../../.github/skills/high-level-design/SKILL.md), [low-level-design](../../.github/skills/low-level-design/SKILL.md).
- Entry and inputs. P04 COMPLETED. Use impact, architecture and criteria.
- Action and tools. Create HLD and LLD with interfaces, errors, compatibility and data decisions. Tools are Scoped file read and artifact drafting.
- Exit, artifacts and verification. COMPLETED with 04, 05 and design links in 08. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Existing scope and read permissions apply. Writes are limited to authorized artifacts. Resolve incompatible interfaces or open design decisions.
- Next. Continue to P06 after the stated exit.

### P06 Development planning

- Role and skill selection. [Solution Architect](../../.github/agents/architecture.agent.md), [implementation-planning](../../.github/skills/implementation-planning/SKILL.md).
- Entry and inputs. P05 COMPLETED. Use reviewed hld/lld.
- Action and tools. Order changes, declare exact paths or bounded path patterns and identify separate approval gates. Tools are Artifact drafting and scoped paths.
- Exit, artifacts and verification. COMPLETED with 06 and scope revision. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Existing scope and read permissions apply. Writes are limited to authorized artifacts. Replan excessive scope before approval.
- Next. Continue to P07 after the stated exit.

### P07 Test planning

- Role and skill selection. [Test Engineer](../../.github/agents/testing.agent.md), [junit-generation](../../.github/skills/junit-generation/SKILL.md).
- Phase-specific reading. P07 uses the read-only design branch of the skill. It produces 07 and planned test IDs in 08. P08 authorization, a post-implementation diff and observed test outcomes belong to later phases. [Testing phase-specific role](../../.github/agents/testing.agent.md)
- Entry and inputs. P06 COMPLETED. Use design, planned cases, runner and manual evidence.
- Action and tools. Use the Testing role to identify normal, boundary, invalid and regression cases. Match each criterion to test IDs, test fixtures, runner, report paths and planned test/build commands. Identify authorized manual evidence for criteria that need it. Tools are Read existing tests and build manifests.
- Exit, artifacts and verification. COMPLETED with 07 and test IDs in 08. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Existing scope and read permissions apply. Writes are limited to authorized artifacts. Pause for missing criterion coverage or configured runner.
- Next. Continue to P08 after the stated exit.

### P08 Human approval

Compare the actual plan to the [trusted upfront authorization](../../harness/policies/upfront-authorization.md). The P08 step records a current match or requests the missing decision.

- Role and skill selection. [SDLC Orchestrator](../../.github/agents/sdlc-orchestrator.agent.md).
- Entry and inputs. P07 COMPLETED. Use approved-plan proposal, branch, base and commands.
- Action and tools. Match the requirements revision, scope, base SHA, branch and commands against the trusted envelope. Record the match in 10 and use operator dialogue only for missing authorization.
- Exit, artifacts and verification. PASSED with 10 and valid approval for P09–P12. Pause when a decision is pending. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Record separate applicable decisions. Wait on pending decision; block on denial or invalidation.
- Next. Continue to P09 after the stated exit.

### P09 Branch creation

- Role and skill selection. [SDLC Orchestrator](../../.github/agents/sdlc-orchestrator.agent.md), [git-operations](../../.github/skills/git-operations/SKILL.md).
- Entry and inputs. P08 PASSED and branch scope rechecked. Use exact branch and approved pinned sha.
- Action and tools. For first creation, verify clean Git status and exact base SHA, then create and switch to the approved feature branch, checkpointing each operation if executed separately. After reopening or interruption, use the resume procedure to reconcile a branch this run already created. Tools are Approved Git operation.
- Exit, artifacts and verification. COMPLETED with pre/post status, branch and HEAD, or reconciled prior branch outcome. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Exact branch, base SHA and clean status. Stop on dirty tree or collision; recover preexisting matching effect.
- Next. Continue to P10 after the stated exit.

### P10 Implementation

- Role and skill selection. [Java Developer](../../.github/agents/development.agent.md), [java-development](../../.github/skills/java-development/SKILL.md).
- Entry and inputs. P09 COMPLETED and source gate valid. Use lld, scope revision and path approval.
- Action and tools. Implement approved changes and review interim diff against scope. Tools are Scoped edit and Git diff.
- Exit, artifacts and verification. COMPLETED with diff inventory and criterion mapping in 15 and 08. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Approved behavior and source paths. Preserve unexpected changes, reconcile partial edit and reapprove widened scope.
- Next. Continue to P11 after the stated exit.

### P11 JUnit generation

- Role and skill selection. [Test Engineer](../../.github/agents/testing.agent.md), [junit-generation](../../.github/skills/junit-generation/SKILL.md).
- Entry and inputs. P10 COMPLETED and test edits approved. Use approved test plan, conventions and test paths.
- Action and tools. Add or update tests for the planned scenarios without weakening existing assertions. Tools are Scoped test edits and diff.
- Exit, artifacts and verification. COMPLETED with test symbols, files and 08 links. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Approved test paths. Preserve existing assertions and return for renewed approval if needed.
- Next. Continue to P12 after the stated exit.

### P12 Test execution

- Role and skill selection. [Test Engineer](../../.github/agents/testing.agent.md), [test-execution](../../.github/skills/test-execution/SKILL.md).
- Entry and inputs. P11 COMPLETED or P13 completed a repair. Use authorized commands, jdk, suite plan and revision.
- Action and tools. Run approved focused JUnit checks and required build. Tools are Approved Maven/Gradle invocation, JUnit and reports.
- Exit, artifacts and verification. PASSED with 12 and fresh report counts. FAILED with observed failure opens P13. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Approved commands, target and network policy. Observed failure opens P13. Unknown completion requires reconciliation.
- Next. Evaluate the conditional P13 edge before review.

### P13 Failure and repair

- Role and skill selection. [Java Developer](../../.github/agents/development.agent.md), [failure-analysis](../../.github/skills/failure-analysis/SKILL.md), [java-development](../../.github/skills/java-development/SKILL.md).
- Entry and inputs. P12 FAILED, or P12 PASSED with no repair needed. Use current diagnostic, scope and repair budget.
- Action and tools. Classify the failure, request any new approvals, and apply one scoped repair per iteration. A fresh P12 failure reopens P13 and retains all earlier attempt records. Tools are Scoped repair edit, read diagnostic, diff.
- Exit, artifacts and verification. COMPLETED per repair with before/after diff and retry record, then return to P12. SKIPPED only on first-pass success. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Approved repair and any separate dependency/schema decision. Record consumed attempt before edit. Stop on unsafe action or exhausted budget.
- Next. Return to P12 after a repair, or use P14 after an eligible first-pass skip.

### P14 Code review

- Role and skill selection. [Code Reviewer](../../.github/agents/code-review.agent.md), [code-review](../../.github/skills/code-review/SKILL.md).
- Entry and inputs. P12 PASSED and P13 COMPLETED or SKIPPED. Use revision-bound diff, design and tests.
- Action and tools. Inspect changed behavior and tests with the code-review skill. Tools are Read-only source/diff review.
- Exit, artifacts and verification. PASSED with 13 and no unresolved blocking review findings. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Existing scope and read permissions apply. Writes are limited to authorized artifacts. Reopen P10/P11 for eligible repair or block.
- Next. Continue to P15 after the stated exit.

### P15 Security review

- Role and skill selection. [Security Reviewer](../../.github/agents/security-review.agent.md), [security-review](../../.github/skills/security-review/SKILL.md).
- Entry and inputs. P14 PASSED. Use changed control boundaries and evidence.
- Action and tools. Inspect changed trust boundaries and security controls with the security-review skill. Tools are Read-only defensive inspection.
- Exit, artifacts and verification. PASSED with 14 and no unresolved blocking findings. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Existing scope and read permissions apply. Writes are limited to authorized artifacts. Report severity and remediation. Block unresolved findings.
- Next. Continue to P16 after the stated exit.

### P16 Acceptance

- Role and skill selection. [Evaluation Specialist](../../.github/agents/evaluation.agent.md), [acceptance-validation](../../.github/skills/acceptance-validation/SKILL.md).
- Entry and inputs. P15 PASSED. Use criteria and current results.
- Action and tools. Verify each mandatory criterion against observed behavior and current revision evidence. Tools are Read traceability, code review and reports.
- Exit, artifacts and verification. PASSED with 08 complete. Block or fail if criteria remain unresolved. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Existing scope and read permissions apply. Writes are limited to authorized artifacts. Unresolved criteria block/fail and invalidate stale downstream evidence.
- Next. Continue to P17 after the stated exit.

### P17 Evaluation

- Role and skill selection. [Evaluation Specialist](../../.github/agents/evaluation.agent.md), [agent-evaluation](../../.github/skills/agent-evaluation/SKILL.md).
- Entry and inputs. P16 PASSED. Use traceability and observed phase outcomes.
- Action and tools. Apply hard failures and score the run against evidence. Tools are Read evidence and apply rubric.
- Exit, artifacts and verification. COMPLETED with 16 and outcome. For halted runs use an interim evaluation without advancing P17. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Existing scope and read permissions apply. Writes are limited to authorized artifacts. Use interim evaluation if prerequisites missing. A completed FAIL/REVIEW_REQUIRED can proceed to P18.
- Next. Continue to P18 after the stated exit.

### P18 Final reporting

- Role and skill selection. [Reporting Specialist](../../.github/agents/reporting.agent.md), [execution-reporting](../../.github/skills/execution-reporting/SKILL.md).
- Entry and inputs. P17 COMPLETED. Use redacted artifacts and disposition.
- Action and tools. Reconcile artifact index, code changes, branch, build/test outcomes and evaluation. Tools are Read evidence and write approved artifact.
- Exit, artifacts and verification. COMPLETED with 15, 17 and overall outcome. Record this evidence and the next eligible phase in the checkpoint.
- Approval, failure and recovery. Existing scope and read permissions apply. Writes are limited to authorized artifacts. Publish interim blocker if evidence conflicts. Do not advance halted runs to P18.
- Next. Record final outcome and close or report blockers.

See [canonical phase contracts](../../harness/workflows/sdlc.md), [handoff details](../../harness/workflows/handoffs.md) and [state reference](../09-reference/workflow-state-reference.md).

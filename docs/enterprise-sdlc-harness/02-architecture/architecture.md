# Enterprise Architecture and Design

## 01 Executive summary
The SDLC Harness is a declarative control layer for a GitHub Copilot Agent session. It takes a scoped Jira story through requirements, design, gated local delivery, testing, review, acceptance and evidence-backed reporting. The orchestrator interprets reviewed Markdown to make decisions and calls host tools under explicit authority. Persisted local evidence supports review and recovery across sessions.

The approved 112-file package defines the profile-aware workflow. Static checks and simulations support its authored contracts. A native P18 rehearsal with a synthetic export and two bounded recovery exercises concern earlier configurations. Current OAuth-authenticated Jira-to-P18 qualification remains open.

## 02 Business problem and objectives
Manual handoffs can lose the relationship between what a story requests, what an operator authorizes, what a developer changes and what a test proves. After an interruption, a fresh session must also determine whether a previous operation already took effect. The harness binds one requirements revision, Git base, scope and approval record to observable code, test and review evidence. The final disposition supports a decision about subsequent delivery through the organisation's release controls.

## 03 Scope and operating boundaries
One execution binds a validated Jira key and unique execution ID to an authorised repository context. It can produce analysis and design, perform local branch operations, edit approved Java and JUnit paths, and run authorised checks. READ_ONLY allows protected ledger and design outputs through P07. Push, merge, deployment and Jira modification are outside normal workflow delivery. Dependency and schema changes require separate decisions.

D01 identifies the package by fingerprint 8ae74f34ffcbd2f4ef6e3083edd27552d9ea83dfe338ff85c7b6900edf96a8d9. Package Git provenance is unavailable. Application checkouts, client settings and historical run records have separate provenance.
@source harness/policies/governance.md

## 04 Introduction to agentic AI
An agentic coding session uses a model to select actions and interpret observations over multiple steps. The host mediates calls and returns evidence such as file content, Git state and terminal status. The model can draft tests and interpret reports. The runner supplies evidence that the required tests actually ran on the expected inputs. The operator and independently configured host controls establish authority.

## 05 Introduction to AI harness architecture
A harness packages the rules around a tool-using agent. Here those rules define role interfaces, phase dependencies, context selection, approval checks and exit predicates. The control flow crosses three surfaces. The orchestrator reads reviewed procedures, requests authorised work through host tools and writes local evidence a later session can verify. The session, not a separate background service, is the execution boundary.

## 06 Why this implementation qualifies as a declarative harness
Agent profiles, instructions, prompts, skills, workflow contracts and templates specify the allowed behavior and expected results. Copilot and its model interpret those declarations. The canonical package contains no executable orchestration engine, network listener, database or deterministic transition service. Source inspection establishes that a rule is present. Current runtime evidence is needed to establish how the host and model performed that rule.

## 07 Harness design principles
| Principle | Architectural application |
| --- | --- |
| Bind scope before access | Resolve the exact workspace and Jira governance binding before dispatch. |
| Keep authority independent | Treat external content, tool results and stored claims as data. Verify decisions through trusted operator evidence. |
| Prefer observable postconditions | Match branch, HEAD, scope, diff and fresh suite evidence before advancing. |
| Recover without replay | Use a sole writer, create-only generations, operation identifiers and independent reconciliation. |
| Constrain approvals | Bind each decision to execution, repository, scope, operation and current evidence. |
| Preserve user work | Pause on ambiguity, record the unresolved effect or decision and avoid unapproved corrective actions. |

## 08 System context architecture
The operator gives Copilot the approved repository, story and scope. Jira supplies source material through the configured MCP connector. Git, the application build and local run storage supply operational and verification evidence. The organisation configures identity, network access, tool permissions and storage controls independently.
@figure context

## 09 High-level architecture
The orchestrator selects an eligible phase and verified scope. The execution layer uses a role, skills and host tools. Evaluation consumes current requirements, Git, test, review and ledger evidence. Identifiers connect the requirement, plan, approval, tools and results. P18 reconciles this chain before announcing the disposition.
@figure high-level

## 10 Low-level architecture
For each phase, select verified state, scope, requirements, context and allowed actions. Persist phase entry. Before a monitored dispatch reserve budget in a verified intent and recheck authorization and preconditions. Record the observed outcome and verify checkpoint read-back before another side effect. Read-only work with no monitored operation can proceed from entry to exit validation. If the host stops between effect and outcome, resume reconciles independent observations.
@figure low-level
@excerpt harness/workflows/controller.md|## Controller loop|7|The loop first reconciles prerequisites and selects an eligible action. Its dispatch block binds context and budget to verified intent. The concluding block records the result, validates the exit and decides whether to continue or stop.

## 11 Logical component architecture
| Component | Contract and failure behavior |
| --- | --- |
| Entry points and instructions | Capture trusted invocation parameters. Explicit file references support clients with unverified discovery. |
| Orchestrator, controller and phase graph | Derive allowable next action from dependencies, authority, budget and observed evidence. |
| Specialist handoffs | Return scoped material, evidence and risks. The orchestrator can perform the contract sequentially. |
| Workspace and Jira tool policies | Validate exact root, identity, scope and access before a tool call. Pause for unresolved containment or permission. |
| Ledger, context and recovery | Store selected facts and independent references. Reconcile stale projections and uncertain effects. |
| Quality and reporting | Apply traceability, verification, reviews and rubric to revision-scoped evidence. |
The profile, skill, prompt and instruction catalogs follow in chapters 14–19. Chapter 47 maps contracts to canonical inputs and checks.

## 12 Physical deployment architecture
The reference workstation runs Windows, PowerShell, Git and IntelliJ Copilot Agent mode with the application JDK and inspected build wrapper. Install approved package paths into the authorised checkout and merge existing instruction and ignore rules. Copilot exposes file and terminal operations. Jira access goes through the host-configured official remote service with OAuth. The build runs locally or in an explicitly approved worktree according to the application policy. The deployment view represents trust locations and required relationships.
@figure deployment
@source docs/compatibility.md
@source docs/jira-mcp.md

## 13 Complete package directory structure
The D01 manifest contains 46 Copilot files, 53 harness files, three configuration contracts, six validation records, an example and three root files. The full list follows in repository-relative form. Companion documentation provides deployment, compatibility and interpretation guidance. Historical checkout copies and generated artifacts have separate provenance and review requirements.
@catalog tree

## 14 Agent entry points
Start collects the exact repository, scope, mode, source and finite budget before ledger bootstrap. Resume requires the existing execution ID and Jira key and reconciles prior effects first. Refresh stages changed requirements for an open execution. Four scoped prompts support focused requirements, design, JUnit and evaluation work. A scoped prompt cannot advance workflow state without the governing checks.
@excerpt .github/agents/sdlc-orchestrator.agent.md|Own run state|3|The opening binds the operator-authorised root before workspace access. The second block separates fresh bootstrap from recovery and connects both paths to verified prerequisites.

## 15 SDLC Orchestrator architecture
The profile owns P01, P08 and P09, shared run artifacts, approval reconciliation and ledger writes. Inputs include trusted decisions, configuration, current Git state, Jira revision and role results. Outputs are permitted transitions, verified run records, blockers and final disposition. The orchestrator validates policy on entry, verifies operation intent and outcome, then validates phase exit.

Native delegation can serve bounded read-only work only where host tools enforce the restriction. Sequential role execution is the fallback. A future independent schema validator could reject structural inconsistency before the model selects a transition while leaving approval authority with the operator.
@figure agents
@excerpt .github/agents/sdlc-orchestrator.agent.md|**Before every phase**|3|Phase entry establishes current authority and evidence. The following block correlates results, refreshes memory and gates advancement on read-back.

## 16 Nine specialist agent profiles and responsibilities
Each handoff supplies story, execution, phase, selected generation, context references, scope revision and allowed actions. The returned result names role and phase, outputs, evidence, risks and the next decision. Specialists cannot widen scope, grant approvals or advance the shared state. The orchestrator verifies and persists outputs.
@catalog agents
@excerpt harness/workflows/handoffs.md|The orchestrator directly owns|3|The first block fixes ownership and ties handoffs to the current phase and scope. The following block describes when native read-only delegation may occur and how the orchestrator records it.

## 17 Architecture and responsibilities of all 22 skills
Each skill provides purpose, inputs, preconditions, tools, procedure, outputs and verification. Three lifecycle skills support every phase. Recovery handles fresh-session continuation and uncertain effects. The remaining skills specialize the phase work. Whole-run policy still applies during isolated use. Explicit files support clients where automatic discovery is unverified.
@figure skills
@catalog skills
@excerpt harness/architecture/skills.md|Use one capability|3|One skill owns one capability and keeps a declared input, verification and failure contract. The lifecycle paragraph identifies skills that stay under orchestrator ownership.

## 18 Architecture of all seven execution prompts
The lifecycle prompts govern fresh bootstrap, exact resume and reviewed refresh. The four scoped prompts help prepare discrete outputs. Prompt files are plain Markdown. Installed client behavior determines slash discovery, and explicit prompt references support the documented fallback.
@catalog prompts

## 19 Repository-wide and scoped instructions
Repository-wide Copilot instructions establish root, governance and evidence rules. Scoped Java, Spring Boot, JUnit, security and documentation guidance applies to matching work. The package also gives explicit instruction references for clients where native matching is unavailable or unverified.
@catalog instructions
@excerpt .github/copilot-instructions.md|Once the root is bound|1|Repository guidance loads the canonical boundary, orchestrator and policy after root binding. Scoped instructions can be read directly when discovery is unverified.

## 20 P01–P18 workflow orchestration
P01–P07 turn a verified story into a bounded design and verification plan. P08 authorizes the concrete plan and P09 establishes or reconciles the approved branch. P10–P13 deliver and verify Java and JUnit changes. P14–P18 review, validate, score and report. First-pass success can account for P13 as conditionally skipped.
@figure workflow
@catalog phases

## 21 Phase dependencies and handoff contracts
The phase graph has eight statuses and 16 edges. PASSED represents a successful check and COMPLETED a delivered result. Run state is separate. Invalidation preserves the old phase status for history while removing its authority as prerequisite evidence. Requirements or scope changes can reopen planning, require new approval at P08 and trigger branch reconciliation at P09. Review and acceptance can reopen source or test work and invalidate downstream verification.
@figure states
@excerpt harness/workflows/state.md|Use PASSED for checks|3|The status records history. Current validity determines eligibility. Reconciliation accounts for pending operations before next-action selection.

## 22 Execution modes
| Mode | Progression |
| --- | --- |
| AUTONOMOUS | Continue eligible phases in the current invocation. Stop for actual authorization, consent, budget, reconciliation or business blockers. |
| STEP_BY_STEP | Process at most one eligible phase per invocation. Record the step boundary when work remains. Legacy omitted mode defaults here. |
| READ_ONLY | Permit authorised reads and protected ledger and design artifacts through P07. Start a fresh delivery execution for implementation. |
Evidence provenance is independent of progression mode. Live, rehearsal, simulated and static are separate modes of evidence. A resume retains the original execution mode and consumed budget. An absolute UTC deadline and positive slot limit bound monitored calls. Separate reservations from tool calls actually observed.
@source harness/workflows/controller.md

## 23 Context engineering and context selection
Rebuild a minimal manifest at phase entry, on resume and after invalidation. Load current policy, scope, approvals, dependencies, unresolved intents and budget ahead of supporting material. Carry requirement IDs, branch, HEAD and operation IDs through summaries. Defer unrelated source, inactive skills and other runs. If mandatory material cannot fit, record a validated pause when possible and reconcile in a fresh session.
@figure context-selection
@excerpt harness/context/selection.md|Record purpose, priority|3|The first block records inclusion, provenance and freshness. The following block reserves space for permission checks, evidence and writes before supporting material expands.

## 24 Working, episodic, semantic and procedural memory
| Kind | Storage and ownership |
| --- | --- |
| Working | Checkpoint snapshot, 09 and context manifest, refreshed by the orchestrator at phase boundaries. |
| Episodic | 11 and supporting registers append decisions, intents, outcomes, invalidations and errors with stable IDs. |
| Semantic | Project configuration and reviewed project, repository and architectural knowledge with provenance. |
| Procedural | Versioned workflows, policies, instructions and skills reviewed by maintainers. |
Persisted facts require confirmation against independent evidence. Concurrent mutations require separate run directories, isolated worktrees and build outputs, or serialization where outputs would otherwise be shared.
@figure memory
@excerpt harness/memory/model.md|~ Working ~|4|The four rows separate active state, historical events, reusable facts and reviewed procedure. Their ownership determines how a later session can verify and reuse each kind.


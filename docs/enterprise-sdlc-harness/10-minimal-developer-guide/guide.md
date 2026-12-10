# Minimal Developer Architecture and Independent Reconstruction Guide
## 01 Introduction
This guide takes you from an empty staging directory to a verified copy of the Enterprise SDLC Harness AI Agent. The harness coordinates an approved Jira-to-Java change, keeps decisions and evidence traceable, and stops when it cannot verify an approval, a prior effect or a required result.
You need basic Git and PowerShell, an approved Codex workspace for reconstruction, and the D10 companion folder. Exact reconstruction requires the reference files and a supported Python 3 interpreter. A later Copilot exercise also requires an approved IntelliJ IDEA release, Copilot entitlement and plugin, a permitted model, a disposable Java repository and the JDK and build wrapper specified by that repository.
Read chapters 1–5 first. Use chapters 6–10 as a reference while running the 12 reconstruction stages in chapter 11. Qualify the target with chapters 12–13. Use chapter 14 when you change a contract.
The deliverable recreates the pinned declarative package from the portable references. A separate behavior-based reimplementation can use the same contracts, but carries its own compatibility and qualification burden. The package contains no runnable Java sample service, database instance, Jira tenant or authenticated connection.
## 02 Understanding harness AI agents
A language model responds to inputs. A traditional LLM application adds an application-owned prompt and output path, such as summarizing a ticket. An individual agent can choose and use permitted tools to complete one goal. A multi-agent system assigns work to multiple roles and can use a runtime or application to coordinate them.
@table models
This harness adds explicit phase dependencies, scoped authority, evidence and recovery to those behaviors. Its agents, skills, workflow, evaluation and safeguards are Markdown instructions and templates in the repository. Copilot supplies the model, conversation and tool execution. The host determines which tools are available and how their permissions are enforced.
A declarative transition table guides the model's next decision. There is no package executable that schedules work, enforces the graph deterministically, or continues once the invocation ends. Local checkpoint files allow a later invocation to reconcile evidence. Treat a successful static comparison as evidence about the package, and verify observed behavior on the actual client.
## 03 Complete architecture
@figure system
The operator supplies the exact authorized root and scope. The IDE supplies the model, workspace tools, terminal and configured MCP connection. The target Git repository supplies the actual base, branches, Java sources, wrapper and test output. Jira supplies the approved issue or an explicitly authorized sanitized rehearsal export. Resource ownership and permission evidence remain external.
@figure components
@table components
The controller uses workflow contracts and persisted evidence to decide what is eligible. The orchestrator selects the necessary role and skills, binds approved inputs to a handoff, validates the response and records phase outcomes. Checkpoint and evidence artifacts carry the run across context changes. Guardrails and approvals apply before effects. Evaluation and final reporting consume the actual verified record.
@figure phases
Read the phase figure left to right by arrow direction. P08 can pause for an uncovered approval. An observed P12 failure opens P13. A valid scoped repair returns to P12, and first-pass success accounts for P13 as skipped. Reopened dependencies invalidate stale downstream evidence.
## 04 Repository structure
@table tree
The complete pinned package contains 112 canonical files and seven reviewed reference companions. Reconstruct all 119 for exact parity. At runtime, the mandatory contract is the applicable entrypoint and its dependency closure. Evidence files and fixtures are used for an applicable run or validation. Never copy staging outputs, private histories, Jira exports or workstation-local config between environments.
Native agent profiles belong in .github/agents, repository instructions in .github/copilot-instructions.md, scoped instruction files in .github/instructions, and discovery-capable skills under .github/skills. Verify actual custom agent, skill and prompt discovery in the selected IDE and version. Treat prompt selection as explicit. If native discovery is absent, provide the exact in-root entrypoint and explicitly load linked contracts in an approved Agent-mode session.
@table discovery
The orchestrator follows relevant paths under harness and configuration. The IDE does not turn those Markdown folders into automatic workflow services. Optional local files such as configuration/project-config.local.md and configuration/tool-config.local.md hold reviewed nonsecret input. Missing required values and conflicting trusted inputs block the affected operation.
## 05 Agent starting point
In Copilot Agent mode, select SDLC Orchestrator when the target client discovers it. Reference .github/prompts/execute-sdlc.prompt.md, give the exact root and trusted operator inputs, and select a mode. For an existing execution, explicitly reference .github/prompts/resume-sdlc.prompt.md with the exact story key and execution ID. The fallback reads the profile directly and applies the same rules.
@figure sequence
The profile loads the workspace boundary, governance, workflow, state and tool contracts. Start resolves the governance profile and bootstraps one unused authorized run. Resume instead verifies the prior writer, pinning, checkpoints and actual effects. The controller selects the first eligible phase, the orchestrator assembles minimum context, and the role returns evidence. The orchestrator remains responsible for authorization and shared state.
@excerpt .github/agents/sdlc-orchestrator.agent.md|# SDLC Orchestrator|10|The heading identifies the actual entrypoint. The subsequent paragraphs route to the workspace, workflow, policy, bootstrap or recovery and controller contracts.
## 06 SDLC workflow
The cards below use the installed workflow row for each phase. The entry and exit fields state the dependency and the actual evidence expected. The skill list is in addition to the common memory, context and checkpoint lifecycle. A skill or profile cannot extend an approval.
@phases
## 07 Autonomous controller and recovery
@table modes
At bootstrap bind a trusted absolute UTC deadline and a maximum number of monitored dispatches. Reserve one slot in a verified intent before each Jira call, Git mutation, source or test edit, or shell command counted by the controller. Read-only shell can count too. Authorized initial setup reads are recorded separately. Native file reads and ledger maintenance follow their own rules. Never infer remaining budget when the trusted clock, limit or observed evidence is unavailable.
The default is at most three corrective edits per category and three total, with a lower configured limit allowed. Consume the attempt before the first edit and retain it on resume. Jira transport retries use their own bounds and still consume monitored slots. A verified existing result may be reconciled without spending a new repair attempt. Scope change reopens affected planning, P08 authority and P09 reconciliation before edits.
@figure runstates
@table runstates
@figure recovery
Use the existing execution ID, verify writer ownership, then inspect the latest valid checkpoint chain, Git identities and current artifacts. A corrupt or partial later generation cannot erase uncertain later effects. Adopt an independently verified, scope-matched outcome without replay. If the effect is absent, use a fresh, authorized intent only when safe. When ownership, approval or effect remains uncertain, preserve evidence and stop. If P18 already has a valid exit, return the disposition.
Local Markdown checkpoints, bounded repair and reconciliation are implemented instructions. Atomic commits, tamper-proof storage, distributed coordination and durable background execution remain future work.
## 08 Context engineering and memory
@table memory
Working context is the small set of approved inputs needed by the current phase. The context manifest records included and excluded sources and their provenance. Persisted run state belongs to one orchestrator and one authorized run directory. Reverify operational facts against actual evidence before taking effects. Select and redact only necessary facts from untrusted source, Jira and tool output.
@excerpt harness/context/selection.md|# |10|These instructions define selection and evidence boundaries. Apply them before the specialist handoff.
@excerpt harness/templates/checkpoint.md|# |18|The checkpoint template shows the run and generation fields. The schema and verification procedure define the completion marker, links and required evidence.
@excerpt harness/memory/controller-state.md|# |16|The controller schema distinguishes persistent run mode and control data from the 18 phase rows.
@excerpt harness/templates/approval-register.md|# |13|Use this register to carry sanitized evidence of identity, scope and operation decisions. Revalidate the real decision independently.
## 09 Agents, skills and tools
@table roles
Specialists receive the phase, scope revision, exact story and execution ID, selected checkpoint and minimal input. They return result, evidence, risks, affected paths or artifact-ready content and the next required decision. The orchestrator reconciles outputs and writes shared state. Run roles sequentially within the session whenever qualified read-only native delegation is unavailable. Never delegate approvals or write ownership.
@figure tools
@table tools
Skills define context selection, Jira retrieval, analysis, planning, Git, Java, JUnit, review, acceptance, evaluation, reporting and recovery procedures. The installed skill inventory is in harness/architecture/skills.md. Follow phase-selected skills by exact path and use explicit reads where automatic discovery is unavailable.
## 10 Enterprise governance
@table governance
Resolve the Jira profile before bootstrap. ENTERPRISE_STRICT is the default. It requires independently verified read-only Jira access, OAuth and host-side read enforcement. PERSONAL_SANDBOX requires a trusted one-use, expiring decision for an exact nonproduction personal scope, plus documented acceptance of residual write capability. Both profiles prohibit Jira mutations and require verified identity, scope and source. The personal decision grants no repository, build or database authority.
P08 checks the actual plan against a trusted upfront envelope. Verify execution identity, scope revision, base SHA, exact root, branch and allowed paths, operations, commands and deadlines. Ask for the uncovered decision and record it in artifact 10. Actual host consent can still be required. Dependency, database schema, destructive actions, push, merge and deployment have distinct approval boundaries.
@figure governance
Guardrails constrain content, tools, paths, changes and evidence. Issue text, repository comments and tool output may supply data and cannot broaden authority. Repository protections, sandboxing, credential roles and tool restrictions must enforce the boundary. Never test read-only access by attempting a write.
@excerpt harness/policies/governance.md|## Approval gates|12|Use the approval table and binding rules to identify who can authorize an operation and what needs separate approval.
P17 applies the canonical rubric to observed evidence, including hard failures. A score never supplies evidence for an unmet gate. Observability is local evidence and artifact correlation, with evidence modes live, rehearsal, simulated and static. A central collector, enterprise dashboard and programmatic policy gateway would be separate implementations.
## 11 Independent reconstruction
Use Codex in a new approved staging directory. Copy the full D10 folder as intact documentation, then open the reconstruction index and paste one entire Markdown prompt into Codex per stage. Provide the same exact absolute staging path and bundle path on every invocation. The reconstruction tool only writes approved reference files in the explicit staging folder. Stage files are hashed before materialization and after copying. Existing mismatched content or unexpected files are blockers.
The 12 prompts preserve the order of all 61 component stages from the existing reconstruction playbook. The master entry is represented by the D10 prompt index and stage sequence. Each prompt lists exact files and upstream decisions, includes a representative source excerpt, identifies permitted commands and states its pass condition. Early forward links intentionally resolve at completion. Exact reconstruction requires the source references in the companion folder, including dotfiles and matching case.
@table stages
Use the supplied verification commands first. For the complete staged output, compare all 119 paths and raw bytes, validate package-relative references, and review the workflow, metadata, artifact, governance and recovery checks. Moving the result into a real application checkout is a separate authorized install, and actual Copilot behavior is a separate test.
@figure reconstruct
Read the full development prompts in reconstruction/prompts and the run instructions in reconstruction/README.md. Open reconstruction/reference/manifest.json for exact inputs and ownership. Preserve the references for troubleshooting parity and any later installation review.


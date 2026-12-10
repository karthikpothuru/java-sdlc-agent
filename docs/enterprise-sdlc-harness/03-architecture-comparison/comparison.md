## 01 Executive summary
For a short, low-risk task, a developer can coordinate separate agents with little setup. A basic orchestrator reduces manual routing where work is repeatable. The existing declarative SDLC harness adds phase gates, scope and authority checks, shared local execution state, recovery and evidence-linked outcomes. Its Markdown contracts improve reviewability while relying on the Copilot host and model to interpret them. Use independently enforced controls for higher-risk operations and qualify recovery and the target client before relying on native execution.
## 02 Business problem and SDLC automation objectives
An organisation needs to connect a Jira request to a bounded Java change and demonstrate that the selected behavior, authorization, tests and reviews belong to the same revision. Manual transfer creates gaps when people omit intent, test scope or approval. Automation objectives are stable handoffs, bounded execution, recoverable effects and evidence suitable for human review.
## 03 Introduction to AI agents
An AI agent uses a model to interpret a task, choose steps and work through available tools. The surrounding host provides access to files, terminal and connectors and mediates consent. The model can interpret observations and produce proposals. Trust a test count from a fresh observed report on the required inputs, and rely on the approved owner and technically enforced permissions for authorization.
## 04 Introduction to individual task-oriented agents
A task-oriented agent specializes in a focused activity such as extracting acceptance criteria, proposing design or creating tests. In Model A the developer supplies the inputs, decides when to move on and carries provenance between sessions. Specialized prompts can remain small. The team's manual coordination determines the integrity of dependencies and evidence.
## 05 Introduction to multi-agent systems
A multi-agent system assigns work to roles and coordinates their results. Model B assumes a basic central router, shared task execution and structured handoffs. Durable state, policy enforcement, independent evaluation or reconciliation can also be added to such systems. Their absence here is a reference-model assumption, with no claim about particular products.
## 06 Introduction to AI harness architecture
A harness defines the operating environment around a model and the tools it can use. This implementation defines execution inputs, interpretation rules, state and context boundaries, authorization checks, required observations and completion criteria in repository Markdown. Its scope is a Copilot Agent session and local artifacts. The host and external policy systems supply actual enforcement.
## 07 Traditional independent SDLC agent operating model
The developer sends requirements analysis to a Requirements agent, design to a Design agent, local changes to Development, tests to Testing, review to a Code review agent and reconciliation to Reporting. The developer remains the coordinator and can choose separate tools for each role. Manual notes or the team's existing change process carry prerequisites and evidence.
@figure independent
## 08 Basic orchestrated multi-agent operating model
A central orchestrator receives an assignment, selects roles, waits on dependencies and collects outputs. A shared task record reduces manual transfer and can make repeated tasks easier to follow. The coordinator still needs explicit application scope, authorization, retry semantics and evidence rules if those guarantees are needed.
@figure basic
## 09 Existing declarative SDLC harness operating model
SDLC Orchestrator owns P01, P08 and P09 and the shared ledger across all phases. Nine specialists perform bounded analysis or delivery roles through 22 skills. Seven named Markdown prompts cover lifecycle and scoped tasks. P01–P18, three execution modes, context selection, working/episodic/semantic/procedural memory, schema 2, checkpoints and resume are declared in the package. Jira MCP, Git and build tools operate through the approved host. Approval, guardrails, evaluation, observability and completion reconcile against observed evidence.
@figure harness
@excerpt .github/agents/sdlc-orchestrator.agent.md|**Before every phase**
## 10 Architecture comparison
A puts coordination in the developer's hands. B puts coordination in a task router with specialist handoffs. C binds orchestration to verified phase prerequisites and a reconstructable evidence chain. The benefit of C is a common reviewable procedure. Its additional cost is maintaining policies, templates, state semantics and runtime qualification.
@figure side
## 11 Agent responsibility and ownership comparison
A assigns accountability for output suitability to the developer at each handoff. B gives the orchestrator task selection and delegates output production. C additionally reserves state writes and authorization verification for SDLC Orchestrator. Native delegation is optional and only accepted under enforceable read-only scope. Sequential role performance remains available under the same contracts.
@figure independent-seq
@figure harness-seq
@excerpt harness/workflows/handoffs.md|The orchestrator directly owns
## 12 Workflow orchestration comparison
A allows the developer to choose the next task. B enforces the ordering implemented in the router. C specifies P01–P18 with conditional P12/P13 repair, provisional planning, scope reapproval, invalidation and verified final disposition. AUTONOMOUS continues eligible work. STEP_BY_STEP processes one eligible phase at most per invocation. READ_ONLY stops after P07 with protected outputs. Authority and actual host consent still apply.
## 13 Context engineering comparison
A manually passes a story, diff and selected outputs. B can send task envelopes to specialists and reduce repeated briefing. C prioritizes current governance, approvals and verified phase evidence, followed by supporting facts. It records why a source is loaded and rebuilds context on resume and invalidation. Too little context risks an incomplete decision, and too much can obscure mandatory controls.
@figure context
@excerpt harness/context/selection.md|Record purpose, priority
## 14 Memory management comparison
A may use local notes and repository history. B can share a task record and additional stores if designed. C separates the current working snapshot, episodic event history, reviewed semantic facts and procedural rules. Operational artifacts remain local to their run, while approved reusable facts may have separate provenance. Memory is evidence to validate, with no independent approval authority.
## 15 State management comparison
A can derive status from Git and manual notes. B may track task status centrally. C specifies versioned file-backed state with separate phase and run dispositions, selected Jira revision, scope, approvals, budget, pending operation and actual Git evidence. Schema 2 is current for new runs, and schema 1 remains readable under legacy stepwise rules. 09 projects the selected generation.
@figure memory
## 16 Checkpoint and recovery comparison
A's developer reconciles prior activity before rerunning a task. B can retry using its task record and any recorded tool receipt. C requires independent postconditions, lineaged checkpoints and a single writer. A verified effect is adopted under its original ID. Fresh retries need current scope, budget and evidence. Torn or conflicting state can stop progression.
@figure recovery
@excerpt harness/recovery/resume.md|4. Match pending
## 17 Tool integration comparison
A can use different connections and tools per specialist, increasing flexibility and manual policy comparison. B may connect tools centrally or expose them per role. C checks actual capabilities and cwd, supports approved Jira reads via official MCP or separate rehearsal source, verifies Git and app scope and records command and tool outcomes. Missing mandatory capabilities block or require an approved equivalent.
## 18 Human approval and authorization comparison
A can use an external change ticket and per-task operator approval. B can make an approval task explicit. C binds actual P08 plan to trusted actor, root, base, branch, scope, commands, paths, expiry and prerequisites and rechecks before effect. Host consent remains separate. An approved proposal does not implicitly authorize changed work.
@figure approval
@excerpt harness/policies/upfront-authorization.md|At P03/P04
## 19 Guardrail and security comparison
A's least privilege can be strong when each specialist has a dedicated host or identity. B can centralize tool brokerage and add policy checks. C declares containment, no Jira writes, data minimization and scoped approval checks. ENTERPRISE_STRICT requires independently verified read-only Jira identity and enforced MCP read restrictions. PERSONAL_SANDBOX requires trusted, exact, one-use expiring personal nonproduction approval and records actual restrictions. Use host, identity, filesystem and Git controls for technical enforcement.
@figure trust
## 20 Evaluation comparison
A may use human or specialist review on individual outputs. B can add an evaluator and shared completion criteria. C defines a 100-point rubric, current evidence, mandatory overrides and thresholds. PASS is 90–100, REVIEW_REQUIRED is 75–89, and FAIL is below 75 or overridden. P17 can complete with a negative outcome and P18 can still report it.
## 21 Observability and auditability comparison
A can combine operator notes, IDE output and Git history. B can collect task and tool events. C declares append-oriented events and records linked intents/outcomes, revisions, metrics and local artifacts. Capture source and evidence mode matter. The ledger can be incomplete when the host stops, and no automatic external audit pipeline is provided.
@figure evaluation
## 22 Requirements traceability comparison
A depends on the developer to connect the issue to design, code and verified tests. B can pass stable requirement IDs between tasks. C expects 01, 04/05, 08, 12 and 15 to connect the selected requirements revision to current verification. Refresh stages a candidate; adoption invalidates affected evidence and may require P08 reapproval.
@figure trace
## 23 Failure handling comparison
A's operator decides whether to retry, correct or stop. B can route and retry tasks if specified. C classifies an observed P12 failure and bounds P13 repairs with shared attempts. Unknown results require reconciliation. Review or acceptance findings can reopen an authorized phase, invalidate dependent evidence and require fresh checks. A stopped run reports current evidence and its actual disposition.
## 24 Developer experience comparison
A gives experienced developers fine-grained control but requires handoff and audit discipline. B reduces routing work but introduces orchestration decisions and role debugging. C gives a common P01–P18 and artifact vocabulary, with more upfront input and evidence review. Training should explain progression modes, scope, artifact review and interruption.
## 25 Enterprise governance comparison
A can fit narrow tasks inside a mature existing change process. B can coordinate broader work when the surrounding organization supplies permissioning and evidence. C adds explicit procedural review points, role boundaries and reconstruction documentation. Adoption depends on accountable owners, least-privilege host configuration, independently observed tool restrictions and appropriate data retention.
## 26 Deployment and maintenance comparison
A may install role prompts individually. B additionally deploys and maintains routing and any shared task service. C installs reviewed paths at the authorized Java repository root, resolves instruction conflicts and verifies client discovery. Maintain phase, skill, template, policy and ledger contracts together. The reference client is IntelliJ Copilot. VS Code remains a portability path subject to client validation.
## 27 Cost, complexity and performance considerations
All comparisons are qualitative. A can reduce setup but repeat retrieval and manual briefing. B can reuse handoffs but adds orchestration calls and coordination work. C can reduce avoidable context loading and continuation prompts through explicit state and context selection, while validation, journal writes, scope checks and rechecks add work. Model choice, workload, consent, monitored calls, time boxes, network and build dominate measured latency or cost. Establish a matched baseline and observability before asserting any improvement.
## 28 End-to-end Jira-to-Java use case comparison
Illustrative DEMO-101 concerns catalog-api and GreetingFormatter.formatName. Trim leading and trailing U+0020 only. Preserve tabs, interior spaces and the existing null result. The D03 fictional F0 implementation trims too broadly and T04 fails; F1 repairs the edge scan.
@figure story
@figure basic-seq
@table story
## 29 Architecture limitations and trade-offs
Model C makes expected behavior explicit but does not guarantee interpretation, atomic writes, locking, automatic persistence or tamper authentication. Sequential specialists reduce dependency on native delegation. Preview features vary by installed client. Previous observations comprise a synthetic-export rehearsal, two bounded recovery exercises and simulated contract fixtures. Current authenticated Jira-to-P18 qualification remains open. Historical out-of-root reads, evidence-mode values, timestamp defects and stale/partial report coverage remain open.
## 30 Enterprise adoption recommendations
Start with independently bounded agents for low-risk advisory work or small teams with established manual approvals. Add orchestration when repeated handoffs justify a shared task procedure. A declarative harness fits repeatable Java work that can be reviewed phase by phase and qualified in a nonproduction target. Financial services, insurance and other regulated teams should require independent entitlements, explicit scope, local data classification, audit ownership and tested recovery. High-risk production effects need durable technical enforcement and existing release controls, with a qualified separation from the agent's local SDLC run.
## 31 Architecture decision matrix
Use the actual risk and approval requirements rather than team size alone. Treat the programmatically enforced option as a design choice with additional implementation, verification and operational cost.
@table decision
## 32 Future evolution roadmap
These are proposals. Add deterministic controller and machine-validating schema to reduce transition ambiguity. Use transactional checkpoints, durable execution storage and locks if multi-user concurrency and recovery need stronger guarantees. An independent policy engine and restricted tool gateway could bind identity, scope and operation before dispatch. Central configuration, a governed registry and CI integration could support versioned rollout. Centralised observability and automated evaluation could collect independent records with scoped retention and evidence disclosure. Model portability and curated memory retrieval need feature parity, proven evidence attribution, isolation and data governance.
@figure evolution
@table roadmap
## 33 Conclusion
Model selection should follow the required authority, consequence of failure and evidence burden. The existing declarative harness is a source-reviewed control layer for a Copilot session. Moving integrity or permission guarantees into programmatic controls would require implementation, deployment and independent testing before relying on them.
## 34 Glossary and references
Agent means a model-driven task executor. Orchestrator means the role that selects eligible work. Scope means the approved identity, effect, files, behavior and command. A checkpoint is a versioned snapshot correlated to independent evidence. A projection is the derived 09 view. MCP is Model Context Protocol. A hard failure overrides the score. Production readiness requires the organization's own controls and qualification.
Model C evidence is grounded in the repository references below. Models A and B are constructed comparison references, and future enforcement is proposed.
@refs
## 35 Dimension-level comparison and validation appendix
The worksheet provides one row per comparison dimension. Model A and B advantages and costs are in the same cells as the assumptions they depend on. The C evidence column identifies declared behavior in the source, with enterprise considerations and uncertainty in the final column. No latency, cost, reliability or productivity measurements were taken.
@table dimensions


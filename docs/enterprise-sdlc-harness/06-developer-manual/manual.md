## 01 Welcome and purpose
You have been assigned a Jira story in a Java application. This guide shows how to ask the SDLC Harness to help, check what it actually did and stop when required. You need basic Git, Java and JUnit. You do not need prior experience with AI agents.
## 02 What is the SDLC Harness Agent?
An agent uses a model to choose actions and can ask its host, such as IntelliJ Copilot, to read files or run tools. A harness surrounds that agent with workflow rules, permissions checks and records. SDLC Orchestrator starts the run, assigns work to roles when appropriate and tracks which phase can run next.
## 03 What can the agent do?
With your approved scope it can read an approved Jira issue, analyse the Java repository, propose design and tests, and produce local evidence. Once authorised, it can create or reconcile an exact local branch, make scoped Java and JUnit changes, invoke approved checks and write reviews, evaluation and final report.
## 04 What can the agent not do?
An issue description cannot grant permission. The harness prohibits Jira changes. You need separate organisation authorization for creating pull requests, pushing, merging or deploying. No new dependency or schema change is assumed. A chat summary does not prove work happened. Use actual command results, file diffs, fresh tests and checked records.
## 05 Basic agent terminology
A host is the IDE that supplies the model, file tools and tool consent. A profile sets a role, and a skill describes how to do a particular task. A prompt is the request or named Markdown instructions. A phase is one ordered work step. Context is the information loaded now. Memory is approved structured information carried from one step to another. A checkpoint is a saved version of execution state used when checking what already happened. An artifact is a named output file. A guardrail limits allowed actions.
## 06 Developer prerequisites
Obtain an organisation-approved Windows workstation, IntelliJ and approved Copilot plugin, account and model, Git, PowerShell and application JDK/wrapper. Confirm the approved application repo, Jira identity/source, exact issue, branch policy and ignored local artifact storage. Ask the repository and Jira owners about scope and the retention owner about storage. If any item is missing, follow D06A and hold the affected action.
## 07 First-time workstation preparation
Open approved PowerShell and run the version checks below. In IntelliJ verify the actual project/build JVM and approved Copilot plugin. Compare the output to project prerequisites. Missing Git, mismatched JDK or unavailable entitlement needs its owner before continuing. Do not run a wrapper merely to discover whether a project has one.
@block versions
## 08 Receiving an assigned Jira story
Open Jira Cloud using the organisation account and find the assigned key in the approved project. Confirm the intended behavior, module, acceptance criteria and Definition of Done. Use the approved tool connection when you run the agent. Do not paste confidential issue material into an unapproved chat. The tutorial uses synthetic DEMO-101 from a separately authorised export rehearsal. Replace examples with your verified deployment values when performing real work.
## 09 Understanding Jira acceptance criteria
DEMO-101 uses catalog-api and GreetingFormatter.formatName. Trim leading and trailing ASCII space U+0020 only. AC1 covers edge spaces, empty and all-space strings. AC2 preserves tabs, non-ASCII whitespace and internal spaces, such as the two spaces in “Ada  Lovelace”. AC3 retains the existing null result. R1 is the sample selected requirements revision, S1 is the sample scope, and BASE_A is a placeholder for an actual approved SHA. An ambiguous criterion should become a question for the story owner before implementation.
@figure tutorial
## 10 Cloning the Java application repository
Obtain the authorised clone URL, unused approved destination and base ref/SHA from the repository owner. In approved PowerShell replace placeholders and run the clone only if the operation is approved. It creates a checkout and contacts the approved Git host. Use the read-only Git checks to verify that the root and base match. If they differ, stop and resolve the checkout or authority.
@block clone
## 11 Opening the repository in IntelliJ
Use IntelliJ's Open action and choose the exact Git root, not just the Java submodule. Confirm the project view shows the expected module, build wrapper and .github. In its terminal run the read-only root check. A different root from the operator decision must be reconciled before continuing.
@block git
## 12 Installing or verifying the harness
Check AGENTS.md, .github/copilot-instructions.md, .github/agents/, skills, prompts and scoped instructions plus harness/ and configuration/. Review the approved overlay with the repository owner. Do not replace existing configuration to make paths match. If the harness is absent, use D06A's package, exact-source or prompt-based route and verify actual installed paths. Confirm ignored artifact storage before starting a run.
## 13 Configuring GitHub Copilot
If your desktop owner authorises Marketplace installation, open IntelliJ Plugins settings and select the approved GitHub Copilot plugin; restart if required. Use Tools → GitHub Copilot → Login to GitHub with your managed account. Open Copilot Chat after browser activation. Keep device codes out of screenshots. Sign in through the managed account flow and verify entitlement, Agent mode and approved model. In supported builds use Chat settings → Customizations → Workspace to check installed files. On a benign approved probe verify the root and actual loaded references. If a feature is absent, confirm the documented file-reference fallback or ask the administrator.
## 14 Configuring Jira MCP
MCP is how the client asks the approved Jira service for data. In IntelliJ Agent mode open the documented tools control Configure your MCP server and Add MCP Tools. Merge the credential-free entry into the client-opened file. Use approved browser OAuth and managed MFA where required. Verify actual identity, exact site and read scope with Jira/IAM ownership. ENTERPRISE_STRICT is default and needs independently verified read-only identity and MCP permissions. PERSONAL_SANDBOX is an exact personal nonproduction, one-use, expiring exception approved by the trusted operator. Neither permits Jira write. If OAuth, identity or enforcement is unverified, stop live intake.
@block mcp
@figure approval
## 15 Selecting SDLC Orchestrator
In the bottom agents selector in Copilot Chat, select SDLC Orchestrator. Published JetBrains guidance uses Configure Agents… → Chat Agents → Workspace for workspace agents. Verify that this target build actually shows the profile. If unavailable, enter stock Agent mode and explicitly reference .github/agents/sdlc-orchestrator.agent.md and .github/prompts/execute-sdlc.prompt.md. Stop if essential tools or scope boundaries are unavailable. Do not invent slash commands.
## 16 Understanding execution modes
READ_ONLY permits approved reads and protected local planning/ledger outputs through P07; no branch, app edit, build or test. STEP_BY_STEP processes at most one eligible phase per invocation. AUTONOMOUS progresses eligible phases in the same invocation until a real gate or stop. Host tool consent, trusted business approval, finite budget and verifying the previous phase apply. Evidence mode is separate and identifies whether results are live, rehearsal, simulated or static.
## 17 Preparing the first execution prompt
Have the exact Jira key, source and site where applicable, canonical root, approved ref/SHA, product/module, execution mode, profile, allowed paths and operation scope, app wrapper commands/cwd, finite deadline and slot cap, retention owner and intended outputs. Specify whether this is an approved sanitized export rehearsal. In the teaching story the intended delivery branch is feature/DEMO-101-ascii-trim. Do not invent a SHA, approvals, or live receipt. Send examples U01–U04 only after verifying actual context.
@prompt U01
## 18 Starting a new execution
Open SDLC Orchestrator and use execute-sdlc if the installed client offers its named entry. Otherwise paste U01's explicit file-reference request. P01 validates exact root, tools, storage, and workflow/evidence mode, then verifies the bootstrap and phase checkpoint. Expect a new run ID and a validated status. If the root, source, retention or authority is unresolved, fix the missing prerequisite rather than starting in a different checkout.
@figure lifecycle
## 19 Monitoring initialization
P01 Initialization is owned by the orchestrator. Read 09 and 11 for actual root/base, governance binding, tools and unresolved items. PASSED means prerequisites and bootstrap were verified. A missing JDK or non-ignored artifact path can block. Confirm your exact run ID before any later resume.
## 20 Reviewing Jira requirements
P02 Requirements uses Requirements and the Jira and requirements skills. Review 01, planned 08 and the selected revision with cited receipts or export provenance. Check AC1–AC3 and Definition of Done. A missing field that changes scope blocks. Ask the story owner for attributed clarification. Do not allow failed live retrieval to silently become a rehearsal.
## 21 Reviewing repository analysis
P03 Repository uses Code analysis to check actual product/module against the story and inspect the pinned base. Open 02 and compare the root, BASE_A placeholder versus real approved SHA, wrapper and target file references. COMPLETED requires aligned product/module and scoped evidence. Stop if the application identity is wrong.
## 22 Reviewing impact analysis
P04 Impact uses Code analysis to map criteria to affected code, API, data and tests. Open 03 and trace AC2 to the existing formatter and regression risk. Check boundaries, including that controller, dependencies and schema stay outside the proposal. Return unclear impact for clarification before design.
## 23 Reviewing HLD and LLD
P05 Architecture uses Architecture. An HLD explains components and interactions. An LLD specifies implementable behavior and edge cases. In 04/05 check that the existing formatter remains the boundary and the edge scan removes U+0020 only. Verify the links in 08 before the plan.
## 24 Reviewing development plans
P06 Development planning uses Architecture. Open 06 and check the exact source/test paths, branch strategy, order and separate approval needs. S1's example scopes only GreetingFormatter.java and GreetingFormatterTest.java. If another file or dependency is needed, ask for a revised plan before approval.
## 25 Reviewing test plans
P07 Test planning uses Testing. Open 07 and planned 08 IDs. Expect normal, invalid/boundary and regression cases and exact commands and expected reports. DEMO-101 T01–T05 cover ASCII edges, empty/all-space, internal spacing, tabs and null. Planned IDs are not results. READ_ONLY ends here.
## 26 Providing human approval
P08 Human approval compares the actual plan against a trusted decision. Review 01, 06, 07 and 10. A scope match can pass without duplicate approval. If work is uncovered, ask for an exact diff and decision; use U15 as a representative approval only when you are the authorised actor. Use U16 to reject or U17/U18 to ask for plan clarification. Check actor, expiry, scope, base, branch, exact paths, command/cwd and what remains pending. Host consent remains a separate prompt.
@prompt U15
@prompt U16
@prompt U17
@prompt U18
## 27 Reviewing feature branch creation
P09 Branch creation is orchestrator-owned. Inspect Git and the exact approved branch/base in 09 and the pre/post checks in 11. For an existing branch, classify verified previous effect versus collision. Dirty ordinary worktree blocks. Preserve user changes and ask the owner about approved isolation. Never recreate a verified branch.
## 28 Reviewing Java code changes
P10 Implementation uses Development. Inspect 15, actual diff and the approved two-path scope, then link implementation evidence into 08. In the illustrative F0 edit broad string stripping risks removing tabs. Unexpected paths, configuration or public API changes require a separate decision. A change report alone does not prove the outcome.
@prompt U19
## 29 Reviewing generated JUnit tests
P11 JUnit generation uses Testing. Compare each test ID and assertion to 07 and 08. Verify only approved test paths changed and existing assertions remain meaningful. Inspect focused scenario, fixture setup and edge-case expected behavior. Results still require P12.
@block junit
## 30 Reviewing test execution results
P12 Test execution uses Testing. Confirm the approved command and cwd in 10, fresh command-specific reports and current input fingerprint in 12, and relevant links in 08/11. Check counts for discovered, passed, failed, skipped and errored tests, invocation exit and required module verify. Maven Surefire reports are commonly under the module's target/surefire-reports and Failsafe under target/failsafe-reports where configured. Gradle commonly writes build/test-results/<task>. Use actual 07/12 locations. A passing build does not prove every criterion was exercised.
@block tests
## 31 Understanding failed test repair
P13 Failure and repair uses Development. An observed P12 failure such as synthetic F0 T04 authorizes no new work by itself. Confirm approval, source scope, budget and cause. The example consumes REPAIR-1 before correcting the ASCII-only edge scan, then reruns P12 on F1. Default three automatic corrective attempts total across categories; preserve counts after resume. First-pass P12 success can record P13 SKIPPED. Stop when scope, cause, environment or budget is unresolved.
@prompt U20
## 32 Reviewing code review results
P14 Code review uses Code review. Open 13 with the current scoped diff, design and fresh tests. Review severity, path, evidence and disposition. Blocking findings may reopen P10/P11 with scoped authority and invalidate old evidence. Verify fresh P12 and review evidence before following P15.
## 33 Reviewing security review results
P15 Security review uses Security review. Open 14 and inspect the changed trust boundary, input checks and handling of data and dependencies. Check that conclusions apply to the actual diff and verified scope. Unresolved blocking or critical findings stop; report them without copying sensitive content or probing unauthorized systems.
## 34 Reviewing acceptance validation
P16 Acceptance uses Evaluation and 08. Match each mandatory criterion to R1, design, approved code and fresh observed tests and reviews. For the example AC1 covers edge and empty behavior, AC2 protects whitespace and AC3 null. An absent test or unverified manual check must not be marked PASS. Ask for verified evidence or a bounded approved correction.
## 35 Understanding agent evaluation
P17 Evaluation assesses requirements, design, implementation, tests, security and governance, documentation and evidence. Read 16 and inspect each claim and current artifact link. Missing evidence scores zero where applicable and can trigger hard failure. PASS 90–100, REVIEW_REQUIRED 75–89, FAIL below 75 or overridden. A score does not establish production readiness.
@table rubric
@table scores
@excerpt harness/evaluations/rubric.md|Thresholds are PASS
@prompt U21
## 36 Reviewing final execution reports
P18 Final reporting uses Reporting and the orchestrator. Verify 17, changed files in 15, all mandatory exits, current approved branch and tests, 16 disposition and verified P18 checkpoint/09 read-back. The synthetic D03 example F1 has focused 5 passing, module suite 12 passing and rubric 97, with one repair. P18 may report a negative evaluation. An interim halted report does not establish completed P18.
@prompt U22
## 37 Understanding execution artifacts
Find one local ignored folder artifacts/DEMO-101/DEMO-101-r1/ in the synthetic rehearsal. Substitute actual approved story key and execution ID. Every artifact is inside this folder unless approved workspace evidence is referenced separately. Read examples as illustrations. Keep records only according to approved local retention; never commit or send them without separate authorization.
@block artifact-tree
@table artifact-index
@table supplemental
## 38 Understanding checkpoints
A checkpoint stores the last verified phase, scope and observed effects. Use the most recent validated generation, then compare 09, operations in 11 and actual Git/reports. Schema 2 is current and schema 1 remains readable under legacy STEP_BY_STEP rules with current verification. The 09 file is a view and can be stale. If the chain or writer is uncertain, preserve files and request recovery.
@block checkpoint-example
@prompt U13
## 39 Resuming interrupted execution
In a fresh approved session select SDLC Orchestrator and give exact root, story and execution ID using U06. Confirm the old writer stopped. Compare actual branch, diffs, observed command process/status, approval and attempt count before any new action. Adopt a verified prior outcome under its original operation ID. If the effect remains uncertain, block and preserve the records. Resume the earliest verified eligible phase rather than guessing from chat.
@figure resume
@prompt U06
## 40 Refreshing Jira requirements
Use U07 with the same run, approved source and scope. The agent stages a candidate and pauses downstream work. Unchanged material keeps selected revision with revalidation. Material change needs explicit adoption, downstream invalidation and current approvals. A failed refresh keeps the previous evidence and blocks further progress. Do not use refresh to change identity or profile.
@prompt U07
## 41 Running individual agent tasks
The four named prompts help review requirements, draft HLD/LLD, generate JUnit and evaluate evidence. They may be useful independent of a full workflow. Keep applicable scope and approval. A scoped draft cannot advance phase state, and editing JUnit requires valid authority and exact branch/path. The example messages explicitly reference canonical Markdown files.
@prompt U08
@prompt U09
@prompt U10
@prompt U11
## 42 Using READ_ONLY mode
For first inspection select SDLC Orchestrator and use U04 in an approved target. Verify required source access and finite bounds. Review 01–07, 08 plan and verified 09 and 11; no source edits, branch/worktree creation, tests or build. Expect READ_ONLY_SCOPE_COMPLETE after P07 when eligible. Start a fresh delivery run with current authority when needed.
@prompt U04
## 43 Using STEP_BY_STEP mode
Use U03 for a fresh run with exactly one eligible phase per invocation. Read its artifact and gate evidence after each progress action. U05 continues the exact run through the resume instructions. If interrupted, use U06 and reconcile first. A blocker or approval gate takes precedence over an ordinary step pause.
@prompt U03
@prompt U05
## 44 Using AUTONOMOUS mode
Use U02 only with verified authorisation, exact allowed paths and commands, finite UTC deadline/dispatch budget, approved source and scope. Progress does not need arbitrary continuation prompts when eligible. Review actual tool consent and stop for uncovered scope, budget, uncertain state or failed checks. Verify P18 exit and 09 read-back before treating the outcome as success.
@prompt U02
## 45 Troubleshooting common failures
Identify the actual last verified state before retrying. No routine reset, stash, force command, replay or invented evidence. The cases below are independent synthetic walkthroughs with safe decision paths. Historical recovered effects do not close all boundary, timestamp, evidence-mode or stale/partial report gaps.
@table recovery
@figure troubleshoot
## 46 Reviewing changes before pull requests
Run approved local read-only status/diff checks and compare exact changes to 06, 10 and 15. Review tests and current evidence in 08/12 and dispositions in 13/14/16/17. Record unresolved risks and handover to the owner. Use your organisation's separate PR/push/merge/deployment process only with applicable approval. A final local report does not send or publish files.
## 47 Developer responsibilities and security
Keep credentials and confidential issue data out of prompts, logs and screenshots. Verify scope, exact workspace, named decisions, data classification and protected storage. It is acceptable to ask for read-only analysis of an approved module. A request to change unrelated files or create a Jira comment is outside the permitted contract. A guideline in Markdown is procedural; filesystem, identity and tool policy can technically deny prohibited effects. Do not rely on a workflow instruction to replace independent enforcement.
## 48 Frequently asked questions
@table faq
@prompt U12
@prompt U14
@prompt U23
## 49 Developer quick reference
@table quick
@table phase-index
@table phase-display
No approved product screenshots were supplied. The following entries are capture placeholders only. Capture from an approved synthetic session, record actual IntelliJ and Copilot plugin builds (or Git version where noted), and sanitize before release.
@table captures
## 50 Glossary and references
Agent · Model-directed assistant with tools provided by a host. MCP · Model Context Protocol for tool connections. HLD/LLD · High/low-level design. Guardrail · Boundary on permitted behavior. Intent · Verified record before a monitored effect. Outcome · Observed result of that operation. Receipt · Sanitized Jira observation. Scope revision · Versioned set of planned authorized work. Checkpoint · Versioned execution snapshot with evidence and lineage. Projection · The derived 09 view. Evidence mode · Live, rehearsal, simulated or static. Hard failure · A mandatory reason the rubric reports FAIL.
@refs


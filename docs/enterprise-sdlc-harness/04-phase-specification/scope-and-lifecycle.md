## 01 Executive summary
The SDLC Harness is a declarative GitHub Copilot workflow for taking an approved Jira story through scoped Java delivery and evidence-based reporting. It owns 18 phase contracts, a local checkpoint ledger, review and evaluation gates, and explicit recovery paths. The phase table, observed postconditions and independently verified authority govern progression. A completed report may describe an unsuccessful run.

The approved 112-file D01 baseline was reverified before D03. This specification cites canonical files and uses synthetic Java and Spring Boot examples throughout. The examples explain expected behavior and were not executed.

## 02 Purpose and intended audience
Developers use this specification to identify what a phase can do, which evidence it needs and what to inspect when it stops. Technical leads use the entry and exit gates to review handoffs and change scope. Architects use the paths, excerpts and traceability matrices to reconstruct or maintain the declared contracts. D02 describes the overall architecture. D03 traces responsibilities and decisions against canonical source. Complete approved source listings belong to D04.

## 03 SDLC Harness Agent overview
The orchestrator is the sole writer of run memory and directly owns initialization, approval and branch creation. Nine specialist role profiles define bounded inputs, outputs, tools and restrictions. The orchestrator can execute those profiles sequentially in a Copilot Agent session. Native delegation is optional and limited to bounded read-only work with independently enforceable tool scope. Markdown specifies behavior. Git, the IDE, source systems and organisation permissions supply actual capabilities, enforcement and evidence. The package contains no executable phase engine or persistence service.

## 04 Complete P01–P18 lifecycle
Start with a trusted canonical workspace and an unused execution ID. P01 through P07 establish a Jira revision, actual repository alignment, impact, design and an actionable verification plan. P08 matches scope against trusted authorisation. P09 through P13 create or reconcile the local branch, implement, test and repair. P14 through P18 review, check acceptance, evaluate and report. Conditional edges handle interruption, repair, reopened evidence and stopped runs.
@figure workflow

## 05 Common phase execution contract
1. Select the latest validated generation and reconcile actual Git, protected artifacts, scope revision, active Jira binding, prior effects, applicable approvals and current budget. Use the phase graph and state transitions to derive the eligible action.
2. Rebuild minimal context and write and read back PHASE_ENTRY. For a specialist handoff give story key, execution ID, phase, selected generation, scope revision, context references and allowed tools. Receive artifact-ready output, evidence, risks and proposed next decision.
3. Reserve a slot for each monitored dispatch and verify INTENT before dispatch. Match the pinned root, exact command or target, pre-state, current authority and expected postcondition. Read-only shell probes after bootstrap are monitored. Native local file reads and authorised ledger maintenance are excluded from the slot count.
4. Observe the result and link it to the operation ID in 11 and the OUTCOME checkpoint. Preserve uncertainty and suspend new effects when result evidence cannot be resolved. Apply gate and transition logic only after independently verifying phase evidence.
5. Verify the phase exit, refresh 09 and working memory, append relevant history and select the next eligible action. A documented conditional skip has its own verified exit. Pause at actual blockers or scope boundaries.

AUTONOMOUS advances eligible work in one invocation, with applicable consent and business approval. STEP_BY_STEP processes at most one eligible phase per invocation and persists a step boundary when work remains. READ_ONLY allows authorised reads and protected ledger and design outputs through P07. It excludes branch/worktree creation, application edits, builds and tests and requires a fresh run for delivery. Evidence mode is a separate field: live, rehearsal, simulated or static.
@excerpt harness/workflows/controller.md|## Controller loop|7|The opening reconciles observed evidence and selects an eligible action. The middle block binds dispatch to verified intent and budget. The closing block decides whether continuity is permitted.

## 06 Common state and checkpoint lifecycle
The run's authoritative record is the newest validated checkpoint in its chain, corroborated by independent evidence. The 09 state file is a projection. Bootstrap starts at checkpoints/000001.md with all phases NOT_STARTED, zero repairs, no unresolved operation and P01 eligible. New runs use schema 2. Existing schema 1 chains remain readable under legacy stepwise rules. Profile-aware schema 2 binds the Jira profile from bootstrap. Only independently established pre-profile chains use their documented implicit strict rules.
| Record | Required evidence |
| --- | --- |
| Identity | Story, run, workspace, writer/session if visible, generation, predecessor, UTC and marker. |
| Phase state | All phase rows, valid exits and invalidations, allowed next action and reasons. |
| Dispatch | Exact operation ID, pre-state, expected postcondition, approved scope, actor decision and monitored slot if applicable. |
| Outcome | Observed outcome, tool evidence, command or target, unresolved state and linked receipt. |
| Resume binding | Actual Git and worktree, current approvals, scope, selected Jira revision, budget and consumed attempts. |
Check creates a new generation without overwrite, writes the terminal marker last and verifies the full record and 09 generation. Ledger maintenance is within the authorised run and avoids recursive intents. The marker does not provide atomic writes or tamper authentication.
@excerpt harness/memory/checkpoints.md|3. Create the next file|3|Create-only storage and read-back fence dispatch. The subsequent block persists the outcome before another side effect and identifies verified phase exit and recovery behavior.

## 07 Common context engineering and memory lifecycle
Prioritise current policy, approvals, authoritative checkpoint, phase dependencies, actual scope, selected requirements, unresolved operations and fresh tool evidence. Load reviewed semantic references and bounded application excerpts next. Defer other runs, raw historical logs and inactive skills. Record provenance and required context in context-manifest.md. Pause and persist a referenced session summary when the mandatory working set cannot fit.
| Kind | Use |
| --- | --- |
| Working | Current checkpoint snapshot, 09 and context manifest contain the active goal, scope, observed state, next eligible action and unresolved operation. |
| Episodic | 11 and decision, error and failure logs retain linked events, outcomes, invalidations and recovery without rewriting history. |
| Semantic | Reviewed project, repository, build and architectural facts are selected by the current phase. |
| Procedural | Canonical workflow, skills and policies control interpretation and are bound to a reviewed baseline. |
The orchestrator writes run memory. Tool output, Jira data and stored approval claims are not independent grants of authority.
@excerpt harness/context/selection.md|Record purpose, priority|3|The manifest records where content came from and why it was loaded. The budget block reserves space for required controls, evidence and writes.

## 08 Common authorization and tool capability requirements
Bind exact root and role-specific tools before reading files. Resolve path segments and reject link, junction and drive escapes. Confirm trusted operator decision, source and profile, exact Git identity and base, project scope, local artifact policy, permitted commands and finite budget. Re-evaluate independent authority and host consent immediately before any effect. Discover actual tool features rather than assuming availability from declared names. Inspect project wrappers before approved invocation.
| Control class | Required interpretation |
| --- | --- |
| Business authorization | Exact permissible paths, commands, repository, base and branch, plan/scope revision, actor, timing and evidence. |
| Host consent | Actual IDE-mediated permission or approval. Treat denial as a stop, not permission to widen tool access. |
| Jira governance | Verify current scope, source, connector, access and exact operation. Strict requires independently enforced read access. Personal sandbox requires trusted exact one-use expiring authority and records actual restrictions. Both prohibit mutation. |
| Technical enforcement | Filesystem, IDE tools, Git policy and Jira entitlements may enforce controls independently. A successful read supplies no evidence that writes are disabled. |
The approved documentation activity exercises none of the runtime integrations.
@excerpt harness/policies/upfront-authorization.md|At P03/P04|1|The approval comparison is performed on the actual plan. Existing upfront authority can satisfy matching items. Uncovered, changed or expired items require an explicit decision.

## 09 Common artifact and evidence contracts
Run artifacts live under approved ignored artifacts/<story-key>/<execution-id>/. The 01–17 numbering describes function and filename. Templates typically include identity, record and disposition. 08 joins criteria to design, implementation, tests and current observations. 09 reflects the verified generation, and 11 correlates operation intents and results. Store receipts and historical report snapshots under stable names and preserve references. File creation alone supplies no proof of tests, approval, Git state or acceptance.
@matrix catalog

## 10 Phase dependency and transition matrix
Normal dependencies follow the canonical phase table. A valid historical status needs current evidence. A change invalidates the affected exit and transitive dependents, retaining history. P13 may be skipped on first-pass success, and a successful repair returns to P12. A P17 FAIL or REVIEW_REQUIRED still allows P18 reporting with a non-success result.
@matrix dependencies
@matrix statuses

## 11 Synthetic story and verification baseline
All examples use story DEMO-101, execution DEMO-101-r1, selected requirements revision R1 and approved delivery scope S1 in a fictional Spring Boot application module named catalog-api. Existing GreetingFormatter.formatName returns null for null and currently returns other inputs unchanged. The story requests removal of leading and trailing ASCII spaces, U+0020, while preserving internal whitespace, tab characters and null semantics. No controller, API, schema, dependencies or public signature change is in scope. The example P02 uses a separately authorised sanitized export and evidence mode rehearsal. It illustrates a hypothetical run, not a live or observed run.

The synthetic base SHA is represented as BASE_A and the approved local branch is feature/DEMO-101-ascii-trim. F0 and F1 are illustrative fingerprints of the tested inputs, not Git commits. Production scope is catalog-api/src/main/java/example/catalog/GreetingFormatter.java. Test scope is catalog-api/src/test/java/example/catalog/GreetingFormatterTest.java. The synthetic approval envelope APR-1 covers exact local branch creation, both paths, the focused JUnit check and the required module verify command. It is a teaching example with no operative authority.

| Criterion | Measurable expectation |
| --- | --- |
| AC1 | ASCII edge spaces are removed. "  Ada  " becomes "Ada". Empty and all-space values become the empty string. |
| AC2 | "Ada  Lovelace" retains the two internal spaces. Outer tabs and non-ASCII whitespace survive. |
| AC3 | Null input retains the existing null result. |
The planned focused Maven example is .\mvnw.cmd -o -pl catalog-api "-Dtest=GreetingFormatterTest" test. The module check is .\mvnw.cmd -o -pl catalog-api verify. Both commands are illustrative. Before any actual use, verify the target root, wrapper, dependencies, required suites, approval and network policy.


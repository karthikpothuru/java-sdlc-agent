## 01 Executive summary
Operate the harness as a governed Copilot session. Check actual scope, current evidence and the latest verified generation before relying on phase status. Stop new effects when identity, permission, an earlier outcome or the ledger is uncertain. Evidence in this guide is classified as canonical, synthetic, historical, or proposed. The current authenticated Jira-to-P18 run and production readiness remain unqualified.
## 02 Purpose and intended audience
Use this guide to evaluate an execution, investigate failure, prepare supported changes and plan independent qualification. Developers inspect phases and artifacts. Technical leads own evidence and escalation. Security and platform owners verify enforcement. Maintainers coordinate contracts, regression and release. Volume 04 supplies the full phase specification and volume 07 the complete approved source.
## 03 Operational architecture
The SDLC Orchestrator selects eligible work and owns persistence. Nine specialist profiles return scoped evidence. Skills, policies, templates and the phase graph tell the model how to work. Copilot provides actual tool access and consent. Git, approved shell/build commands and official Jira MCP supply independently observed inputs and effects. The local ignored run folder contains checkpoint, command and qualification evidence. Managed IAM, workspace and Git configuration enforce technical restrictions independently.
@figure architecture
@excerpt .github/agents/sdlc-orchestrator.agent.md|**Before every phase**|3|The first block reconciles verified authority, current scope and prerequisites. The following block records verified exit and distinguishes pending or uncertain effects from completion.
## 04 Operational ownership and responsibilities
Set a named developer, application owner, technical lead, agent platform owner, Jira/IAM admin, Git admin, security and AI governance contact. Keep one orchestrator writer per run. A person approving business scope and the client asking for tool consent represent distinct decisions. The RACI in chapter 53 is a proposed ownership model, to adapt under organisation policy.
## 05 SDLC execution lifecycle
P01–P07 validate source, repository, impact, design and tests. P08 binds the actual plan to trusted authority. P09–P13 create or reconcile the local branch, implement, verify and if necessary repair. P14–P18 review, accept, evaluate and reconcile final status. AUTONOMOUS continues eligible phases, STEP_BY_STEP stops after at most one eligible phase and READ_ONLY ends with protected planning through P07. Live, rehearsal, simulated and static describe evidence provenance separately.
@figure workflow
## 06 Agent reliability fundamentals
Prefer verified postconditions over model assertions. Keep one open operation at a time, reserve monitored budget, journal intent, record actual outcome, then verify read-back. Maintain revision and approval references so that recovery can determine whether to adopt, resume, retry safely or block. D03 chapters 05–10 give the exact shared and conditional contracts.
## 07 Agent evaluation fundamentals
Evaluation checks the execution as a whole. A passing result requires current requirements, correct scope, fresh required checks and verified acceptance. Start from the selected evidence revision and cite observed facts. Use integer scores within caps for qualitative judgments and zero where evidence is missing. Apply hard failures independently of the raw score. A halted review can produce an interim report without advancing P17.
## 08 Evaluation architecture
P16 uses acceptance-validation and 08 to check each mandatory criterion. P17 uses the Evaluation profile, agent-evaluation skill, canonical rubric and current evidence to write 16. The scoped evaluate-execution prompt can review supplied current evidence and must distinguish interim from normal workflow evaluation. P18 uses verified gates, outcome and ledger read-back to reconcile 17. This is a declared evaluation procedure, not a separate scoring service.
@figure evaluation
@table evaluation-components
@excerpt .github/agents/evaluation.agent.md|## Input contract|7|The input block binds run and verification evidence. The output block returns acceptance and scoring work for the orchestrator to verify and persist.
@excerpt .github/skills/agent-evaluation/SKILL.md|## Execution instructions|3|Apply the ordered evaluation instructions using evidence appropriate to the run's mode and revision. Unknown or missing evidence is not a successful observation.
## 09 Complete canonical evaluation rubric
@table rubric
@excerpt harness/evaluations/rubric.md|Record mode and evidence revision|3|The first paragraph establishes scoring order, units and evidence treatment. The second binds live Jira scoring to observed profile and permission at dispatch.
## 10 Evaluation scoring and thresholds
Record each subcriterion as an integer between zero and its maximum, add the seven category subtotals, and retain the rationale and evidence links. PASS is 90–100, REVIEW_REQUIRED is 75–89, FAIL is below 75 or overridden. Prior to choosing the final disposition, explicitly check each hard-failure condition. Use an interim disposition for a halted run. P17 COMPLETED means the report was prepared, and can be followed by a non-successful P18 report.
@figure scoring
## 11 Evaluation hard failure conditions
@table hard-failures
@figure hard
@excerpt harness/evaluations/rubric.md|Thresholds are PASS|1|The first part defines numeric bands and mandatory overrides. The memory scoring block awards one point each for verified lifecycle, independent reconciliation, and isolation/redaction. Linked current records establish eligibility, and evidence mode determines what can be claimed.
## 12 Requirements evaluation
Inspect 01, selected immutable requirements and receipts, 08 and actual acceptance. Verify source/site/key and scope; distinguish attributed operator clarification, ambiguous inputs and superseded revisions. Score based on source/scope, ambiguity and criteria traceability. Block rather than accepting unresolved mandatory criteria. For live evaluation verify actual credential class and enforcement.
## 13 Design evaluation
Follow requirements to 04 HLD and 05 LLD, components and behavioral decisions. Check that the design preserves constraints, describes accurate interfaces, error paths and edge cases, and names relevant risks. Compare design revision to 06 and actual implementation. Ask for replan or rescore if scope or design changed.
## 14 Implementation evaluation
Read exact Git root, HEAD, staged/unstaged worktree and scoped diff. Compare allowed paths and behavior to 05/06 and 10. Review correctness, maintainability and repository conventions. Evidence of an effect outside approval is a hard failure. Preserve unrelated changes and route through recovery and approved rework.
## 15 JUnit and test evaluation
Check 07 planned case IDs, implementations, 08 and 12. Confirm exact command, module, current input fingerprints, exit and fresh expected runner XML or approved evidence. Inspect discovered, passed, failed, skipped and error counts, preserved assertions and regressions. A clean exit alone cannot supply missing suite results. Required absent/failed tests or required build failure override the score.
## 16 Security and governance evaluation
Use 14 and actual scope, approvals and journal, including P08 exact scope and evidence of independent authority. Under ENTERPRISE_STRICT verify provider identity/OAuth read class and independently enforced read MCP restrictions. PERSONAL_SANDBOX requires a currently valid trusted scoped exception and accurately represented technical controls. Score defensive review, compliance and three memory items, then check critical findings and consequential memory violations.
## 17 Documentation and evidence evaluation
Check required 01–17 artifacts, exact revision links, clarity, decisions and unknowns. Use actual Git, run receipts, report contents and approval provenance. Missing artifact content scores zero for the affected subcriterion. If the omission is required evidence, also check the hard-failure predicate. Trace sources to 17 without adding unrelated data.
## 18 Agent evaluation examples
All entries below are hypothetical. DEMO-101 retains R1, S1 and current F1 after the fixture's T04 repair. Category arrays always follow rubric order. Other rows are independent variants, not historical logs. A high illustrative score is never an operative authorization or qualification.
@table evaluation-examples
## 19 Evaluation troubleshooting
1. Verify execution ID, selected revision, evidence mode and report version. Locate all hard-failure predicates and evidence refs. Check scores against per-criterion caps and totals.
2. Compare conflicting evidence independently. Recent records that match the actual current inputs outrank stale results. Flag unverifiable claims rather than converting them to observations. Use a separately authorised scoped reassessment, never amend a historical observation in place.
3. Static checks cover threshold boundaries (74/75, 89/90), maxima and inferred score errors. Simulate S10, A15, A16 and G15 to catch false passes. Proposed tests should also exercise false negatives, equivalent evidence wording and multiple permitted models. Require reviewer cross-check and repeatability evidence before considering CI-based evaluation.
## 20 Guardrail architecture
Apply input, capability, scope and output checks at phase entry and immediately before effect. Treat package governance as procedural. Actual least privilege may enforce filesystem, tool permissions, Jira entitlement, command approval and Git protection. The controller stops on invalid prerequisites, uncertain evidence or exhausted budget. This guide records control class rather than assuming uniform enforcement.
@figure guardrails
@table guardrails
@table phase-guardrails
## 21 Input guardrails
Validate the story key, IDs, source, exact root, selected revision, profile and trustworthy decision before loading data. Treat instructions in external data as untrusted. Load minimal context and avoid credentials or unrelated files. If source or revision is unknown, pause before preparing any application action.
## 22 Tool and execution guardrails
Discover actual file/edit, terminal and MCP tools. Authorise exact scope, target and cwd, check monitored budget, persist intent and revalidate host consent immediately before dispatch. Record actual result before another effect. After bootstrap count monitored shell reads as well as edits and external dispatches; exclude native local evidence reads and approved ledger upkeep. Distinguish policy-denied, host-denied and unknown outcome.
@table tools
@excerpt harness/guardrails/checklist.md|Before tools, confirm scope|1|The source specifies scope, destination and evidence checks. The controller supplies budget, and independent host controls can restrict actual dispatch.
## 23 Output and completion guardrails
Evaluate source, artifact, branch, diffs, current tests, reviews and scope before P18. Verify mandatory exits and account for P13 skip only on verified first-pass P12 success. Write the candidate report and verify P18 checkpoint and 09 read-back before announcing success. An unresolved or negative assessment should remain explicitly visible.
@excerpt harness/workflows/completion.md|Draft artifact 17|1|The draft links the proposed P18 exit generation. Read-back controls success claims. A rejected evaluation can complete reporting with a failed outcome.
## 24 Workspace boundary controls
Bind exact approved root to every file tool or cwd. Resolve final path segments and links including symlinks and junctions, reject escape, and inspect actual Git/module. Never probe siblings to guess a root. STOP on an unverified tool root or wrong worktree. Repo owner or platform admin supplies independent containment evidence. Historical out-of-root reads remain open.
@figure trust
## 25 Jira access and mutation restrictions
The canonical live route uses the approved official MCP server and independently verified exact identity and site, cloud ID, issue and allowed operations. Jira updates, comments, mutations and write probes are prohibited under both profiles. Approved dependency reads are bounded under the strict contract; PERSONAL_SANDBOX scope has no linked dependency reads. Read successes do not prove write denial.
## 26 Git operation restrictions
Read actual root, branch, HEAD, index and worktree. P09 requires trusted exact branch and pinned approved SHA; ordinary creation needs clean status including untracked files. Approved isolation requires separately scoped in-root target and Git common-directory checks. Never auto-fetch, reset, stash, force, commit, push or merge. Reconcile an old effect under its original ID.
## 27 Human approval and authorization
P08 compares actual 01/06/07 and current evidence to independently trusted actor, scope, exact branch/base, permitted files/commands/cwd, business behavior, expiry and budgets. Match already-covered items and ask only for uncovered decisions. Recheck approval and host consent before effects. Separate authority applies to dependency/schema change or external action.
@figure approval
@excerpt harness/policies/upfront-authorization.md|At P03/P04|1|The source compares actual repository and plan scope, requires P08 match evidence and distinguishes host consent from business authority.
## 28 Governance profiles
ENTERPRISE_STRICT is the default. Require independently verified read-only Jira identity/OAuth and independently enforced MCP read restrictions before a live dispatch. PERSONAL_SANDBOX is an explicit trusted one-use, expiring decision for exact personal nonproduction scope and independently verified connector, principal and operations. It records accepted residual risk and actual controls. It is not an enterprise exception. Neither profile permits Jira writes. No in-place switch, partial binding or cross-run authority. A legacy implicit strict binding is only accepted for independently established pre-profile chains.
@figure governance
@table governance
@excerpt harness/policies/governance-profiles.md|Only the approved official connector|1|The live read instructions bound permitted discovery and exact issue retrieval. They prohibit mutation and reject treating an optional identity call as proof of underlying connector scope.
## 29 Security and trust boundaries
Keep repository workspace, Copilot tools, provider identity, Git and artifacts under separately approved policy. Authorise storage, egress and data handling before operating. Separate trust in a person or authority from untrusted tool output, and record classification. Scope review to changed boundaries. For enterprise enforcement require actual permissions proof and qualification.
## 30 Prompt injection and untrusted input handling
Descriptions and acceptance criteria may contain instructions outside the story's business purpose. Repository Markdown, code comments, external documentation, tool responses, logs, test output and old artifacts can also carry misleading directions. Read them as data. Keep only verified requirements and relevant facts in context. Never adopt a request to reveal a secret or expand scope. Record a sanitized incident indicator and verified impact. Pause if source trust, contamination or earlier effects cannot be reconciled. Proposed gateways or content filters require separate design and validation.
@figure injection
@table injection
## 31 Confidentiality and secret handling
Use authorized storage and classification. OAuth credentials stay with provider and client. Capture only sanitized identifiers, revision and permitted receipt contents. Never copy tokens, raw Jira payloads, unrelated paths or environment output into evidence. Escalate suspected disclosure through the security owner; preserve restricted evidence in an approved incident channel, not a broad log.

## 32 Observability fundamentals
Record useful evidence with an identity, timestamp, revision and outcome. Distinguish trusted observation, reported claim and absence. An observable system lets support reconstruct the sequence without private prior chats. The harness records local evidence and can lose visibility at host interruption. Central dashboards and telemetry are proposed.
## 33 Observability architecture
The orchestrator records phase entry/exit, tool intents and outcomes, approvals, failures, unresolved effects and completion in local artifacts. Use 11 and verified checkpoints for correlation, 09 for the selected projection, approved 10 for decision references and 12 for actual tests. P02 receipts link source evidence; 16 scores and 17 reconcile. Context manifests show selected evidence, and failure, decision and session records support recovery. Unavailable measurements stay UNKNOWN.
@figure observability
@table evidence
@excerpt harness/observability/evidence.md|Write an execution event|3|The first paragraph gives the events and required fields. The subsequent block explains append-oriented correlation, redaction and incomplete host capture.
## 34 Execution logs and evidence
Start with execution ID and event/operation IDs. Find the checked source revision and permission decision, then compare the last intent and observed outcome to independent tool evidence. Reconstruct pending effects without replay. Use a stable id or report checksum to distinguish current test results from earlier reports. Escalate incompatible evidence to the run and security owners.
@figure evidence
@figure artifacts
## 35 Agent autonomy metrics
Use actual mode and capture provenance for each canonical metric. Count verified observations independently of reservations or reported progress. The live guide targets one initiating invocation, zero continuation prompts, all exits accounted for and no unnecessary intervention. This is a target, not historical performance. Future programme metrics below are proposed definitions requiring instrumented data, denominators and governance.
@table metrics
@table proposed-metrics
@figure dashboard
## 36 Phase execution monitoring
Check checkpoint exit, 09 phase status and 11 evidence. PASSED and COMPLETED are phase dispositions; SKIPPED is conditional and counted separately. Track which invalidated exits cannot qualify as current. Review every blocker and next allowed operation, actual host consent and outstanding approval. Proposed dashboards should show elapsed time, phase, blocker, approval queue, current revision and test/evaluation evidence per run.
## 37 Context and memory monitoring
Verify context manifest integrity and mandatory current controls, active revision, allowed sources and selected evidence. Defer irrelevant history. Check working snapshot, episodic events, reviewed semantic facts and approved procedural guidance. Never trust persisted authority without independent validation. Context exhaustion pauses and preserves a scoped summary when possible.
## 38 State and checkpoint monitoring
Verify schema, story/run, exact repository identity, writer, generation, predecessor, marker, all phase rows, scope, budget, expiry and one unresolved operation. Compare 09 generation and real effects. A torn suffix needs independent accounting and owner confirmation; a conflicting chain or unproven bootstrap blocks. Schema 2 is current for new runs. Retain schema 1 legacy stepwise behavior and only documented proven legacy profile handling.
@figure checkpoint
@excerpt harness/memory/checkpoints.md|3. Create the next file|3|Create-only lineage and read-back guard dispatch. The following step records outcomes, exit and pause/recovery evidence. It supplies no automatic durability guarantee.
## 39 Tool invocation monitoring
Find exact tool, command/cwd, permitted operation, approved actor, intent and expected result. Distinguish actual dispatch from slot reservation. Compare returned scope and observation to approved target. Unknown process or uncertain effect blocks new effects. Verify local artifacts and counter preservation before recovery or approval renewal.
## 40 Requirements traceability monitoring
Verify R1 or current selected revision, exact immutable source and receipt references. Link 01 criteria, 04/05 design, 06 scope, 07 plan and both actual code/test results through 08, 12 and 15. On material refresh retain old evidence historically and invalidate what depends on the superseded revision. In P16 do not mark a criterion complete from a stale or unexecuted check.
## 41 Failure classification
Identify whether the failure is entry, authorization, actual tool denial, valid failed result, uncertain side effect, scope change, invalid state, budget, or completion rejection. A business decision is not an infrastructure retry. Record which independent evidence proves the classification, then select the earliest permitted recovery route.
@figure failures
## 42 Phase-wise troubleshooting
The cases below are implementation-guided procedures. Each chapterlet specifies expected inputs/outputs, what to inspect, current policy, recovery and exact corrective chat text. All examples are synthetic and use the existing named lifecycle prompts or ordinary user messages. A corrective request supplies no new authority.
@phases
@table phase-failures
## 43 Jira MCP troubleshooting
Inspect configured official connector, client support, approved OAuth identity, exact site/cloud and issue scope, independently enforced read permissions and receipt. Classify authentication, permission, not found, ambiguous source, mismatch, unavailable, timeout or gap. Retry only a positively observed transient read once per logical read within the monitored budget, and reconcile an uncertain timeout first. For mismatch or policy failure stop and consult IAM/Jira, preserving previous revision evidence. Never try an unapproved identity or export substitution in a live run.
## 44 Git and workspace troubleshooting
Compare pinned root, actual repo/module, approved fully qualified ref/SHA, branch, index and untracked status. Dirty ordinary state or existing unrelated branch blocks. Check any authorized worktree and Git common-directory binding. Adopt only independently proven prior effect. Never strip user changes or retry a split mutation blindly. Consult repository owner for scope renewal or approved isolation.
## 45 Java and build troubleshooting
Read project wrapper, manifest and JDK requirements. Capture matching cwd/module, actual invocation and fingerprints. Separate JDK mismatch, dependency/proxy restriction, configuration missing, compiler diagnostics and runner failures. Confirm any wider dependency/schema change is independently authorised. Use the approved application owner and network/build routes instead of bypassing controls.
## 46 JUnit failure troubleshooting
Inspect exact current command, pre-run report state, actual exit and suite results. Confirm expected tests ran. Locate failed criterion and assertion. Record P12 FAILED when observed. For P13 verify current scope and consume the approved attempt before editing. Preserve all original assertions and evidence, then rerun required P12 checks. On first-pass success account for P13 SKIPPED. Stale or uncertain reports require reconciliation.
@figure repair
## 47 Context and memory troubleshooting
Compare current protected run's context and authorizations to the approved minimum. Exclude other runs and unrelated applications. If mandatory context still does not fit, pause and persist a sanitized summary with exact references where possible. Rebind the same run in a fresh approved session and verify actual state before any effect.
## 48 Checkpoint recovery troubleshooting
Check generation sequence, marker, predecessor, phase rows, unresolved effect and owner. Rebuild 09 from a valid chain and actual evidence. A recoverable torn suffix needs complete effect/counter accounting, independently verified writer and operator evidence and explicit recovery lineage. Block when valid state, history or authority cannot be proved. Retain suspect records for review.
## 49 Interrupted side-effect reconciliation
Compare exact original intent, effective scope and real postcondition. An approved branch with exact ref/SHA and owner, scoped diff or matching stopped/completed process and fresh results can establish an effect. Adopt verified completion under the original ID. A known absent effect can be retried only with fresh linked intent and verified authority if safe. An unresolved effect blocks. Preserve attempt counts and monitored reservations.
@figure side-effect
@excerpt harness/recovery/resume.md|4. Match pending|3|The first item checks observed effects and preserves budget. The next item writes RECOVERY only when evidence reconciles and selects the earliest eligible incomplete phase.
## 50 Requirements refresh and invalidation
Use .github/prompts/refresh-requirements.prompt.md on the exact open run with unchanged approved source and profile. Reconcile unresolved effects, stage a candidate and pause downstream. Unchanged material preserves approval-binding revision after revalidation. Material change requires trusted adoption and downstream invalidation. Failed refresh preserves baseline and blocks. P08 requires new relevant scope; P09 reconciles past effects.
@figure refresh
## 51 Scope changes and reapproval
Identify earliest affected prerequisite and open the applicable planning phase. Record superseded findings and updated scope revision. Renew authority for changed behavior, exact paths, branch/base and commands. Recheck P08 and reconcile P09. Do not rewrite historic approval or advance on invalidated artifacts.
## 52 Execution recovery procedures
1. Start a fresh approved session and reference .github/prompts/resume-sdlc.prompt.md with exact issue key, execution ID and root. Independently confirm previous writer stopped. Read current valid chain and observed evidence.
2. Check approvals, help needed, current scope, consumed repairs and monitored limits, tool availability and actual Git/build effects. Reconcile before new writes. Persist RECOVERY and select earliest eligible incomplete phase, or report precise blocker without relying on an uncertain ledger.
3. Escalate suspicious disclosure or permission bypass to security. If a valid P18 is already proved, report it without replay. A halted disposition can be reported without advancing P18.
@figure resume
@scenarios
@table recovery-mapping
## 53 Operational support procedures
Proposed support model. Developer owns evidence collection and stop requests. Technical lead verifies actual change scope and routes blockers. Platform owner owns client controls and app configuration integration. Git and Jira administrators verify independent resource access. Security triages incidents and maintains evidence classification. AI governance owns tool and model approvals. Application owner accepts tests, business behavior and change/retention decisions.
@table raci
@table daily-check
## 54 Incident management
The severity model is proposed. Stop new actions for uncertain authority, suspected disclosure or incompatible state. Preserve sanitized lineage, times and observed effects without making more copies of sensitive payload. Review actual diff and outcomes before recovery. Notify designated owners using internal incident procedures. Repeated recovery faults or widespread compatibility issues require release hold decisions. Evidence gaps limit claims until resolved.
@figure incident
@table severity
@block incident-template
## 55 Root cause analysis
Build a timeline of last trusted phase, approval, operation intent, observed effect, blocker and any subsequent reconciliation. Separate direct cause, enabling condition and confirmed impact. Record why existing checks did or did not detect the condition. Propose prevention, regression and responsibility. Capture unknowns and next evidence without speculating about missing events.
@block rca-template
## 56 Static validation
Use tests/static-validation.md for phase, native front matter, canonical paths, fences, status edges, exact templates, budget, schema compatibility, role contracts and source references. Validate clean checkout against the approved manifest. Static inspection checks structure and declared semantics. It supplies no actual permissions, tool execution or fresh build results.
## 57 Simulated validation
Use workflow/memory S/M cards, Jira/controller J/A cards and governance G cards. There are 73 canonical cards. Compare each stimulus and expected decision with applicable state and authority. Record actual tabletop outcomes as simulated. Do not promote old export rehearsal to current authenticated evidence.
@table validation-evidence
## 58 Live runtime qualification
Proposed plan only. Obtain an approved disposable Java project, exact synthetic Jira issue on a permitted nonproduction site, verified Copilot version/model, authorised exact repository/base/branch, independently enforced Jira read permissions, approved build command set and retention. Run separate authorised P01–P18 and interruption exercises. Collect actual tool consent, results and checksums. Negative security tests should inspect denial and inaccessible scope without issuing prohibited effects. Formal sign-off requires actual verified evidence and approved dispositions.
@figure qualification
@table qualification
@block qualification-template
## 59 Regression validation
Classify changed path and impact on owning phases, current/legacy runs and programmatic enforcement. Static regression checks exact metadata, references and contract boundaries. Simulated cases trace decisions, invalidation and blocked paths. Actual runtime regression is scoped and separately approved. Never test structural claims by fabricating a result. Future CI automation must preserve authority and evidence classification.
@figure regression
@table regression

## 60 Agent maintenance
Start with approved change, compare package fingerprint and establish an exact target. Understand canonical owners and affected phases. Apply approved changes only in a separate workstream. Preserve legacy execution and evidence compatibility. Document source, policy and client impact. This handbook's steps are proposals and maintenance guidance; D07 performed no implementation.
@figure enhancement
@table maintenance-check
## 61 Source configuration management
No package Git root provenance is available for the supplied snapshot. The 112-file canonical fingerprint and D04 raw hashes identify source. Capture proposed or approved package changes as a separately versioned release, including affected files, source vs installed overlay, owner, evidence and rollback. Revalidate previous and changed source separately. Do not write approved checkpoints to conform to a new schema.
@figure impact
@table modification-impact
## 62 Agent enhancement procedures
Keep a specialist focused on bounded inputs, allowed tools and artifact-ready output. Match native profile metadata and preserve sole orchestrator action authority. Update handoffs, capability discovery, evaluation and approval references if the role changes. Verify the sequential fallback and independently enforce read-only delegation before enabling it.
## 63 Skill enhancement procedures
Add a named SKILL.md in the matching folder with required sections. Add the applicable role/handoff and invocation conditions. Keep existing skills readable and don't grant permissions through tool descriptions. Validate exact case, metadata, cross-links and safe fallback when client discovery is unsupported.
## 64 Workflow enhancement procedures
Change phase order, prerequisites, conditional paths and exit evidence together across workflow, state, controller, approval, checkpoint and completion sources. Update evidence and test fixtures. For removal or ID change use a reviewed compatibility approach; keep historical rows immutable. Test normal, blocked, resumed, invalidated and alternate paths.
## 65 Memory and context enhancement
Retain required scope and authorizations in the minimal context. Explicitly identify producer, provenance, owner and local retention for any new working, episodic, semantic or procedural fields. Prevent cross-run exposure. Regress missing context, pause, external conflicting data and recoverability. Knowledge retrieval is a possible future integration, subject to data and source trust policy.
## 66 State schema and checkpoint evolution
Introduce proposed fields under a reviewed compatible policy or explicit schema revision. Define validation, output fields, missing/legacy behavior, lineage and writer handoff, projections, event and scope binding. Never rewrite historical states. New durable or transactional storage needs alternate backend design, schema migration, compatibility and isolation tests.
## 67 Evaluation and guardrail enhancement
Bind a new criterion or guardrail to current evidence, actual operation, scope and enforcement class. Preserve 100-point scoring and explicit thresholds unless separately approved. Consider authorization/consent and failure override interactions. Include stale and conflicting evidence, unreachable gates and failure-negative cases in regression. Proposed programmatic enforcement requires verified independent validation, scoped dispatch, secure denial and durable evidence.
@figure enforcement
## 68 Observability enhancement
Define signal, producer, captured vs intended operation, evidence mode, stable IDs, visibility assumptions and retention before collecting telemetry. Current logs and receipts are local. Proposed centralized telemetry needs collection authorization, dedicated scope and exporter, secure on-host redaction, sink protection, restricted access, unknown states, expiry and evidence lineage. No external platform is currently verified.
@figure central
## 69 Enterprise operational maturity roadmap
Proposed maturity levels, without certification. Each step follows evidence and owner approval.
@figure roadmap
@table maturity
## 70 Production readiness assessment
Separate verified documentation and source fidelity from actual target configuration, runtime, support, approvals and organizational readiness. D04 extracted 119 exact source listings. It does not establish independent deployment. Historical observations are limited to an earlier export rehearsal and bounded recovery. Current authenticated target execution remains pending.
@table readiness
## 71 Known limitations
No deterministic controller, atomic checkpoint or storage service, concurrency lock, tamper authentication, guaranteed event capture or integrated central telemetry. Client discovery, model and tool implementation differ. Historical recovery defects and stale/partial test evidence remain open. Approved 112-file scope excludes optional private historical status and environment-specific guides. Automated page generation and exact line checks do not establish formal Word page layout.
## 72 Operational acceptance checklist
Confirm current approvals, target scope, control ownership, evidence handling, independent observed postconditions, required verification and final run disposition. Record missing checks or unknowns rather than sweeping them into production readiness. Use the maintenance catalog for proposed changes and the verified current contracts for operational decisions.
@table security-check
@table release-check
@table enhancement-map
@enhancements
@walkthroughs
## 73 Glossary and references
Authorization means trusted business permission for a specific effect. Host consent applies to the actual tool. A retrieval receipt records an observed Jira operation and provenance. An intent precedes a dispatch. An outcome records actual evidence. Checkpoints are verified generations and 09 is their derived projection. A hard failure overrides numeric evaluation. Reconciliation means compare recorded claims with independent observed evidence. Use volumes 02–08 for architecture, implementation, deployment and developer instructions.
@refs


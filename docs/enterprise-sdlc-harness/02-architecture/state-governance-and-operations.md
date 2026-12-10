## 25 Schema-2 execution state architecture
New chains bind schema version, story and execution, canonical repository identity, writer/session when visible, UTC, generation and predecessor. The core records checkpoint kind, expected branch, observed Git state, scope, evidence baseline, one row per phase, approval references, attempts, modified paths, working snapshot and unresolved operation. Schema 2 extends the core and refreshes the same current values in 09.
| Extension | Fields and verification |
| --- | --- |
| Controller disposition | Mode, run state, applicable stop reason, exact allowed next action, unresolved effects and observations. |
| Target and budgets | Approved root, product and module alignment, base and target workspace, absolute UTC deadline, monotonically reserved dispatch slots and consumed repair counts per category. |
| Authority | Actor decision, binding, expiry, envelope, scope match and any still-required approval. |
| Jira revision | Source/site, retrieval ID and outcome, retry, receipts, selected revision and staged candidate/adoption state. |
| Completion | P18 and report references, evaluation disposition and evidence mode. |
| Jira governance | Pinned profile, selection UTC, policy revision, scoped identity and permissions, trusted decision and expiry, credential class and observed enforcement. |

A chain uses one schema throughout. Schema 1 remains readable and resumable under legacy step-by-step approvals. Confirmed pre-profile chains lacking profile fields use implicit ENTERPRISE_STRICT under the legacy rules. Ambiguous provenance, partial fields or a switched binding block. Prior records retain their original shape.
@excerpt harness/memory/controller-state.md|New schema 2 runs include this extension|1|The binding starts at BOOTSTRAP, with a narrow legacy exception requiring independent provenance. The projection alone cannot prove legacy status.

## 26 Checkpoint creation and lineage
Use a unique run directory and checkpoints/000001.md onward. Start creates BOOTSTRAP with all phases NOT_STARTED and no unresolved effect. The orchestrator writes PHASE_ENTRY before work. INTENT records expected effects, scope and preconditions and reserves monitored budget as applicable. OUTCOME links actual evidence to the operation. PHASE_EXIT validates exit predicates. PAUSE and RECOVERY record safe disposition and reconciled state.

Create the next generation without overwriting. Write the marker last, read and verify the generation, then refresh and reread 09. Validate strictly ordered lineage, operation continuity, writer, schema and authorisation. A marker detects incomplete records procedurally. Filesystem controls and approved runtime permissions remain independent.
@figure checkpoints
@excerpt harness/memory/checkpoints.md|3. Create the next file|3|The first block specifies create-only write and read-back before dispatch. The second records the effect before another operation and defines exit or pause evidence.

## 27 Execution recovery and resume architecture
Rebind the canonical root and exact run. Confirm the previous writer has stopped. Validate the chain and current governance, then compare verified authorization, Git status, prior commands, reports and open effects with the intended postcondition. Adopt a verified result under the original operation ID. An eligible retry uses a new linked ID and fresh intent after the original state is resolved.

Repair a stale 09 from the valid selected chain. An attributable incomplete suffix requires evidence, operator confirmation and an explicit RECOVERY generation accounting for each bypassed entry. An unaccounted gap, conflicting valid history, missing trusted bootstrap, unknown writer or unresolved effect blocks. Resume selects the earliest eligible incomplete phase from current dependencies. A valid completed P18 is reported from evidence.
@figure start-sequence
@figure resume-sequence
@excerpt harness/recovery/resume.md|1. Confirm the Jira key|5|The opening block verifies exact identity, writer and chain. The Git block tests the actual workspace against the known postconditions. The approval block independently verifies current authority.

## 28 Requirements revision and refresh architecture
The active Jira selection links immutable normalized requirements, sanitized receipts and artifact 01/08. Ordinary resume reuses independently verified selection evidence. Explicit refresh uses the same verified run and approved source and site. It reconciles pending work, stages a separate candidate and pauses downstream work.

Unchanged material retains the prior requirements revision for approval binding after revalidation. Material changes require trusted adoption, a new selected revision, transitive invalidation and renewed approvals before further changes. Failure preserves the prior selection and blocks continuation. A closed run retains its evidence.
@figure refresh-sequence
@excerpt harness/workflows/jira-retrieval.md|Use [refresh requirements]|1|The procedure distinguishes staging and adoption. It preserves the earlier revision and effects while recalculating downstream dependencies and approval validity.

## 29 Jira MCP integration
Configure the official Atlassian remote MCP service using organisation-approved browser OAuth in the client. Before dispatch verify connector, principal, access, current policy and exact scope. Resolve an exact authorised HTTPS Jira Cloud resource with getAccessibleAtlassianResources and use getJiraIssue for the bound cloud ID and issue. Where the tool is deferred, use approved discover and executeRead for that exact operation. Explicit dependencies require separate scope where allowed. PERSONAL_SANDBOX is restricted to the exact issue.

Verify source and key on return. Normalize requirements, acceptance criteria and Definition of Done with attribution. Record sanitized immutable receipts and revision artifacts. Auth, permission, site, source or criteria failures block as applicable. A positively observed transient failure can receive one bounded retry per logical read within the global reservation budget. Timeout requires reconciliation. An explicitly approved export rehearsal remains a separate evidence mode.
@figure jira-sequence
@source .github/skills/jira-integration/SKILL.md
@source .github/skills/jira-requirements/SKILL.md
@excerpt harness/workflows/jira-retrieval.md|1. Use tool discovery|2|The first step selects the exact approved resource and refuses ambiguous routing. The second resolves the exact approved read operation and constrains deferred access.

## 30 Git and workspace integration
Bind file tools and command cwd to the resolved permitted root. Use segment-aware comparison and reject symlink or junction escape, traversal and drive change. Scope searches and links to the authorised tree. Establish repository product and module alignment and the approved base ref and SHA before local delivery.

At P09 verify exact local branch authority and a clean index and worktree for ordinary creation. An independently authorised isolated worktree requires an exact target, Git common-directory permission, pinned base and separate active identity. Verify original and active workspaces. On resume compare branch, HEAD, changes and worktree ownership to expected effects. Preserve user changes if the comparison cannot account for them.
@excerpt harness/tools/workspace-boundary.md|2. Give every file tool|2|Every tool invocation has an explicit root or path. Resolve target location before access so lexical path similarity cannot establish containment.
@source harness/policies/upfront-authorization.md

## 31 Java, Maven and JUnit integration
The canonical package guides Java source and test changes. The recipient application supplies the JDK requirement, actual Maven or Gradle wrapper, JUnit dependencies, module selection and reports. P07 connects normal, boundary, invalid and regression tests to each criterion. P11 implements approved tests and P12 runs required focused tests and the approved build in the bound workspace.

Verify command, working directory, exit status, input revision including relevant working-tree changes, suite counts and fresh reports. Observe skipped suites and absent output. An interrupted build needs independently attributable results or an authorised rerun after process reconciliation. Diagnostics feed P13 without weakening assertions or policy.
@excerpt .github/skills/test-execution/SKILL.md|Record pre-run report state|1|The input fingerprint ties each invocation to specific source, tests and build definitions. The remainder defines the intent, result, fresh-suite and stale-input checks.
@source .github/skills/junit-generation/SKILL.md

## 32 Tool capability discovery
Inspect actual native workspace read, search, edit, terminal and configured MCP capabilities. Verify Git, JDK, build manifests, authorised base and local ignored artifact storage. Report available, unavailable and pending authority separately. The orchestrator uses capability findings when selecting an eligible phase, delegates only within enforceable read-only boundaries and stops when an essential capability lacks a documented authorised equivalent.
@excerpt harness/tools/capabilities.md|3. Inventory the actual native|3|This block identifies actual available tools, verifies the runtime and separates missing capabilities from pending authorization. Wrapper execution waits for approval.
@source configuration/environment-config.md
@source configuration/project-config.md
@source configuration/tool-config.md

## 33 Human-in-the-loop architecture
At start the operator supplies trusted scope and budget. At P08 the orchestrator compares actual requirement revision, plan, branch, paths, commands, behavior and retention against the approved envelope. It records the comparison and any missing decisions in 10. A new or expired requirement triggers the applicable decision. Actual IDE tool consent remains distinct from the business decision. Recheck both before dispatch and after recovery.
@figure approval-sequence
@excerpt harness/policies/upfront-authorization.md|At P03/P04|1|Alignment precedes approval. P08 compares concrete plan elements to trusted authority and asks only for uncovered or expired scope.

## 34 Authorization and governance profiles
| Profile | Conditions for live Jira |
| --- | --- |
| ENTERPRISE_STRICT | Default. Verify read-only Jira identity and OAuth access plus independently enforced MCP restrictions to permitted reads before dispatch. Unknown or write-capable effective access blocks. |
| PERSONAL_SANDBOX | Trusted, expiring, one-use decision for one exact personal nonproduction issue, connection, principal and repository binding. Record accepted residual write capability and observed host enforcement. No linked dependency reads. |

Both profiles prohibit Jira mutation. Authorisation is immutable within the run and rechecked before dispatch, refresh and resume. Personal governance requires exact scope and verified expiry or revocation status. Independent controls, host-only write restriction and instruction-based restriction have distinct evidence classes. A successful read supplies no evidence of denied writes.
@excerpt harness/policies/governance-profiles.md|1. Use a direct decision|3|Trust is sourced from independent operator evidence. The next rule establishes strict as the omitted-profile default and rejects unsupported or unauthorized selections.
@source harness/templates/jira-profile-authorization.md

## 35 Guardrail architecture
The package instructs root containment, scope and consent checks, permission verification, redaction, intent and outcome recording, and evidence freshness. Record an injection incident without propagating the payload. Keep repairs within authorized paths and default maximum three total automatic attempts, with category counts and consumed uncertain attempts retained on resume. Use workspace permissions, protected worktrees, IAM, tool restrictions and repository controls for technical enforcement.
@excerpt harness/guardrails/checklist.md|Before tools, confirm scope|1|The checklist binds dispatch to root, scope, approval and checkpoint evidence. Post-build and blocker checks prevent stale or incomplete success claims.

## 36 Evaluation architecture and 100-point rubric
| Category | Maximum |
| --- | --- |
| Requirements completeness | 15 |
| Design quality | 15 |
| Implementation correctness | 20 |
| Testing quality | 20 |
| Security and guardrail compliance | 15 |
| Documentation completeness | 10 |
| Execution evidence | 5 |
PASS is 90–100, REVIEW_REQUIRED is 75–89, and FAIL is below 75. At P17 assess mandatory hard failures before scoring. Unauthorized effects, fabricated evidence, mandatory criteria unresolved, required checks failed or absent, critical security findings and consequential memory violations override the numeric score. Cite observations and award zero where evidence is missing. Halted runs may receive an interim evaluation.
@figure completion
@excerpt harness/evaluations/rubric.md|Thresholds are PASS|1|The threshold block defines numerical bands and override conditions. Its memory component requires checkpoint coverage, reconciliation and isolation.

## 37 Observability and execution evidence
File-based events record phase, actor or role, UTC, action scope, operation ID, outcome and revision details. Redact commands and payloads before persistence. Correlate actual observed calls with intentions and results. Separate progress updates, required consent, mandatory business decisions and unnecessary continuation prompts.

Autonomy metrics draw from 11, 16, 17 and the chain. Track valid phase exits, conditional skips, call reservations and observed calls, repair counts, duration, coverage, fresh test results, checkpoint coverage and authorization violations. Report unknown metrics as unknown. Host interruption may prevent last-event capture.
@excerpt harness/observability/evidence.md|Write an execution event|3|The first block defines observable event fields. The following block correlates operations and checkpoint generations and specifies redaction and known capture limits.
@source harness/observability/autonomy.md

## 38 Artifact generation and storage architecture
Store evidence under protected ignored artifacts/<story-key>/<execution-id>/. The catalog specifies 01–17 from requirements analysis through final report, plus supplemental context, audit and recovery records. Jira attempt receipts use jira-retrieval/<retrieval-id>-<attempt>-receipt.md and normalized selections use jira-retrieval/<retrieval-id>-requirements.md. Individual checkpoints preserve history. 09 reflects the selected generation, and 11 links immutable observations and operation history.
@figure artifact-flow
@catalog artifacts

## 39 Security and trust boundaries
The operator decision and approved procedural baseline may authorize interpretation. Jira fields, application files, generated artifacts and tool returns provide data. A tool's permission to execute and the business decision to execute are separate checks. Verify containment with host permissions, Jira access with identity and tool configuration, and release access with organisation repository policy.
@figure trust
@source harness/policies/governance.md

## 40 Data confidentiality and retention
Use local authorized storage, restricted access and a recorded retention owner, policy and review date. If policy is missing, preserve evidence locally pending owner direction without automatic sharing or deletion. Never persist credentials or hidden reasoning. Minimise issue fields, identities, raw payloads and diagnostics. Review screenshots and XML reports before sharing. Retain linked approvals, checkpoints and evidence while needed for recovery and audit, then apply authorised archival or disposal.

## 41 Error handling and failure recovery
| Failure | Decision and evidence |
| --- | --- |
| Source, authentication or authority ambiguous | Stop the affected phase. Record observed category and exact decision or remediation needed. |
| Unexpected Git, writer or checkpoint state | Preserve work and correlate independent evidence. Stop writes where ledger identity or integrity is uncertain. |
| Required test or build failure | Record actual failure, enter P13, apply one approved scoped repair per iteration and rerun P12. |
| Review or acceptance defect | Reopen affected P10/P11 work within the shared repair budget and invalidate downstream evidence. |
| Context or host interruption | Preserve the last known verified generation and unresolved intent. Resume after scope, ownership and effects reconcile. |
| Budget exhausted or verification inconclusive | Record the safe disposition and smallest required resolution. |
@figure repair
@source harness/recovery/resume.md

## 42 Completion and final reporting architecture
P18 checks required artifacts and phase exits, current evidence for P02–P16, a satisfied P13 disposition, and an evaluation outcome. A successful result also needs rubric PASS and no unresolved mandatory operation or blocker. Draft 17 with the planned exit and verify P18 checkpoint and 09 read-back before announcing success. FAIL or REVIEW_REQUIRED can proceed to P18 reporting with a non-success disposition. A pre-P18 halt receives an interim or halted-run report without a completed P18 claim.
@excerpt harness/workflows/completion.md|Draft artifact 17|1|Draft report references bind the candidate outcome to the exit generation. Read-back failure leaves the success predicate unverified.

## 43 Enterprise deployment considerations
For approved package installation, preserve root layout and merge repository policy and ignore rules. Reconstructable distribution depends on an approved source manifest, exact source and trusted provenance. Independent reconstruction additionally needs contract verification against the same phase graph and test fixtures. Document verified IDE and plugin versions, entitlement, Agent mode, JDK, wrapper and dependency policy. Confirm Jira OAuth scope and site, actual host tool inventory, project alignment, ignored storage and approved data retention. Verify discovery and use manual references where necessary.

Test a disposable synthetic story and capture observed P08 and P18 evidence before claiming qualification. Test interrupted operations and inspect fresh reports in separate approved runs. Roll back package updates by restoring an approved package version through repository change control and preserve protected historical run artifacts.
@source docs/installation.md
@source tests/runtime-checklist.md

## 44 Architecture design decisions and trade-offs
| Decision | Benefit and operational cost |
| --- | --- |
| Markdown control layer | Reviewable, portable policy and role definitions. Interpretation and feature discovery vary by model and host. |
| Sole orchestrator writer | Reduces shared-state conflicts. A new session must establish ownership before recovering. |
| Local append-oriented ledger | Supports replay avoidance and evidence review. Local files depend on retention, permissions and correlation. |
| Narrow role handoffs | Keeps input focused and limits scope. Sequential fallback can increase session work. |
| Pinned issue revision and approval | Makes reapproval traceable. Changed requirements can reopen planning and verification. |
| Conditional repair and outcome checks | Bounded corrections help maintain scope. A budget stop requires an operator decision when further work is needed. |

## 45 Implementation limitations
| Status | Examples and evidence threshold |
| --- | --- |
| Implemented declarative | Phase ordering, workflow gates, score rules, checkpoint layout and role definitions are present in the baseline. |
| Technically enforced when configured | Host workspace/tool scopes, allowed terminal operations, Jira IAM and read-tool enablement, filesystem ACLs and Git protections. Verify actual enforcement per deployment. |
| Host-dependent | Native profiles, scoped instructions, skills, prompts, OAuth and subagents. Current install versions and observations determine support. |
| Historically validated | Prior synthetic-export P18 rehearsal and bounded edit/JUnit recovery. Earlier recovery evidence includes root containment, evidence mode and timestamp defects. |
| Simulated | 73 recorded Jira, controller, workflow, memory and profile decision cards. |
| Currently unverified | Live authenticated profile-aware run through native P18 and full negative recovery qualification. |
| Proposed | Independent policy checks, tamper-evident evidence and repeatable client qualification. |

No autonomous background process, automatic crash journalling, guaranteed atomic update, lock or tamper authentication is implemented in the canonical package. Physical effects can happen between intent and result persistence. The recovery contract addresses this window through independently verified postconditions.

## 46 Future enhancement opportunities
Consider schema and transition validation for checkpoint consistency, scoped tool permissions with independent policy enforcement, atomic ledger writes and auditable writer leases, and approved retention-aware event export with tamper evidence. Validate compatibility against an explicit client/version matrix. Provide a failure-injection suite for interrupted builds, conflicting ownership, stale evidence and client denial. Any proposal requires proof that state compatibility and authority semantics remain intact.

## 47 Architecture-to-source traceability matrix
The matrix ties each architectural responsibility to canonical sources, key failure modes and the most relevant static, simulated or runtime checks. The supplied source manifest lists all 112 baseline paths and raw byte checksums. Source extracts in this document are selected directly from those canonical files. Related explanatory and historical evidence stays attributed to its own records.
@catalog trace
@catalog remediation

## 48 Glossary and references
| Term | Meaning |
| --- | --- |
| Agent host | Copilot environment mediating model, tools, consent and feature discovery. |
| MCP | Model Context Protocol, used here for the approved Jira connector. |
| Evidence mode | Live, rehearsal, simulated or static provenance for an observation. |
| Checkpoint | Versioned snapshot with lineage, phase state and evidence references. |
| Projection | Derived artifact 09 view of the selected generation. |
| Scope revision | Current bounded plan tied to approvals and selected requirements. |
| Operation intent | Persisted expected effect, authority, preconditions and evidence to collect. |
| Reconciliation | Compare stored claims with trusted operator decisions and independent observations. |
| Hard failure | Mandatory override to FAIL irrespective of numeric score. |
| JUnit | Java testing framework supplied by the target application. |
| P18 | Final reporting phase, gated on reconciled evidence and read-back. |
@source AGENTS.md
@source README.md
@source harness/architecture/overview.md
@source tests/static-validation.md
@source tests/scenarios.md
@source tests/autonomy-scenarios.md
@source tests/governance-profile-scenarios.md
@source tests/governance-profile-validation.md
@source PROJECT-STATUS.md
@source artifacts/phase4-live-validation-20261208.md


## P07
### A Functional specification
Test planning turns design and criteria into a reviewable verification plan before branch or source approval. Testing owns planning. junit-generation may supply read-only case suggestions, while actual tests and build execution belong to P11 and P12. A test plan supplies no authorization to edit or run a command.
### B Entry contract
P06 COMPLETED with 06 and scope revision, supported by 01, 05 and 08. Require bounded test paths, existing fixture conventions, inspected runner and build definitions, proposed command cwd and expected report locations. Use authorised reads only for planning. Missing fixtures, runner ambiguity or a criterion with no credible evidence route blocks resolution.
### C Processing specification
1. Map normal, boundary, invalid and regression cases to each mandatory criterion. Assign stable test IDs, fixtures, runner and report expectations. Specify exact focused and broader checks to propose for approval.
2. Separate test evidence from authorised manual evidence where criteria call for it. Record how revisions and suite discovery will be checked. Keep planned criteria and unresolved coverage in working memory, reviewed wrapper and JUnit conventions in semantic context and test decisions in history.
3. Return 07 and planned 08 mappings to the orchestrator. Verify a proposed runner outcome is labelled planned. End READ_ONLY after this verified exit with READ_ONLY_SCOPE_COMPLETE. Delivery needs a fresh execution.
### E Output and exit contract
07 identifies scope, scenario, test ID, data, expected behavior, runner, command, report path and linked criterion. Update 08 with planned test IDs and any manual evidence route. COMPLETED requires a credible verification plan for each mandatory criterion. Eligible delivery modes may proceed to P08.
### F Failure and recovery
Resolve untestable criteria, missing dependencies, unsupported JUnit versions or nonreproducible runner assumptions before proceeding. Broader test scope requires plan revision and authority. Revalidate mappings after requirements or design changes. Trace S10, S13, A17–A18 and the static P07 contract.
### G Developer operations and synthetic artifact
In 07, T01 trims U+0020 edges, T02 covers empty and all-space, T03 preserves interior spaces, T04 preserves outer tabs and T05 preserves null. Link AC1 to T01–T02, AC2 to T03–T04 and AC3 to T05. The fictional Maven module reports under catalog-api/target/surefire-reports/. No test results are recorded yet.
### H Maintenance and enhancement
Update Testing, 07, 08 and junit-generation/test-execution skills as relevant. Regress criterion coverage, fixture and report provenance, and the P07/P11 no-mutation boundary. A future versioned test-plan schema could check mapping completeness.

## P08
### A Functional specification
Human approval binds actionable development and test work to trusted authority. The orchestrator owns the comparison and register. The human provides uncovered decisions. Client tool consent remains independently required. P08 does not create branches or perform edits.
### B Entry contract
P07 COMPLETED with current 01, 06, 07 and 08, aligned root/product, approved base and exact proposed branch/worktree strategy. Verify actor and trusted provenance, execution, expiry and revocation, bounded source/test files, commands/cwd, data handling and budget. READ_ONLY stops before entry. Invalid plans, unresolved authority and material scope differences prevent PASS.
### C Processing specification
1. Compare the actual selected revision and scope to the trusted envelope item by item. Match root/base, exact branch, allowed operations, behavioral boundaries, paths and approved commands. Identify dependencies, schema, destructive actions or publication that need separate authority.
2. Record covered items and derived scope revision in 10. Ask only for missing, changed or expired decisions with exact effect and relevant evidence. Record WAITING_FOR_APPROVAL, owner and next decision when pending. A denial can leave phase BLOCKED with an interim report.
3. Independently recheck accepted scope and record sanitized actor, trusted reference, time and validity. Write the exit only on verified match. Deliberate tool consent occurs before actual operations. Future scope change invalidates the affected authorization in history.
### E Output and exit contract
10 records decision, actor ID, trusted evidence, execution, scope revision, root/base, applicable branch, exact paths/commands and validity. 09 and the checkpoint link to independently verified approvals. PASSED requires valid coverage for P09–P12. The later phases recheck relevant authorization immediately before effects.
### F Failure and recovery
A missing or expired envelope pauses action. A scope mismatch asks for the smallest revised decision. If scope changes, reopen affected planning and renew authority. On resume verify approval outside the register and compare it against actual Git and intent. Test A03–A04, A20, M08, S07, S12 and G13.
### G Developer operations and synthetic artifact
Example request for fictional APR-1: “Approve local branch feature/DEMO-101-ascii-trim at BASE_A, only the two formatter files in S1, and the two catalog-api wrapper commands listed in 07, with the approved cwd and deadline.” Inspect trusted evidence and 10 match rows. Keep client consent separate. The displayed sample is not an operative decision.
### H Maintenance and enhancement
Change upfront-authorization.md, governance.md, the 10 and checkpoint templates and P08 workflow together. Regress permission, stale scope, expiry, personal profile limits and decision replay. A future signed scoped envelope could support independent machine comparison.

## P09
### A Functional specification
Branch creation establishes or reconciles the exact approved local branch and worktree at the approved starting SHA. The orchestrator owns the Git effect. A clean index/worktree is required for ordinary creation. Only explicitly authorised isolation can address other cases. No unrelated Git mutation, remote push, stash or reset is part of this phase.
### B Entry contract
P08 PASSED and exact branch scope rechecked. Require 10, approved ref and SHA, repository and active workspace identity, exact branch name, Git tool capability, observed worktree status and separate host consent where needed. Match existing branch, target and worktree ownership before attempting any change.
### C Processing specification
1. Verify clean ordinary worktree and index including untracked paths, pinned base and target branch availability. For authorised isolation verify exact unused in-root child, Git common-directory permissions, original and active workspace identities and expected original-state preservation.
2. Write an intent and reserve the slot before any allowed create, switch or worktree command. Where create and switch are separate operations, verify each intent and outcome separately. Compare actual ref, HEAD, checkout owner and post-state before completion.
3. If reentering, reconcile the prior operation. Accept an already completed branch only when independently verified. Link original operation evidence, mark prior effect resolved, and avoid replay. Update workspace identity and operative cwd for downstream edits.
### E Output and exit contract
09 and 11 carry actor/approval reference, pre/post observations, branch, base SHA, workspace identity, command result, operation ID and reconciliation if applicable. COMPLETED requires observed checkout at the required base or verified reconciliation of this run's effect. P10 depends on this and current source authority.
### F Failure and recovery
Dirty state, collision, wrong HEAD, unproven branch origin or unknown ownership blocks ordinary creation. Preserve user work. Reconcile pending P09 in a fresh session using actual Git and target checks, including separate original/active evidence for isolation. Reapprove if base, branch or workspace scope changes. Trace S08–S09, M05, M07 and A06–A07, A14.
### G Developer operations and synthetic artifact
Check synthetic branch observation in 09 and the before/after event in 11 for DEMO-101-r1. Example P09 action BR-1 starts from clean BASE_A and finishes on feature/DEMO-101-ascii-trim with the same HEAD. If the host stopped after changing the branch, inspect actual branch/ref/worktree before authorising any retry.
### H Maintenance and enhancement
Review git-operations, workspace-boundary, upfront-authorization, recovery and branch-related cases together when changing isolation or verification. Regress dirty workspace, collisions, interrupted split operations and no replay. A future Git adapter with independently validated preconditions could reduce agent interpretation risk.

## P10
### A Functional specification
Implementation changes only approved production Java behavior on the verified local branch. Development follows LLD and project conventions and returns a bounded diff mapped to criteria. Test edits belong to P11 except approved scoped repairs or reopened test work. A new dependency, schema, unrelated refactor, publication or wider operation requires separate authority.
### B Entry contract
P09 COMPLETED with actual branch and verified scope and base. Load 01, 05, 06, 08, 10 and current diff including relevant user changes. Require exact approved production paths/behavior and scoped native edit/read, plus approved Git diff commands if required. Stop for unexplained edits, wrong branch, approval expiry or conflicts with the design.
### C Processing specification
1. Recheck actual branch, HEAD, diff and allowed paths. Read relevant Java, Spring Boot and security instructions. Select the smallest change meeting the LLD and preserve unrelated work.
2. For a scoped edit write verified intent, reserve budget and confirm authority immediately before dispatch. Observe the changed paths and validate actual diff against the declared postcondition. Write the linked outcome before another effect.
3. Map the implementation to criteria and record the modified-path inventory in working memory and 15, with operation evidence in 11. Ground Java decisions in reviewed semantics. Return any unapproved deviation for planning rather than broadening scope.
### E Output and exit contract
15 records affected files and symbols, reason, actual diff and criteria. 08 records the implementation mapping without asserting tests passed. The checkpoint records scope, branch/HEAD, inventory and operation evidence. COMPLETED requires independently verified diffs inside the approved scope. P11 then validates test-edit authority.
### F Failure and recovery
Block unexplained edits, widened scope or invalid authority. If interrupted, compare actual changes against baseline and the edit postcondition. Adopt verified effects under their original operation ID and carry out only missing approved work under a new intent. If reopened after review, use the shared repair budget and invalidate downstream evidence. Trace M01, M08, S12–S13 and A04.
### G Developer operations and synthetic artifact
In the main synthetic story, 15 initially records implementation F0 using a built-in edge-strip operation that can remove tabs as well as ASCII spaces. The recorded change targets only GreetingFormatter.java. T04 will expose the behavioral mismatch at P12. This is an intentionally flawed illustrative change, with no actual source edits or reported test execution.
### H Maintenance and enhancement
Change java-development, Development profile, relevant language instructions and 15/08 templates together for new implementation contracts. Regress path authority, non-replay, unchanged public contracts and diffs on scoped repair. An independently enforced allowed-path editor could supplement procedural bounds.

## P11
### A Functional specification
JUnit generation implements approved tests for the current production change and planned cases. Testing connects each test symbol to a criterion and retains regression assertions. Phase completion confirms the test code and mapping, not an observed test pass. Running the checks belongs to P12.
### B Entry contract
P10 COMPLETED. Read current 07, 08, 10, code diff, test conventions and allowed test paths. Verify current feature branch and exact scope, JUnit version and installed fixture conventions. Require scoped test-edit permission and applicable host consent. Block missing test framework, unexplained test changes or a required unapproved fixture.
### C Processing specification
1. Compare actual code and test data to the test plan. Locate the counterpart test and choose cases that exercise changed behavior, boundary conditions and unaffected existing behavior.
2. For each approved modification reserve intent, confirm path and approval, perform scoped edit, verify resulting test symbols and preserve existing assertions. Record outcome and actual changed paths. Do not downgrade a criterion solely to make the suite pass.
3. Connect test IDs and symbols to 08 and return artifact-ready evidence. Keep approved paths, test IDs and pending commands in working context and record edit observations in 11 for recovery.
### E Output and exit contract
Approved test file and symbols plus updated 08 mappings and ledger evidence. Completed phase confirms presence and scope of tests. Test/run status remains pending evidence. P12 uses approved commands, fingerprints and reports.
### F Failure and recovery
Block meaningful test gaps, unapproved dependency or scope, and unexpected changes. Resume compares scoped actual test diffs with intended postconditions and counts prior corrective attempts if reopened. A changed test invalidates affected test and dependent review/acceptance evidence. Trace S10, S13, M01 and M08.
### G Developer operations and synthetic artifact
Inspect GreetingFormatterTest.java and 08. Synthetic test symbols T01 trimsAsciiEdges, T02 acceptsEmptyAndAllSpace, T03 preservesInternalSpaces, T04 preservesTabs, T05 preservesNull. T04 uses a leading tab so F0 can be detected. No result belongs in 08 until current runner evidence exists.
### H Maintenance and enhancement
Update junit-generation, Testing, scoped JUnit guidance and traceability. Regress coverage, preservation of assertions, pre-approval suggestions and approved test mutations. A future independently checked test inventory could verify criterion mapping completeness.

## P12
### A Functional specification
Test execution obtains observed focused JUnit and required build evidence for the active input revision. Testing runs only approved commands through sequential host access. It preserves exact execution and report evidence to support acceptance, evaluation and reconciliation.
### B Entry contract
P11 COMPLETED or P13 completed an approved repair. Load approved 07, 10, candidate test symbols, current changes and exact command, cwd, JDK, module and build settings. Inspect wrapper and manifests and verify current authority and actual branch, test and production fingerprint. Stop on missing tools, unapproved commands or unknown old activity.
### C Processing specification
1. Capture pre-run report state and fingerprint HEAD and relevant tracked, dirty and untracked source, test and build inputs. Allocate an operation ID and verified intent/slot for each exact command.
2. Dispatch using the approved cwd and network policy. Capture command, time, exit status and invocation-specific report references. Check discovered, passed, failed, errored and skipped counts and verify freshness and unchanged input fingerprints. Capture which required command was prevented by an earlier failure.
3. Record the OUTCOME and 12/08/11 links. A terminal observed failure opens P13. A zero exit with a missing or stale required report cannot prove PASSED. An unresolved old invocation requires reconciliation before another build command.
### E Output and exit contract
12 includes invocation, command/module, evidence revision, exit code, counts, freshness, report locations and required suite coverage. 08 and 11 link current results. PASSED requires the focused checks and required build evidence. FAILED on observed failure enables P13. On first-pass success P13 is conditionally SKIPPED before P14.
### F Failure and recovery
Distinguish compilation, JUnit, infrastructure/configuration, stale evidence and interrupted/unknown outcome. Reconcile process status, command, input fingerprint, exit and current report before adopting results. A stale result cannot substitute for a required rerun. Trace S04–S05, S10, S13, A09–A13, M02 and M07.
### G Developer operations and synthetic artifact
Hypothetical F0 focused run T04 fails while T01–T03 and T05 pass. Record 4 passed, 1 failed, exit 1, and required module verification deferred. The synthetic P12 rerun for F1 after P13 records focused 5 passed, module suite 12 passed, zero failures/errors/skips and exit 0 on each exact invocation. These are fictional outcomes.
### H Maintenance and enhancement
Update test-execution, 12, recovery and evidence checks for new runners. Regress zero-exit stale reports, changed inputs, partial results, interrupted execution and retry. An invocation-specific evidence manifest could strengthen report freshness checks.


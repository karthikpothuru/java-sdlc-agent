## P13
### A Functional specification
Failure and repair identifies a verified failure and applies one authorised, bounded corrective attempt per iteration. Development owns the role. The orchestrator controls attempt consumption, current scope and recovery. First-pass P12 success can satisfy this phase as SKIPPED. Repair cannot weaken tests or broaden scope.
### B Entry contract
Observed P12 FAILED with a linked failure, or verified first-pass P12 PASSED qualifying for skip. Require current 12, failure history, affected evidence and authorised paths, branch, HEAD, retry and global dispatch/deadline budgets. Approve any uncovered action. An uncertain old command must first reconcile.
### C Processing specification
1. Classify compiler, JUnit or environmental failure from actual diagnostics. Distinguish failure requiring a local edit from an unavailable dependency, ambiguous evidence or external blocker. Find the smallest change within approved scope.
2. Verify policy, scope and allowed corrective count. Consume a corrective attempt before the first edit of that attempt and reserve dispatch capacity before action. Apply the bounded correction, observe before/after diff and record the result. Preserve consumption even if the effect remains uncertain.
3. Record failure, rationale, repair paths, counter and outcome with exact IDs. Update 15 and affected 08 references when relevant. Invalidate downstream observations from earlier inputs. Complete the repair iteration and return to P12. A fresh failed P12 can reopen P13. A passed first P12 records conditional skip evidence rather than an edit.
### E Output and exit contract
failure-history.md and 11 link observed cause, approver/scope where applicable, attempt, expected result, diff and next verification. 09/checkpoints retain counts, scope and state. COMPLETED per repair unlocks fresh P12. SKIPPED on first-pass success supports P14 together with P12 PASSED. Budget exhaustion or unsafe repair requires a recorded blocker.
### F Failure and recovery
Default maximum is three automatic corrective attempts total, with category counters and lower approved limits supported. Compile, JUnit, review and acceptance corrections share the total. Preserve work on unresolved effects or budget exhaustion. A new scope needs reapproval. Retry P12 only after current repair or independently verified safe reconciliation. Trace S04–S05, A09–A13, M02 and M11.
### G Developer operations and synthetic artifact
In the demonstration T04 detects that F0 strips a leading tab. Record attempt REPAIR-1 in category JUnit before editing. Replace the overly broad normalization with an ASCII-only edge scan while preserving null semantics. Record change inventory and F1. P12 reruns both needed checks. The example is a hypothetical repair, with no actual edit.
### H Maintenance and enhancement
Change failure-analysis, repair governance, controller counters, checkpoint schema and scenarios together if changing retry rules. Regress consumed ambiguous attempts, per-category and total caps, preservation across resume, and unapproved repair rejection. A future independently enforced attempt journal could prevent counter drift.

## P14
### A Functional specification
Code review inspects the actual current diff and verification evidence for correctness, standards, edge cases, regression and scope alignment. The Code review profile produces 13. It records and routes findings through the orchestrator. It cannot edit production or test files.
### B Entry contract
P12 PASSED on the current revision and P13 COMPLETED or SKIPPED under the applicable condition. Require 05, 08, 12, 15, actual diff, traceable repair status and current phase authorization. Use approved workspace reads and scoped Git diff. Block stale verification, missing evidence or unknown diff scope.
### C Processing specification
1. Compare changed behavior and tests with R1, LLD and S1. Review paths and symbol-level changes, edge cases, compatibility, regression and test quality. Work from current evidence and approved code conventions.
2. Classify issues by severity, impact, evidence and proposed action. A blocking defect returns through approved P10 or P11 correction and shared budgets. The orchestrator invalidates stale evidence, records the decision and routes through fresh P12 and the relevant reviews.
3. Return disposition and cite exact path and revision. Write current review evidence and confirm no unresolved blocking item before recording exit.
### E Output and exit contract
13 records finding location, severity, behavior, evidence, remediation and disposition. 11 records any reopen decision and the checkpoint references review evidence and current revision. PASSED requires no unresolved blocking code finding and fresh required verification. P15 can then start.
### F Failure and recovery
A stale report, unexplained scope or actionable blocking finding prevents a pass. Corrections may reopen P10/P11 and invalidate test, review, acceptance, evaluation and reporting evidence that depends on the changed input. Reapprove widened scope and reconcile branch. Trace S10, S12–S13 and A10.
### G Developer operations and synthetic artifact
In the F1 review inspect the ASCII boundary behavior, null handling and empty string branch. Record a nonblocking suggestion to explain the U+0020 choice in the existing comment where appropriate. Synthetic 13 notes the five focused examples and module verify evidence. The illustrative record makes no claim about an observed review.
### H Maintenance and enhancement
Update code-review, 13, review profile and invalidation rules for new finding classes. Regress blocking versus nonblocking findings, scope and current test freshness. A future independently reviewed static analysis feed can supply additional evidence.

## P15
### A Functional specification
Security review defensively inspects changed trust boundaries, data, validation, logging, access controls and risky dependency or configuration effects. The Security review profile reports findings and scope using 14. It does not exercise unauthorised systems, reproduce exploits or apply changes.
### B Entry contract
P14 PASSED with current 13, checked diff, deployed or intended interface constraints and approved review scope. Load 05, 08, 12 and 15 as relevant. Read approved source and evidence. Unknown trust scope, sensitive unrelated material or absent blocking-decision authority stops affected review work.
### C Processing specification
1. Trace changed input, validation, authorization, data and logging boundaries in the actual diff. Compare new behavior with existing permissions and invariant expectations. Inspect dependency and configuration impact and avoid copying sensitive payloads.
2. Classify findings by severity, risk, location and mitigation. A blocking issue returns through the authorised correction flow, and any dependency or schema work requires separate authority. Record phase findings and decision in local protected artifacts.
3. Verify review coverage and relevance to the current revision. Link source and tests to control claims. Return the security disposition for the orchestrator to validate.
### E Output and exit contract
14 identifies reviewed boundaries and scope, evidence, findings, severity, remediation and disposition. 09/checkpoint links current security evidence. PASSED requires no unresolved blocking findings. Critical findings trigger evaluation hard-failure treatment if unresolved. P16 depends on verified P15 exit.
### F Failure and recovery
A critical or unresolved blocking finding stops progression. If repair is in scope, reopen the correct phase, count the attempt and invalidate dependent evidence. Verify new evidence and repeat affected reviews. Protect sensitive evidence and use approved escalation routes. Trace S06, S12–S13, A15 and rubric hard failures.
### G Developer operations and synthetic artifact
Synthetic 14 states that F1 only changes local string formatting. The existing request boundary, authentication, logging, persistence and dependency surface are outside the changed paths. Record the diff and T04 reference rather than asserting broader application security. No external checks were executed.
### H Maintenance and enhancement
Update security-review, 14, scoped security instructions and rubric integration together. Regress redaction, blocking severity and approval for scope changes. A future approved scanning integration could add independent findings if scoped and evidence-linked.

## P16
### A Functional specification
Acceptance validates every mandatory criterion against current observed behavior and verification. Evaluation owns the acceptance role. It ties R1, design, approved implementation, review and tests to an explicit disposition in 08. It cannot convert planned outcomes or outdated reports into a pass.
### B Entry contract
P15 PASSED, which depends on current P14 and verification. Require selected requirements, complete criterion list, 04/05 design, 12 test and build results, 13/14 review disposition, 15 change inventory and exact code/evidence revision. Use authorised reads or exact approved verification if needed. Missing mandatory proof blocks or fails the affected criterion.
### C Processing specification
1. Inspect each criterion's source, design implication, implementation symbol, test IDs and observed invocation. Compare evidence freshness and revision. For manual confirmation use only trusted, approved observations with clear actor and evidence.
2. Mark each criterion and record uncertainty, not-executed verification or superseded proof. On observed mismatch route a bounded approved correction, invalidate dependent evidence and repeat tests and relevant reviews. Maintain required criterion integrity.
3. Verify 08 has complete results and citations before the decision. Update working context and phase state with current revision and evidence. Report blocked or failed when requirements remain unresolved.
### E Output and exit contract
08 contains criterion, source, design, code, planned test, actual observation, current revision and disposition. PASSED requires observed support for every mandatory criterion. P17 consumes current 08 and other required run evidence.
### F Failure and recovery
A changed source revision, stale report, absent criterion result or unresolved defect prevents acceptance. Repair uses the shared budget and scoped authority. Reapprove changed work and invalidate any downstream evaluation or report candidate. Trace S01, S02, S10, S13 and A16.
### G Developer operations and synthetic artifact
Example 08 links AC1 to D1 and F1/T01–T02, AC2 to D1 and F1/T03–T04, AC3 to D1 and F1/T05. All link the fictional P12 rerun and 13/14. The F0 T04 failure remains historical and cannot satisfy AC2.
### H Maintenance and enhancement
Update acceptance-validation and 08 when adding a criterion status or new evidence type. Regress stale evidence, missing mandatory outcomes and authorised manual checks. A future revision-aware traceability validator could independently check association completeness.

## P17
### A Functional specification
Evaluation scores the current execution against the evidence-based 100-point rubric. Apply hard failures before scoring and retain rationale for each subcriterion. Distinguish rubric outcome from phase completion. The Evaluation profile cannot grant authority or qualify a rehearsal as live.
### B Entry contract
P16 PASSED for normal P17. Require evidence mode, selected revision, current phase exits, approvals, reports, review dispositions and execution evidence. Halted runs may receive a labelled interim evaluation without advancing P17. Missing evidence scores zero where required and may trigger a hard failure.
### C Processing specification
1. Verify evidence provenance and hard failures before assigning raw points. Check authorised work, fresh required tests and build, mandatory criteria, critical security issues and consequential memory violations.
2. Score each subcriterion within its maximum, cite exact current evidence and state any missing items. Use run history and linked counters for memory, recovery and autonomy metrics. Compare mode, evidence revision and authorisation evidence rather than relying on stored claims.
3. Write 16 and record rubric result PASS, REVIEW_REQUIRED or FAIL. Resolve inconsistencies in source evidence or report the limitations. COMPLETED records the finished evaluation and can proceed to P18 for reports even with a non-success outcome.
### E Output and exit contract
16 includes evidence mode, revision, hard-failure decision, category/subcriterion score, citations, metric observations and disposition. In the rubric PASS is 90–100, REVIEW_REQUIRED 75–89, FAIL below 75 or mandatory override. 09/checkpoint links result. P17 COMPLETED hands evaluation to P18.
### F Failure and recovery
Fabricated evidence, unauthorised operations, unresolved mandatory criteria, missing or failed required checks or unresolved critical findings override numerical success. Invalidated input requires rescoring current evidence. Unknown metrics remain unknown. Trace S10, A15–A16, G02, G15 and static rubric threshold/override checks.
### G Developer operations and synthetic artifact
Example raw category totals are 15, 14, 20, 19, 15, 9 and 5, summing to 97, with no hypothetical hard failure on the F1 evidence. The prior F0 test failure is preserved and a later verified required rerun is the current evidence. Example evaluation is rehearsal, illustrative and not an observed qualification result.
### H Maintenance and enhancement
Change agent-evaluation, rubric, 16 and completion together. Regress total and threshold boundaries, all mandatory overrides, evidence modes and no promotion of halted/interim runs. A proposed independent arithmetic and evidence-reference checker can supplement qualitative scores.

## P18
### A Functional specification
Final reporting reconciles phase, artefact, Git, test, acceptance, approval, evaluation and unresolved-effect evidence. Reporting drafts and returns final or interim summary. The orchestrator owns P18 verification, record writing and disposition. Neither reporting nor a score authorizes publication or remote mutation.
### B Entry contract
P17 COMPLETED on the normal path. Require 01–17 index, current phase exits and P13 conditional resolution, exact branch/base and scoped diff, active requirements revision, approvals and observed test/build results, reviews, 08 and 16. Where P17 rejects evaluation, P18 can still close reporting with non-success. Pre-P18 halt uses the interim/halted contract.
### C Processing specification
1. Compare actual evidence with selected revision, scope, operations and final phase requirements. Validate P13's completed repair iteration or evidence-backed first-pass skip. Record unresolved and unknown material explicitly.
2. Draft 17 with candidate outcome, evidence mode and planned P18 exit generation. Reconcile and finalise 15, metrics and artifact index. No remote publication is performed. Verify current mandatory exits, PASS evaluation and all success predicates.
3. Persist P18 exit and final disposition. Reread checkpoint and 09 generation before announcing success. If reporting a rejected outcome, record reporting completion and failed run disposition separately. Reconcile a failed read-back. An already valid final exit is reported without replay.
### E Output and exit contract
15 finalises verified changes. 17 records evidence mode, requirements revision, Git and modifications, test results, approvals, review, evaluation and terminal disposition. 09 and the final generation bind the P18 result and unresolved-effects status. P18 COMPLETED is an exit, and run success additionally requires all mandatory gates, PASS and verified read-back.
### F Failure and recovery
Stop on uncertain ledger, P18 read-back failure or inconsistent report. If trustworthy, preserve the existing candidate and reconcile, otherwise report in chat. An operator-closed halted run may write 17 with FAILED or BLOCKED and unqualified phases without advancing P18. Completed/closed runs retain their evidence. Trace S01, A01, A16, A19 and M03, M07.
### G Developer operations and synthetic artifact
Synthetic 17 declares rehearsal, branch feature/DEMO-101-ascii-trim at BASE_A, exact two-file scope, F1 focused 5 and module 12 passing, AC1–AC3 passed, attempt REPAIR-1 consumed, rubric 97 and no hard failure. The example marks COMPLETION_VERIFIED only after synthetic final checkpoint and 09 read-back. It is not a genuine run report.
### H Maintenance and enhancement
Coordinate execution-reporting, completion, state, 17 and relevant metrics. Regress PASS and rejected P18, pre-P18 halted reports, no replay, conditional P13 and wrong-generation read-back. A future independent terminal attestation could strengthen final reporting.


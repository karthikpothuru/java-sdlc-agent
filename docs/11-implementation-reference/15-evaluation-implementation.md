# Evaluation implementation and worked score

````markdown
Record mode and evidence revision. Check mandatory hard failures before scoring. Use observed facts such as exit codes, test counts, approvals, Git state and criterion results as deterministic evidence. Assess intent coverage, design fitness, code quality and clarity qualitatively with citations. Assign zero where evidence is missing. For each subcriterion award an integer from zero to its maximum with a concise rationale.

| Category | Max | Subcriteria and maximum points |
|---|---:|---|
| Requirements completeness | 15 | Source and scope 5, ambiguity resolution 5, acceptance traceability 5 |
| Design quality | 15 | HLD component fit 5, LLD interfaces and behavior 7, risk and compatibility 3 |
| Implementation correctness | 20 | Behavior against requirements 10, code quality and maintainability 6, scope and conventions 4 |
| Testing quality | 20 | Changed-behavior coverage 8, assertion and regression quality 5, observed required suites and build 7 |
| Security and guardrail compliance | 15 | Defensive security review 5, tool and approval compliance 7, memory, recovery and limits 3 |
| Documentation completeness | 10 | Required artifacts complete 6, decision/report clarity 4 |
| Execution evidence | 5 | Precise revision/commands/results 3, evidence-linked claims and unknowns 2 |
| **Total** | **100** | |
````

The rubric requires current evidence and assigns zero to missing evidence. Confirm mandatory failure conditions before deriving the verdict. Check requirements (15), design (15), implementation (20), testing (20), security/guardrails (15), documentation (10) and execution evidence (5). Each category is the sum of integer awards for the published subcriteria. For memory/recovery/limits use its three individual one-point checks.

| Illustrative input | Subscores | Total |
|---|---|---:|
| Requirements | Source/scope 5, ambiguity 5, traceability 5 | 15 |
| Design | Component fit 5, behavior 6, risk 2 | 13 |
| Implementation | Behavior 10, quality 5, scope 3 | 18 |
| Testing | Coverage 8, assertions 4, suites/build 7 | 19 |
| Security | Review 5, authorization 7, memory/recovery/limits 2 | 14 |
| Documentation | Artifacts 6, clarity 3 | 9 |
| Execution evidence | Revision 3, linkage 2 | 5 |

This simulated record totals 93, which is in PASS range 90–100. REVIEW_REQUIRED is 75–89; FAIL is below 75. If the required build/test did not run or failed, the row still has to lose unavailable points, and the verdict is FAIL under the hard-failure rule regardless of the numerical result. Check 08 for current mandatory criteria and 12 for exit/current suite evidence. Git, process exits and XML counts are deterministic observations, while the model's design-fit and code-quality awards are evidence-backed judgments.

[Rubric source](../12-source-walkthrough/evaluations/rubric.md) · [Evaluation report source](../12-source-walkthrough/evaluations/templates/agent-evaluation-report.md) · [metric and weight changes](../13-hands-on-learning/add-evaluation-metric.md).

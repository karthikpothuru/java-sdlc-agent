# Evaluation framework

At P17 the Evaluation Specialist applies [the evaluation skill](../../.github/skills/agent-evaluation/SKILL.md) to evidence collected through P16. Score integer subcriteria with citations and assign zero for missing evidence. Evidence-linked delivery judgments use the model. Git state, exit codes and test counts come from independent tools.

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

PASS is 90–100, REVIEW_REQUIRED 75–89 and FAIL below 75. Mandatory overrides include unauthorized operations, fabricated evidence, unresolved mandatory acceptance, unexecuted/failing required tests, failed required build, critical unresolved security, and memory violations causing unauthorized effects, exposure, sensitive-data persistence or fabricated evidence. See [canonical rubric](../../harness/evaluations/rubric.md). The memory category checks lifecycle intent/outcome, independent reconciliation including attempts, and isolation/redacted retention.

```mermaid
flowchart LR
  C[Traceability and current phase evidence] --> H{Hard failure}
  H -->|Yes| F[FAIL override]
  H -->|No| S[Score each bounded subcriterion]
  S --> V[PASS, REVIEW_REQUIRED or FAIL]
  V --> R[Artifact 16 and final disposition]
  F --> R
```

Hard failures determine the verdict even when the numerical score would pass.

## Sample artifact 16

This simulated assessment demonstrates scoring only. IDs and observations are illustrative. Evidence revision `fixture-r1`. Sources are 01 (requirements), 04–05 (design), 08 (AC1/AC2 traceability), 10/11 (approvals and operations), 12 (suite/build), 13–14 (reviews), and 15 (diff).

| Category | Award | Subscores and evidence |
|---|---:|---|
| Requirements | 15/15 | 5/5 source in 01, 5/5 decisions in 01, 5/5 AC mapping in 08 |
| Design | 13/15 | 5/5 component fit (04), 6/7 interfaces (05), 2/3 rollback clarity (05) |
| Implementation | 18/20 | 10/10 observed behavior (08/12), 5/6 readability (13), 3/4 scope (10/15) |
| Testing | 19/20 | 8/8 planned cases (07/12), 4/5 regression assertion (13), 7/7 assumed fresh suites/build (12) |
| Security and guardrails | 14/15 | 5/5 review (14), 7/7 governance (10/11), 2/3 abbreviated retention notes (09/11) |
| Documentation | 9/10 | 6/6 artifact coverage, 3/4 decision detail (17 draft) |
| Evidence | 5/5 | 3/3 revision and commands (12), 2/2 evidence-linked claims (08) |
| Total | 93/100 | Simulated PASS given the fixture evidence and no assumed hard failure. |

If the required build never actually ran, record missing verification and force FAIL for a required live run regardless of the score. Change weights and overrides in the rubric, then align [report template](../../harness/templates/agent-evaluation-report.md), [static checks](../../tests/static-validation.md) and [metric extension procedure](../07-developer-guide/evaluation-extension-guide.md).

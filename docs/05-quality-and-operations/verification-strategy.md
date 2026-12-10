# Verification strategy

| Verification type | Scope | Evidence |
|---|---|---|
| Static package maintenance | Links, metadata, phase edges, templates and rubric | [Static checklist](../../tests/static-validation.md). Establishes document consistency. |
| Simulated walkthrough | Expected decisions across synthetic events | [Scenario cards](../../tests/scenarios.md). Label simulated. |
| Unit test | Component behavior with controlled dependencies | Actual configured JUnit suite, assertions and counts |
| Integration test | Interfaces/configuration across multiple components | Authorized runner, fixtures, versions and fresh report |
| Acceptance | Mandatory story behavior against current execution result | 08 rows with criterion, revision and test or authorized manual proof |
| Agent evaluation | Requirements, design, security, process and evidence | 16 with sub-scores and hard failures |
| Live integration | Actual client, tools, approvals and fresh-chat evidence | [Runtime smoke test](../../tests/runtime-checklist.md) and [observed status](../../PROJECT-STATUS.md) |

For P12 record HEAD, dirty input fingerprint, test selectors, JDK, exit codes and report freshness. Verify required suite discovery, failures/errors/skips and that inputs did not change. For example a cached Surefire file whose timestamp precedes the command cannot establish final verification, even if the command exits 0. Consult [test execution](../../.github/skills/test-execution/SKILL.md) and [report 12](../../harness/templates/test-execution-report.md).

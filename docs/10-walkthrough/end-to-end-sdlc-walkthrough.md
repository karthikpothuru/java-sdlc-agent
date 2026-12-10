# End-to-end SDLC walkthrough

This is a synthetic Spring Boot example. The story, application names, code proposals and phase results below are illustrative. They describe expected evidence and do not claim an execution ran.

## Story SDLC-402

A catalog API calls a downstream inventory service. Slow responses can tie up request threads. The existing REST endpoint and successful response schema must remain compatible. The project uses a Spring Boot configuration object and an outbound Java HTTP adapter.

| Criterion | Requested behavior | Planned evidence |
|---|---|---|
| AC1 | Default to 2 seconds when the property is absent | Configuration default unit test plus application context binding |
| AC2 | Accept 100–10,000 ms inclusive. Reject bad configuration clearly during initialization. | Boundary/unit plus invalid-configuration binding test |
| AC3 | A downstream request timeout maps to HTTP 504 with the established error schema | Adapter + controller tests with deterministic timeout fixture |
| AC4 | Existing successful inventory responses and authorization are unchanged | Regression controller/integration checks |

Repository inspection must verify the actual client and existing error translation. Example affected areas are approved config properties, outbound adapter, existing exception type/handler and their tests. Network destinations and authentication stay out of the proposed configuration change. HLD adds bounded request timeout at the adapter boundary and preserves the controller interface. LLD binds an integer-duration policy, sets timeout per request, translates only verified timeouts to the existing domain error and preserves other errors. Retries are outside this story.

## Proposed design fragments

~~~java
record InventoryTimeout(int millis) {
    static final int DEFAULT_MILLIS = 2_000;

    InventoryTimeout {
        if (millis < 100 || millis > 10_000) {
            throw new IllegalArgumentException("Inventory timeout must be 100–10000 ms");
        }
    }

    java.time.Duration duration() {
        return java.time.Duration.ofMillis(millis);
    }
}
~~~

Wire the reviewed Boot configuration binder to `InventoryTimeout`. In the existing Java HTTP adapter, apply `timeout(policy.duration())` to the request builder and map `HttpTimeoutException` to the project's timeout error while preserving its redacted logging convention. Check whether project behavior targets request timeout separately from connect timeout and clarify the criterion if needed.

~~~java
@org.junit.jupiter.api.Test
void rejectsTimeoutBelowMinimum() {
    org.junit.jupiter.api.Assertions.assertThrows(
        IllegalArgumentException.class, () -> new InventoryTimeout(99));
}
~~~

Additional planned tests use the approved fixture rather than real network latency. Test 100 and 10,000, default value, bad configuration binding, an injected timeout mapped to 504, a normal response, and preserved authorization. The actual artifact 12 must record module, approved command, start/end, exit, per-suite counts, report freshness and input fingerprint. Use UNKNOWN until observed.

## Operator approval example

On scope revision 1, review 01–08, then authorize exact local branch `feature/SDLC-402-inventory-timeout` at the verified base SHA, named source and test paths, and exact focused and full verification commands. Record each applicable decision in 10 and require a clean initial worktree/index. Reconcile the actual postcondition before accepting the branch.

## Phase-by-phase run

All rows follow [the lifecycle](../../.github/agents/sdlc-orchestrator.agent.md#mandatory-memory-lifecycle). Read state, scoped inputs and current evidence, apply [governance](../../harness/policies/governance.md), checkpoint intent/outcome, update working memory and append episodic events. The role profiles determine allowed files/tools. Scoring uses [the rubric](../../harness/evaluations/rubric.md) only when evidence is available.

| Phase | Role, skill selection and tools | Input/action, memory and artifact | Expected transition |
|---|---|---|---|
| P01 | [sdlc-orchestrator](../../.github/agents/sdlc-orchestrator.agent.md). Native workspace tools, Git/JDK probes | Confirm authorized checkout, Git and JDK, synthetic Jira export and ignored storage. Config snapshot; BOOTSTRAP through phase exit. | IN_PROGRESS → PASSED |
| P02 | [requirements](../../.github/agents/requirements.agent.md); [jira-integration](../../.github/skills/jira-integration/SKILL.md), [requirements-analysis](../../.github/skills/requirements-analysis/SKILL.md). Jira MCP read or approved export; questions in chat | Normalize AC1–AC4; settle default, valid range and HTTP mapping. 01 and initial 08. | IN_PROGRESS → COMPLETED |
| P03 | [code-analysis](../../.github/agents/code-analysis.agent.md); [repository-analysis](../../.github/skills/repository-analysis/SKILL.md), [git-operations](../../.github/skills/git-operations/SKILL.md). Git read and scoped file inspection | Inventory InventoryController, client, configuration and fixture tests at approved base. 02; pinned SHA and working tree. | IN_PROGRESS → COMPLETED |
| P04 | [code-analysis](../../.github/agents/code-analysis.agent.md); [impact-analysis](../../.github/skills/impact-analysis/SKILL.md). Scoped read/search of symbols and callers | Map outbound adapter, config binding, error handler and caller contracts. 03; impacted modules and bounded paths. | IN_PROGRESS → COMPLETED |
| P05 | [architecture](../../.github/agents/architecture.agent.md); [high-level-design](../../.github/skills/high-level-design/SKILL.md), [low-level-design](../../.github/skills/low-level-design/SKILL.md). Scoped file read and artifact drafting | Choose client timeout and stable error mapping; specify binder and tests. 04/05 and design references in 08. | IN_PROGRESS → COMPLETED |
| P06 | [architecture](../../.github/agents/architecture.agent.md); [implementation-planning](../../.github/skills/implementation-planning/SKILL.md). Artifact drafting and scoped paths | Order configuration, client, mapping and test changes. Declare separate gates. 06 with exact file scope and scope revision. | IN_PROGRESS → COMPLETED |
| P07 | [testing](../../.github/agents/testing.agent.md); [junit-generation](../../.github/skills/junit-generation/SKILL.md). Read existing tests and build manifests | Plan default/valid/invalid timeout, 504 behavior and existing success path. 07 with suite IDs and runner; 08 links. | IN_PROGRESS → COMPLETED |
| P08 | [sdlc-orchestrator](../../.github/agents/sdlc-orchestrator.agent.md). Trusted operator dialogue and approval register | Review plans, risk, branch/base, paths and command scope. Record each decision. 10 with named branch, scope and commands. | IN_PROGRESS → WAITING_FOR_APPROVAL → PASSED if authorized |
| P09 | [sdlc-orchestrator](../../.github/agents/sdlc-orchestrator.agent.md); [git-operations](../../.github/skills/git-operations/SKILL.md). Approved Git operation | Check clean worktree/index and create exact approved local branch at SHA. 11 intents plus observed branch, SHA and status. | IN_PROGRESS → COMPLETED |
| P10 | [development](../../.github/agents/development.agent.md); [java-development](../../.github/skills/java-development/SKILL.md). Scoped edit and Git diff | Implement config/client error behavior and inventory the scoped diff. 15 and criterion links in 08. | IN_PROGRESS → COMPLETED |
| P11 | [testing](../../.github/agents/testing.agent.md); [junit-generation](../../.github/skills/junit-generation/SKILL.md). Scoped test edits and diff | Add JUnit tests and preserve baseline assertions. 07/08 test IDs and changed files evidence. | IN_PROGRESS → COMPLETED |
| P12 | [testing](../../.github/agents/testing.agent.md); [test-execution](../../.github/skills/test-execution/SKILL.md). Approved Maven/Gradle invocation, JUnit and reports | Execute approved focused JUnit and full build, verify reports against inputs. 12 observed command and result format. | IN_PROGRESS → PASSED only if all required checks succeed |
| P13 | [development](../../.github/agents/development.agent.md); [failure-analysis](../../.github/skills/failure-analysis/SKILL.md), [java-development](../../.github/skills/java-development/SKILL.md). Scoped repair edit, read diagnostic, diff | On first-pass success omit repair. On failure diagnose, persist attempt and rerun. 11 and failure history, or recorded skip condition. | IN_PROGRESS → SKIPPED on first-pass success |
| P14 | [code-review](../../.github/agents/code-review.agent.md); [code-review](../../.github/skills/code-review/SKILL.md). Read-only source/diff review | Review default, affected code, exception mapping and regressions. 13 findings and diff links. | IN_PROGRESS → PASSED if blockers resolved |
| P15 | [security-review](../../.github/agents/security-review.agent.md); [security-review](../../.github/skills/security-review/SKILL.md). Read-only defensive inspection | Check for SSRF boundary change, bounded duration and sensitive logging. 14 defensive findings and controls. | IN_PROGRESS → PASSED if blockers resolved |
| P16 | [evaluation](../../.github/agents/evaluation.agent.md); [acceptance-validation](../../.github/skills/acceptance-validation/SKILL.md). Read traceability, code review and reports | Map required behavior to matching observed tests and current revision. 08 final acceptance evidence. | IN_PROGRESS → PASSED if all mandatory criteria verified |
| P17 | [evaluation](../../.github/agents/evaluation.agent.md); [agent-evaluation](../../.github/skills/agent-evaluation/SKILL.md). Read evidence and apply rubric | Apply hard failures and scoring using current evidence with appropriate mode. 16 score breakdown and disposition. | IN_PROGRESS → COMPLETED when scored |
| P18 | [reporting](../../.github/agents/reporting.agent.md); [execution-reporting](../../.github/skills/execution-reporting/SKILL.md). Read evidence and write approved artifact | Reconcile tests, scope, diff, approvals, eval and residual findings. 15/17 and exit checkpoint. | IN_PROGRESS → COMPLETED with actual disposition |

Code review checks that the exception mapping is narrow and configuration tests exercise invalid bounds. Security review verifies the change cannot alter destination or credentials and redacts timeout diagnostics. In 08 link AC1 to default/binding proof, AC2 to range checks, AC3 to a 504 test and AC4 to unchanged authorization/success tests. Mark acceptance and the final disposition from observed evidence alone. A sample simulated 16 is in [evaluation framework](../05-quality-and-operations/evaluation-framework.md). See [alternate outcomes](failed-test-execution.md).

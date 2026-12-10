# Skill selection and implementation

A skill has metadata and a body. The `name` matches the folder. The `description` helps a compatible host match a procedure to the task; it does not decide phase eligibility. Explicitly reading the applicable skill works as a documented fallback. Tool names and required tools are behavioral until verified in the actual runtime. [GitHub agent skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills)

````markdown
---
name: test-execution
description: Run required JUnit suites and Maven or Gradle verification with fresh evidence.
---
````

Read in this order: trigger and inputs → preconditions → execution and required tools → outputs and checks → guardrails, failure and completion. For a P12 command, action eligibility comes from the current checkpoint and approved command. Selection of the skill doesn't grant terminal permission. The build/JUnit runner yields actual results and fresh report identity. The orchestrator qualifies the phase based on those facts.

| Implemented skill | Role, trigger | Procedure result / maintenance example |
|---|---|---|
| [acceptance-validation](../12-source-walkthrough/skills/acceptance-validation/SKILL.md) | Evaluation Specialist, P16 | Confirm every mandatory criterion has current observed evidence. Proposed check: Link each manual observation to an approved observer and the tested revision. |
| [agent-evaluation](../12-source-walkthrough/skills/agent-evaluation/SKILL.md) | Evaluation Specialist, P17 | Apply hard failures, then score evidence-backed subcriteria. Proposed check: Confine recovery-related points to evidence carrying generation and operation IDs. |
| [checkpoint-management](../12-source-walkthrough/skills/checkpoint-management/SKILL.md) | SDLC Orchestrator, all phase boundaries | Create and reread a generation, then refresh 09. Proposed check: Verify the referenced event’s execution ID before accepting a checkpoint as current. |
| [code-review](../12-source-walkthrough/skills/code-review/SKILL.md) | Code Reviewer, P14 | Assess changed behavior and blocking regressions. Proposed check: Check new exception handling against the approved compatibility clauses. |
| [context-assembly](../12-source-walkthrough/skills/context-assembly/SKILL.md) | SDLC Orchestrator, phase entry and resume | Keep scope and pending effect visible in the bounded manifest. Proposed check: Require an exclusion reason for any supplied but stale test report. |
| [execution-recovery](../12-source-walkthrough/skills/execution-recovery/SKILL.md) | SDLC Orchestrator, fresh chat or interrupted effect | Adopt a verified postcondition or block uncertain effects. Proposed check: Record whether the old process has exited before considering another build. |
| [execution-reporting](../12-source-walkthrough/skills/execution-reporting/SKILL.md) | Reporting Specialist, P18 or interim | Summarize evidence, status and unresolved work. Proposed check: Separate an operator-observed test result from a tool call performed by Copilot. |
| [failure-analysis](../12-source-walkthrough/skills/failure-analysis/SKILL.md) | Java Developer, P13 or governed review/acceptance repair | Classify and consume a repair attempt before corrective edit. Proposed check: Record the exact failed assertion and expected behavior before authorizing a repair. |
| [git-operations](../12-source-walkthrough/skills/git-operations/SKILL.md) | Java Code Analyst / SDLC Orchestrator, P03 or P09 | Verify actual identity before any permitted branch action. Proposed check: Record separate pre/post Git observations when create and switch are separate effects. |
| [high-level-design](../12-source-walkthrough/skills/high-level-design/SKILL.md) | Solution Architect, P05 | Describe component interactions, compatibility and risks. Proposed check: Name the integration owner, current contract, rollback boundary and unanswered decisions. |
| [impact-analysis](../12-source-walkthrough/skills/impact-analysis/SKILL.md) | Java Code Analyst, P04 | Identify affected paths, consumers and test surfaces. Proposed check: Add evidence links from changed public interfaces to consumers that may need verification. |
| [implementation-planning](../12-source-walkthrough/skills/implementation-planning/SKILL.md) | Solution Architect, P06 | Order changes, scope paths and identify separate gates. Proposed check: Distinguish production, test and dependency changes in the proposed approval package. |
| [java-development](../12-source-walkthrough/skills/java-development/SKILL.md) | Java Developer, P10 and scoped P13 | Apply approved edits and verify the interim diff. Proposed check: Check affected files in the diff against the operation's approved set before recording success. |
| [jira-integration](../12-source-walkthrough/skills/jira-integration/SKILL.md) | Requirements Analyst, P02 | Load sanitized issue facts with provenance. Proposed check: Record who supplied the export and its produced timestamp before treating it as current. |
| [junit-generation](../12-source-walkthrough/skills/junit-generation/SKILL.md) | Test Engineer, P11 | Create tests preserving old assertions and link IDs to 08. Proposed check: Add a boundary case to the planned stable test inventory when required by a criterion. |
| [low-level-design](../12-source-walkthrough/skills/low-level-design/SKILL.md) | Solution Architect, P05 | Specify implementation behavior, errors, interfaces and tests. Proposed check: Name the existing error mapping for each newly affected method. |
| [memory-management](../12-source-walkthrough/skills/memory-management/SKILL.md) | SDLC Orchestrator, start, boundaries, pause and resume | Keep working, episodic, semantic and procedural data distinct. Proposed check: Store a concise evidence reference when a raw report would add sensitive detail. |
| [repository-analysis](../12-source-walkthrough/skills/repository-analysis/SKILL.md) | Java Code Analyst, P03 | Identify modules, existing conventions and observed baseline. Proposed check: Record the wrapper and configured report directories when available. |
| [requirements-analysis](../12-source-walkthrough/skills/requirements-analysis/SKILL.md) | Requirements Analyst, P02 | Produce measurable criteria and mark unresolved decisions. Proposed check: Give observable error behavior its own criterion when required by the story. |
| [security-review](../12-source-walkthrough/skills/security-review/SKILL.md) | Security Reviewer, P15 | Identify risks and defensive mitigations with evidence. Proposed check: Require a redacted citation when reviewing a changed data flow. |
| [test-execution](../12-source-walkthrough/skills/test-execution/SKILL.md) | Test Engineer, P12 | Collect exits and fresh reports bound to the inputs. Proposed check: Record the invocation ID in the evidence accompanying the required-suite report. |

The dedicated source walkthroughs include the actual source listings, every contract heading and one non-applied enhancement for each skill. [Skill engineering contract](../12-source-walkthrough/configuration/skills.md).

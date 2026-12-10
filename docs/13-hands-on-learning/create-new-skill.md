# Create a new skill and extend JUnit generation

**Teaching example only.** These proposals are not installed. Work in a disposable copy with operator-approved synthetic inputs if you later exercise them.

## New skill contract

Current source in [harness/workflows/handoffs.md](../../harness/workflows/handoffs.md):

````markdown
| P07, P11–P12 | [Testing](../../.github/agents/testing.agent.md) | Plan, criteria, approved paths and commands | 07, 08, 12 |
````

Proposed change:

````markdown
| P07, P11–P12 | Testing | Plan, criteria, approved paths, and optional reviewed API contract baseline | 07, 08, 12 including selected contract cases when applicable |
````

In the proposal add an `api-contract-testing` folder. The “Worked example — API contract testing” section contains the complete candidate. Keep matching metadata, eleven headings and the exact path. Link the new skill from Testing, require a real approved runner and record results under current evidence. A separate lab covers adding an explicit phase. [Skill development guide](../07-developer-guide/skill-development-guide.md)

- **Implement in the proposed change set**. Update Testing required skills, test plan and report applicability. Confirm current approval for any introduced command or endpoint.
- **Dependencies**. [Testing profile](../../.github/agents/testing.agent.md), [07](../../harness/templates/test-plan.md), [12](../../harness/templates/test-execution-report.md).
- **Validate**. Try discovery and explicit loading; exercise approved runner, missing runner and stale result.
- **Rollback**. Remove the caller reference and supporting artifact expectation without editing prior run evidence.

## Modify JUnit generation instructions

Current source in [harness/workflows/sdlc.md](../../harness/workflows/sdlc.md):

````markdown
| P11 JUnit generation | P10 COMPLETED and test edits approved | Add or update tests for the planned scenarios without weakening existing assertions. | COMPLETED with test symbols, files and 08 links. |
````

Proposed change:

````markdown
| P11 JUnit generation | P10 COMPLETED and test edits approved | Add or update tests for planned cases. For changed error contracts, identify one stable boundary assertion and preserve existing assertions. | COMPLETED with test symbols, files and 08 links. |
````

Update the actual Execution instructions block of [junit-generation](../../.github/skills/junit-generation/SKILL.md) and scoped [JUnit instructions](../../.github/instructions/junit.instructions.md) consistently. Before output, compare assertions with 07 and link every new test symbol to the right criterion. Validate discovered test names and fresh evidence at P12. Revert the P11/skill/scoped instruction contract together if incompatible with existing tests.

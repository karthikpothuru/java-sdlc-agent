# Modify instructions and add a specialist

**Teaching example only.** These proposals are not installed. Work in a disposable copy with operator-approved synthetic inputs if you later exercise them.

## Add a bounded compatibility specialist

Current source in [harness/workflows/handoffs.md](../../harness/workflows/handoffs.md):

````markdown
| P14 | [Code review](../../.github/agents/code-review.agent.md) | Current diff, design and test evidence | 13 |
````

Proposed change:

````markdown
| P14 | Code review, including optional read-only compatibility handoff | Current diff, reviewed API baseline, design and test evidence | 13 plus compatibility observations |
````

A proposed profile contract would contain:

````markdown
---
name: API Compatibility Reviewer
description: Compare changed endpoints with the approved interface baseline using read-only evidence.
---

# API Compatibility Reviewer
## Role and responsibilities
Compare current approved API changes against the documented baseline.
## Input contract
Use execution ID, phase P14, scope revision, current diff and approved interface baseline.
## Output contract
Return existing behavior, observed difference, severity and current-revision references for 13.
## Required skills
Use the existing code review skill and relevant reviewed interface conventions.
## Permitted tools
Use bounded source, diff and report reads only.
## Restrictions
Never write source, grant approval or advance workflow state.
## Completion and handoff
Return the observations and blocker disposition to the orchestrator for verification.
````

- **Implement in the proposed change set**. Add the new profile only in the proposed extension. Update P14 handoffs and the caller's context selection to send bounded interface files. Keep the orchestrator as writer.
- **Dependencies**. [Code Reviewer](../../.github/agents/code-review.agent.md), [P14](../../harness/workflows/sdlc.md), and [13](../../harness/templates/code-review-report.md).
- **Validate**. Verify native discovery or fallback role selection, a tool-denial case, actual interface differences and no concurrent state writers.
- **Rollback**. Restore the original P14 owner and role contract. Preserve existing reviewed evidence.

## Change branch naming

Current source in [configuration/project-config.md](../../configuration/project-config.md):

````markdown
| Branch | Approved naming policy and exact run branch at the gate |
````

Proposed change:

````markdown
| Branch | Approved policy: feature/<jira-key>-<approved-topic>. Supply the exact local branch and pinned base SHA at P08. |
````

- **Implement in the proposed change set**. Amend the Branch row and verify that P08 and the Git skill continue to require the exact local target. Do not rename existing branches or infer predecessor authorization.
- **Dependencies**. [Git skill](../../.github/skills/git-operations/SKILL.md), [branch approval](../../harness/policies/governance.md), [P08 and P09](../../harness/workflows/sdlc.md).
- **Validate**. Test a valid proposed name, forbidden ref and same-name branch at wrong SHA. Check valid earlier executions can be reconciled without rename.
- **Rollback**. Restore the reviewed naming rule for new proposals. Reconfirm approval where targets differ.

## Support a Python application

Current source in [harness/workflows/sdlc.md](../../harness/workflows/sdlc.md):

````markdown
| P10 Implementation | P09 COMPLETED and source gate valid | Implement approved changes and review interim diff against scope. | COMPLETED with diff inventory and criterion mapping in 15 and 08. |
````

Proposed change:

````markdown
| P10 Implementation | P09 COMPLETED and language-specific source gate valid | Select the reviewed Java or Python implementation role for the authorized modules; verify scoped diff. | COMPLETED with criterion mapping in 15 and 08. |
````

Companion proposed project setup and handoff changes:

````markdown
| Modules | Record language, owning team, and approved source/test paths for each module. |
| Build | For Java, retain the existing approved JDK and runner. For Python, identify the approved interpreter, environment, suite selectors, runner and current report path. |

| P10, P13 | Language-specific Development role | Scoped module, approved paths, design, current diff and observed failure | 15 and repair notes |
| P07, P11–P12 | Language-specific Testing role | Approved selectors, source/test conventions, runner and current evidence | 07, 08, 12 |
````

Keep role metadata stable for Java and link each new route to an actual reviewed profile and compatible procedure. A Python profile would use the existing Input/Output, Required skills, Permitted tools, Restrictions and Handoff sections with the new approved source/runner scope.

- **Implement in the proposed change set**. Keep the Java route intact. Add a reviewed Python profile and scoped guidance. Route P03 to the project's actual layout and runner, generalize test planning and P11/P12 contracts while preserving observed outcomes and gates. Set test selector, interpreter, fresh report path and permission model in approved project config. No new Copilot runtime is implied.
- **Dependencies**. [handoffs](../../harness/workflows/handoffs.md), [project setup](../../configuration/project-config.md), [existing Java route](../../.github/skills/java-development/SKILL.md), [verification](../../.github/skills/test-execution/SKILL.md), and 07/08/12.
- **Validate**. Validate a Python synthetic application on its real runner, failed/missing tests, approved file scope and Java regressions.
- **Rollback**. Remove the new routing rule, keep existing Java contracts and preserve any mixed-language evidence separately.

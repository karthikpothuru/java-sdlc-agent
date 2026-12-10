# Skills engineering

Skills are task-specific procedures. A compatible Copilot client may discover a skill by folder and metadata. The orchestrator still selects it based on the current phase and role, and can read it directly where discovery is unavailable. The applicable tool permissions, phase prerequisites and operator decisions govern effects.

A skill's `name` matches its folder and `description` states when it is relevant. The procedure supplies triggers, inputs, preconditions, tools, execution steps, outputs, verification, guardrails, failure and completion sections. The individual source walkthroughs below are the reference for these contracts. Keep metadata and linked callers aligned when updating a skill. [Package skill rules](../../harness/architecture/skills.md) · [Skill development guide](../07-developer-guide/skill-development-guide.md)

## Planning and approval

| Procedure | When | Owner |
|---|---|---|
| [jira-integration](../12-source-walkthrough/skills/jira-integration/SKILL.md) | P02 | Requirements Analyst |
| [requirements-analysis](../12-source-walkthrough/skills/requirements-analysis/SKILL.md) | P02 | Requirements Analyst |
| [repository-analysis](../12-source-walkthrough/skills/repository-analysis/SKILL.md) | P03 | Java Code Analyst |
| [impact-analysis](../12-source-walkthrough/skills/impact-analysis/SKILL.md) | P04 | Java Code Analyst |
| [high-level-design](../12-source-walkthrough/skills/high-level-design/SKILL.md) | P05 | Solution Architect |
| [low-level-design](../12-source-walkthrough/skills/low-level-design/SKILL.md) | P05 | Solution Architect |
| [implementation-planning](../12-source-walkthrough/skills/implementation-planning/SKILL.md) | P06 | Solution Architect |
| [git-operations](../12-source-walkthrough/skills/git-operations/SKILL.md) | P03 or P09 | Java Code Analyst / SDLC Orchestrator |

## Implementation and verification

| Procedure | When | Owner |
|---|---|---|
| [java-development](../12-source-walkthrough/skills/java-development/SKILL.md) | P10 and scoped P13 | Java Developer |
| [junit-generation](../12-source-walkthrough/skills/junit-generation/SKILL.md) | P11 | Test Engineer |
| [test-execution](../12-source-walkthrough/skills/test-execution/SKILL.md) | P12 | Test Engineer |
| [failure-analysis](../12-source-walkthrough/skills/failure-analysis/SKILL.md) | P13 or governed review/acceptance repair | Java Developer |
| [code-review](../12-source-walkthrough/skills/code-review/SKILL.md) | P14 | Code Reviewer |
| [security-review](../12-source-walkthrough/skills/security-review/SKILL.md) | P15 | Security Reviewer |
| [acceptance-validation](../12-source-walkthrough/skills/acceptance-validation/SKILL.md) | P16 | Evaluation Specialist |
| [agent-evaluation](../12-source-walkthrough/skills/agent-evaluation/SKILL.md) | P17 | Evaluation Specialist |
| [execution-reporting](../12-source-walkthrough/skills/execution-reporting/SKILL.md) | P18 or interim | Reporting Specialist |

## Lifecycle and recovery

| Procedure | When | Owner |
|---|---|---|
| [memory-management](../12-source-walkthrough/skills/memory-management/SKILL.md) | start, boundaries, pause and resume | SDLC Orchestrator |
| [context-assembly](../12-source-walkthrough/skills/context-assembly/SKILL.md) | phase entry and resume | SDLC Orchestrator |
| [checkpoint-management](../12-source-walkthrough/skills/checkpoint-management/SKILL.md) | all phase boundaries | SDLC Orchestrator |
| [execution-recovery](../12-source-walkthrough/skills/execution-recovery/SKILL.md) | fresh chat or interrupted effect | SDLC Orchestrator |

A prompt starts a request, a profile supplies role instructions, a workflow defines eligibility, and a skill describes a procedure. A tool performs an action only under actual permissions. Follow the [implementation guide](../11-implementation-reference/05-skills-implementation.md) for selection and example outputs.

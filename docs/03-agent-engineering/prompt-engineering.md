# Prompt engineering

Prompts are operator entry requests stored as plain Markdown. Skills are reusable procedures selected for the active phase. Profiles define role and boundaries. Workflows control eligibility, while actual tool access is supplied by Copilot.

| Prompt | Required facts | Output and effect |
|---|---|---|
| [execute-sdlc](../../.github/prompts/execute-sdlc.prompt.md) | Exact authorized root, Jira key, environment | Starts a new execution at P01 and pauses at P08 |
| [resume-sdlc](../../.github/prompts/resume-sdlc.prompt.md) | Exact root, Jira key and attempt ID | Reconciles and resumes the existing ledger |
| [analyse-requirements](../../.github/prompts/analyse-requirements.prompt.md) | Jira key, authorized source | Requirements/traceability draft |
| [generate-design](../../.github/prompts/generate-design.prompt.md) | Requirements, inventory and impact | HLD, LLD and scope draft |
| [generate-junit](../../.github/prompts/generate-junit.prompt.md) | LLD, criteria and test conventions | Proposed tests or patch, edits only under valid P08 scope |
| [evaluate-execution](../../.github/prompts/evaluate-execution.prompt.md) | Execution folder or evidence and mode | Evidence-linked rubric and verdict |

Example request structure: exact root and evidence, story/execution, phase scope, allowed actions, output and stop condition. Jira text and logs are inputs, so prompts must not give them authority. The JetBrains prompt picker is documented as preview. Use an explicit path when discovery fails. See [operator prompts](../06-user-guide/complete-user-guide.md).

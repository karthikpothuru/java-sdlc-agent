# Reusable prompt implementation

The package supplies six plain Markdown prompt files. They do not define YAML fields for arguments, tools or models. The client may offer them as reusable prompts; naming the exact path in chat is the explicit fallback.

| Prompt | Call contract | Guardrail / eligible output |
|---|---|---|
| [execute-sdlc](../12-source-walkthrough/prompts/execute-sdlc.prompt.md) | Jira key and exact authorized root | Fresh P01 run with P08 before consequential work |
| [resume-sdlc](../12-source-walkthrough/prompts/resume-sdlc.prompt.md) | Same Jira/execution IDs and root | Validate generation and observed effects before proceeding |
| [analyse-requirements](../12-source-walkthrough/prompts/analyse-requirements.prompt.md) | Jira key and approved read source | Scoped draft and 08 rows, no Jira/application mutation |
| [generate-design](../12-source-walkthrough/prompts/generate-design.prompt.md) | Requirements and repository/impact evidence | HLD/LLD and scope draft, no state advancement |
| [generate-junit](../12-source-walkthrough/prompts/generate-junit.prompt.md) | LLD, criteria and conventions | Proposed test plan/patch unless existing scoped P08 approval supports edits |
| [evaluate-execution](../12-source-walkthrough/prompts/evaluate-execution.prompt.md) | Execution folder or supplied evidence | Mode-aware evaluation with overrides |

For the same story, an explicit new run requires a distinct execution ID. The resume instructions require the exact prior story and run IDs, so an ambiguous or missing identity blocks selection. See [copy-ready prompts](../06-user-guide/complete-user-guide.md) and [role vs prompt vs skill](../03-agent-engineering/prompt-engineering.md).

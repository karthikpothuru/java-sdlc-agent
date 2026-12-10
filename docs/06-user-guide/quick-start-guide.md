# Quick start

Open the authorized Java checkout in IntelliJ, start Copilot Chat in Agent mode, select **SDLC Orchestrator** where available and choose an approved model. The slash picker may offer `/execute-sdlc`. Use this explicit fallback on compatible or stock Agent mode. [GitHub Agent mode](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode?tool=jetbrains) · [Prompt files](https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide?tool=jetbrains)

~~~text
Start a rehearsal SDLC execution in STEP_BY_STEP mode for SDLC-101. The authorized canonical Git root is <verified absolute root>. Read .github/prompts/execute-sdlc.prompt.md and pin this root before any file operation. Use approved base refs/heads/main and the supplied sanitized Jira export. Confirm configured JDK, permitted paths, commands and artifact location. Pause at P08 for my scoped decisions.
~~~

Expect P01 tool/config evidence, then requirements, inventory, impact, design and plans. Keep the execution ID. Review the artifact package at P08, name approvals by exact branch/base, revision, paths and commands, then observe the diff and P12 reports. Read 08 for acceptance, 16 for evaluation and 17 for final disposition. See [full operator guide](complete-user-guide.md) and [artifact reading guide](artifact-reading-guide.md).

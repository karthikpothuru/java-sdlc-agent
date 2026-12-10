# Runtime compatibility

Documentation checked 2026-12-08. Availability varies by build, selected harness and organization policy. Validate discovery in the installed client before relying on a capability.

| Feature | IntelliJ / Copilot | VS Code / Copilot | Codex |
|---|---|---|---|
| Agentic Java edits and terminal | Native Agent mode with tool approvals | Native Agent mode with harness-specific tools | Native tools and permission model |
| Custom agent profiles | Preview, `.github/agents/*.agent.md` | Native with harness-specific fields | Read Copilot profiles as Markdown. Native custom agents use Codex configuration. |
| Repository instructions | Preview documented for `.github/copilot-instructions.md` | Native | Native `AGENTS.md` |
| Scoped instructions | GitHub documents path-specific Copilot Chat instructions. Verify matching in the installed plugin and use the repository's explicit references if discovery is unverified. | Native `.github/instructions/*.instructions.md` with harness-specific matching | Refer to files explicitly or use directory-scoped `AGENTS.md` |
| Reusable prompts | Preview, `.github/prompts/*.prompt.md` | GitHub lists support. Current VS Code docs limit standalone prompt-file loading to the Local harness. Use chat instructions in other harnesses. | Reference prompt Markdown in chat or adapt as a native skill |
| Skills | Preview, `.github/skills/*/SKILL.md` | Native with harness-specific discovery | Native Codex skills, manual links for bundled Copilot directory |
| Subagents | Preview. Use sequential roles unless native use is authorized and observed. | Native with harness-specific tools | Native subagents subject to permissions and user guidance |
| Hooks | Unsupported according to GitHub matrix. Use manual checkpoints and runtime controls. | Preview lifecycle hooks with trust and policy requirements | Native Codex hooks use separate configuration |
| MCP | Native, admin policy and IDE settings | Native with harness-appropriate configuration | Native, separate configuration |

Verified sources for Copilot: [GitHub customization matrix](https://docs.github.com/en/copilot/reference/customization-cheat-sheet), [JetBrains repository instructions and prompts](https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide?tool=jetbrains), [JetBrains custom agents](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-custom-agents?tool=jetbrains), [JetBrains subagents](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-subagents?tool=jetbrains), [VS Code agent-file and harness differences](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference).

Codex conventions: [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents), [skills](https://learn.chatgpt.com/docs/build-skills), [advanced configuration including hooks](https://developers.openai.com/codex/config-advanced#hooks), [MCP](https://developers.openai.com/codex/mcp).

The supported SDLC runtime for this package is GitHub Copilot in IntelliJ. The other columns describe portability. Published support and observed behavior on this package's baseline are separate. [GitHub's instruction support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support#jetbrains-ides) · [Sandbox check](../tests/runtime-checklist.md)

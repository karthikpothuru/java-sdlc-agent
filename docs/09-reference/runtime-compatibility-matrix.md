# Runtime compatibility matrix

| Feature | IntelliJ / Copilot | Alternative surfaces |
|---|---|---|
| Agent mode and tools | Baseline; installed permissions apply | VS Code Copilot and Codex have separate host/permission models |
| Custom agents, skills, prompt and instructions discovery | GitHub lists JetBrains support in preview. Confirm actual client references. Explicit paths work as the documented fallback where tools permit. | VS Code support varies by harness. Codex can reference workspace Markdown with its own configuration. |
| Native subagents | Preview with authorization and verified restrictions required. Sequential fallback is the baseline here. | Platform-specific tool and permission restrictions |
| Scoped instructions | GitHub documents path-specific instructions for JetBrains Copilot Chat. The package uses explicit references when installed-client matching is unverified. | VS Code matching is host-specific |
| Hooks | GitHub lists JetBrains unsupported | Other surfaces vary. No package hook assumed. |
| MCP | Native configuration under admin policy | Separate client config and tool scopes. |
| Actual run evidence | IntelliJ 2026.2.4, Copilot 1.22.0-261 in the documented bounded trial | No equivalent certification claimed for other IDEs/runtimes |

See the [package compatibility notes](../compatibility.md) and [observed baseline](../../artifacts/phase4-live-validation-20261208.md). Feature availability varies by host and version. [GitHub customization matrix](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) · [JetBrains path-specific instruction support](https://docs.github.com/en/copilot/reference/custom-instructions-support#jetbrains-ides) · [JetBrains plugin releases](https://plugins.jetbrains.com/plugin/17718-github-copilot/versions)

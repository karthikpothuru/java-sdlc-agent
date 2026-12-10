# Install in a Java repository

## Workspace setup on Windows 11

1. Open the authorized Git repository root in IntelliJ IDEA. Install or enable the enterprise-approved GitHub Copilot plugin and sign in through the IDE. Verify the Git executable, project JDK and repository wrapper.
2. Copy `.github/agents`, `.github/skills`, `.github/instructions`, `.github/prompts`, `harness` and `configuration` into their matching repository-root paths. Merge `.github/copilot-instructions.md` and `.gitignore` with existing files. Merge `AGENTS.md` if your team uses it. Preserve existing policies and ask the repository owner to resolve contradictions.
3. Ensure artifacts and `configuration/*.local.md` are ignored and no run artifacts are already tracked. Keep operator settings in nonsecret local Markdown or supply them in chat. See the [project configuration](../configuration/project-config.md).
4. Ensure the account has Copilot entitlement, Agent mode and the approved model. The admin must enable MCP if Jira access requires it. The operator needs access to the authorized repository and sandbox resources. Keep command and external tool approval enabled, disable blanket approvals, and avoid persistent unconditional approvals.
5. In GitHub Copilot Chat click the settings icon and open **Customizations**, then choose **Workspace**. Confirm the profiles, skills, repository instructions and prompts are present. To inspect a profile from Chat, choose **Configure Agents…** in the agents dropdown and go to **Chat Agents → Workspace**. Verify `.github/copilot-instructions.md` appears in Copilot response references for a scoped probe. [GitHub custom agents for JetBrains](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-custom-agents?tool=jetbrains), [customizations editor](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)
6. Inspect available tools in the Chat panel. For actual specialist restrictions, use the agent profile **Configure Tools…** dialog and select tools the installed client exposes. Profiles omit tool aliases so site-specific capabilities can be discovered. GitHub documents that an omitted list grants all available profile tools. Apply local and organization restrictions before enabling native delegation. Disable subagents when read-only tool scope cannot be enforced. If enabled and testable, prefer native delegation only for isolated read-only phases. [GitHub agent tools](https://docs.github.com/en/copilot/reference/custom-agents-configuration), [JetBrains subagents](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-subagents?tool=jetbrains)

## Approved Jira MCP

ENTERPRISE_STRICT is the default. Confirm read-only Jira identity and independently enforced MCP read permissions. For a personal nonproduction installation, use a trusted expiring [risk decision](../harness/templates/jira-profile-authorization.md) and the exact authorized live scope. Host tool restrictions remain preferred and IDE consent remains enabled. See the [profile policy](../harness/policies/governance-profiles.md).

When updating an installed harness, verify the clean branch and pinned base, then update only package files using the mapping above. Preserve application files and ignored historical runs. Verify the installed Markdown and refresh the file inventory and source/installed fingerprints before committing the documentation-only update locally.

ENTERPRISE_STRICT is the default. Confirm read-only Jira identity and independently enforced MCP read permissions. For a personal nonproduction installation, use a trusted expiring [risk decision](../harness/templates/jira-profile-authorization.md) and the exact authorized live scope. Host tool restrictions remain preferred and IDE consent remains enabled. See the [profile policy](../harness/policies/governance-profiles.md).

When updating an installed harness, verify the clean branch and pinned base, then update only package files using the mapping above. Preserve application files and ignored historical runs. Verify the installed Markdown and refresh the file inventory and source/installed fingerprints before committing the documentation-only update locally.

Follow the [Atlassian Jira MCP and live qualification guide](jira-mcp.md) for client-specific config, OAuth and sandbox verification.

## Launch

Open **GitHub Copilot Chat** from the right tool window. At the bottom use the agents picker, select **Agent** for a stock session or select **SDLC Orchestrator** as the custom agent driving the session. Choose an approved Claude or OpenAI model from the model picker. Type `/execute-sdlc` and add the Jira key when that entry is available. Otherwise send:

> Start SDLC execution for JIRA-123. Read .github/prompts/execute-sdlc.prompt.md and follow its workflow in STEP_BY_STEP mode.

Use the stock Agent fallback if the custom picker is unavailable. Supply the authorized repo/base, branch intent, build and data policy where needed. For an explicitly authorized sandbox, use the AUTONOMOUS invocation in the Jira MCP guide. Confirm terminal commands individually as prompted. The business approval recorded by the SDLC workflow is separate from IDE consent. [GitHub Agent mode](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode?tool=jetbrains), [GitHub prompt files in JetBrains](https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide?tool=jetbrains)

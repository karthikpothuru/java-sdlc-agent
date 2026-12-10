# Tool and MCP implementation

````markdown
# Tool configuration

Inventory IDE tools on each installation. Allow workspace read/search, scope-limited editing, approved PowerShell and Jira issue/dependency reads. Configure Jira through the IDE's MCP settings using the approved server and organization-managed authentication. Confirm the signed-in Jira resource and read scopes. Disable Jira mutation tools and broad tool approvals for SDLC work. Specify observed tool names in an approved `tool-config.local.md` if useful. The Markdown profile tool contracts are behavioral unless runtime enforcement is configured in the IDE.

A failed live MCP retrieval blocks P02. An explicitly authorized sanitized export is available for a separate rehearsal. Use the [client setup and OAuth guide](../docs/jira-mcp.md) and the [read-only procedure](../harness/workflows/jira-retrieval.md).
````

| Tool boundary | Source of authority | Expected independent observation |
|---|---|---|
| Workspace read, search, edit | Git-root verification and approved path; editor/OS/tool permissions | Actual resolved path and bounded result |
| Git and terminal | Configured capability plus trusted approved action, target and clean initial status for branch creation | Branch/HEAD/status/ref effect or actual error |
| Maven/Gradle and JUnit | Inspected project, approved command/runner/local policy | Exit, relevant suite, report freshness, revision and required coverage |
| Jira MCP | Compatible host registration, organization policy, approved read scope and tenant | Authorized issue/dependency facts. Record source and timestamp. Block when unavailable. Run a separate explicitly authorized export rehearsal if needed. |

The package ships no active `.github/mcp.json`. The only JSON example is the placeholder `servers.jira-read.url` shape in the installation guidance. `servers` maps names to connection settings; `jira-read` is an alias; `url` is a placeholder for an administrator-approved endpoint. Authentication remains in the approved client/provider. Do not turn documentation placeholders into an active integration or copy secret-bearing local files.

[Installation and JSON example source](../12-source-walkthrough/configuration/installation.md) · [Tool probe source](../12-source-walkthrough/configuration/capabilities.md) · [Official Copilot MCP setup](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/extend-copilot-with-mcp?tool=jetbrains).

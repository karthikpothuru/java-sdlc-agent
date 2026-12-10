# Tool configuration

Inventory IDE tools on each installation. Allow workspace read/search, scope-limited editing, approved PowerShell and Jira issue/dependency reads. Configure Jira through the IDE's MCP settings using the approved server and organization-managed authentication. Confirm the signed-in Jira resource and access class under the [governance profile](../harness/policies/governance-profiles.md). Disable Jira mutation tools and broad tool approvals for SDLC work. Specify observed tool names in an approved `tool-config.local.md` if useful. The Markdown profile tool contracts are behavioral unless runtime enforcement is configured in the IDE.

A failed live MCP retrieval blocks P02. An explicitly authorized sanitized export is available for a separate rehearsal. Use the [client setup and OAuth guide](../docs/jira-mcp.md) and the [read-only procedure](../harness/workflows/jira-retrieval.md).

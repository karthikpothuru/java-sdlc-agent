# Configuration reference

| Contract or path | Required fields | Authority and validation |
|---|---|---|
| [Project](../../configuration/project-config.md) | Authorized root and repo identity, fully qualified base, branch policy, allowed modules, Jira source, JDK/build/suites, retention and repair maximum | Reviewed local override or operator input. Conflict blocks. |
| [Environment](../../configuration/environment-config.md) | Versions, enabled model, Git/JDK/wrappers, discovery and observed tools | Inspect actual client and workspace. Record unknowns. |
| [Tools](../../configuration/tool-config.md) | Native read/search/edit, approved PowerShell, Jira read tools and fallback | Inventory actual aliases and organization policy. Disable mutation in Jira. |
| [Ignore rules](../../.gitignore) | Ignored run artifacts, local config overrides and workspace MCP file | Verify with Git; ignore is separate from access rights. |

Example operator settings: pin `refs/heads/main`, approve one feature branch at a named SHA, select project JDK 17, and approve exact focused/full runner commands. `project-config.local.md` and `tool-config.local.md` are optional local input examples mentioned in the contracts. They are not shipped config files. See [P01 configuration checks](../../harness/tools/capabilities.md).

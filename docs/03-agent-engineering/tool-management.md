# Tool and MCP management

```mermaid
flowchart LR
  C[Copilot tool bridge] --> W[Workspace read, search and edit]
  C --> P[Approved PowerShell]
  P --> G[Git and build runner]
  G --> J[JUnit and report files]
  C --> M[Approved MCP server]
  M --> Jira[Jira read scopes]
  E[Verified evidence] --> O[SDLC Orchestrator]
  W --> E
  J --> E
  Jira --> E
```

Tool exposure is a technical capability. The orchestrator checks applicable approval and actual prerequisites before using it.

| Tool / provider | Config and identity | Invoking role, input and result | Guardrail, failure and evidence |
|---|---|---|---|
| IntelliJ and Copilot native file tools | Authorized open worktree, entitled account and tool permissions | Orchestrator and role use absolute resolved paths and scoped edit instructions to obtain file content/diff | Stop on ambiguous root or denied tool. Bounded file work observed. |
| Jira via MCP | Approved integration, organization-managed server authentication and Jira read scopes | Requirements Analyst submits validated key/project and receives issue/linked context | Sanitize, verify tenant, exclude mutation. Use approved export on denial/outage. Live MCP unverified. |
| Git / approved PowerShell | Local installed tools, pinned root and approved exact ref/commands | Orchestrator with git skill verifies or creates branch. Code Analyst inspects. Output includes branch/HEAD/status. | Clean index/worktree for first branch creation. No implicit fetch, stash or overwrite. Historical evidence exists. |
| Maven or Gradle | Approved wrapper/task, trusted repository, JDK and artifact access | Test Engineer invokes configured commands and reads exit/report | Inspect scripts, use intent and fresh evidence, classify failure. Maven live, Gradle unverified here. |
| JUnit | Project test dependency, suite filters and Surefire/Failsafe/Gradle report locations | Test Engineer maps planned test IDs to observed counts | A stale, absent or partial report cannot prove success. Focused suite observed. |
| Quality and security tools | Optional configured command/provider requiring permission and evidence contract | Review roles currently use defensive inspection. Additional scanner output would enter approved verification. | No built-in SonarQube or scanner integration. Handle findings and false negatives separately. |
| Other MCP server | Administrator approval, native registration and least-privilege identity | Load only tools needed for the active step | Verify test tenant, denial and read/write scopes. No blanket tool approvals. |

P01 inventories actual tools and records available, denied or pending. For an integration, define scope, input/output and fallback in [tool config](../../configuration/tool-config.md), use safe registration from [MCP setup](../06-user-guide/jira-mcp-configuration.md), and verify an authorized synthetic call. See [capability checks](../../harness/tools/capabilities.md).

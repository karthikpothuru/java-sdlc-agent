# Troubleshooting

For OAuth, site resolution, permission errors and Jira refresh, see [Jira MCP troubleshooting](jira-mcp.md#troubleshooting-and-maintenance).

| Symptom | Diagnostic and action |
|---|---|
| Agent or prompt missing | Confirm project root, filenames, plugin entitlement and workspace customizations. Use stock Agent mode with an explicit prompt file path. |
| Skills or scoped instructions absent | Read the targeted files directly and confirm they are referenced in the response. |
| Jira authorization failure | Compare approved tenant and read scopes with tool inventory. Use an approved export or stop at P02. |
| MCP shows write tools | Disable the tools and ask the administrator to enforce a read-only identity and project scopes. |
| Build can't discover JUnit tests | Compare configured module/test filters, framework and fresh report locations to the test plan. |
| Branch dirty, missing or colliding | Preserve local work and use the [resume procedure](../harness/recovery/resume.md) before changing branches. |
| State disagrees with Git or reports | Stop, match pending intents to postconditions, and reopen dependent phases with invalidated evidence. |
| Native subagent absent or overly broad | Use sequential role contracts and record mode in the handoff. |

## Limitations and possible extensions

Markdown cannot guarantee permissions, telemetry capture, atomic writes, concurrency control, automatic persistence, deterministic transitions, context retention or model adherence. Effectiveness depends on enabled tools and model behavior. Run artifacts default to an ignored local directory. Enterprise enforcement can add managed tool allowlists, audit collection and protected storage. Version compatibility and fallback workload should be checked after plugin updates. See [memory limitations](../harness/memory/model.md#limitations), [compatibility](compatibility.md) and [governance](../harness/policies/governance.md).

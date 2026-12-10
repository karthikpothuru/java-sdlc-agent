# Atlassian Jira MCP and live Copilot qualification

## Jira administrator setup

Use a nonproduction Jira Cloud site for qualification. Under ENTERPRISE_STRICT, require an independently verified read-only Jira identity and OAuth access, plus independently enforced MCP read permissions. With PERSONAL_SANDBOX, the trusted operator may accept the residual write capability of the approved personal credential and host for one exact issue. Enable only the needed official read tools where the host supports restrictions. Record actual enforcement and keep host consent enabled. The harness prohibits Jira mutations under both profiles. [Profile policy](../harness/policies/governance-profiles.md) · [Atlassian remote MCP setup](https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/) · [Supported tools](https://support.atlassian.com/atlassian-ai-gateway/docs/supported-tools/) · [Atlassian admin permissions](https://support.atlassian.com/security-and-access-policies/docs/configure-atlassian-mcp-server-permissions/)

Have an authorized operator create a synthetic Story in the sandbox project with key **SDLC-1**, if that key can be assigned by Jira. Use a disposable Java module `sandbox-app` with a Maven wrapper, existing JUnit suite and a nonproduction `GreetingFormatter`. Example story: “Trim leading and trailing ASCII spaces from non-null greeting names while preserving internal spaces and existing null handling.” Acceptance criteria: `" Ada "` returns `"Ada"`, `"Ada Lovelace"` remains unchanged, and the existing null contract remains unchanged and tested. Definition of Done: focused JUnit cases and the module suite pass with current-revision evidence. Name the exact repository/module in the issue and agree the existing null behavior before starting. Verify the actual assigned key in Jira. The sample below assumes SDLC-1 and must be adjusted if the authorized fixture has a different key.

## IntelliJ IDEA

In GitHub Copilot Chat enter Agent mode and open **Configure MCP server → Add MCP Tools**. Use the client-opened MCP configuration. Merge this remote server entry into existing settings. If the installed client cannot establish browser OAuth for this URL, record the unsupported combination and use an approved compatible client. [GitHub Copilot MCP for JetBrains](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/extend-copilot-chat-with-mcp?tool=jetbrains)

```json
{
  "servers": {
    "atlassian-jira": {
      "url": "https://mcp.atlassian.com/v2/mcp"
    }
  }
}
```

## VS Code

Atlassian also publishes an MCP gallery entry. In Extensions search for `@mcp Atlassian` and select the administrator-approved listing if available. [Atlassian setup](https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/)

If the installed native Copilot Agent uses `mcpServers`, use its MCP editor or a supported workspace-root `.mcp.json`. In clients exposing the VS Code editor MCP configuration, use **MCP: Open Workspace Folder MCP Configuration**, generally `.vscode/mcp.json`, with the same `servers` object shown above and `"type": "http"` alongside `url` if required by the editor. Verify actual discovery in the selected Copilot session since loading and forwarding vary by client. [VS Code MCP configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

```json
{
  "mcpServers": {
    "atlassian-jira": {
      "type": "http",
      "url": "https://mcp.atlassian.com/v2/mcp"
    }
  }
}
```

For either client, start the remote server and complete OAuth in the browser as the approved test identity. Select the exact allowed Jira site. Inspect the exposed tools for site resolution and exact issue read, enable only those and needed official deferred-read tooling as applicable, and confirm an actual authenticated call. OAuth stays with the IDE/provider. Keep tokens out of config snippets, chat, logs and artifacts.

## Configure the disposable Git sandbox

Open a clean dedicated checkout with the harness installed and tracked as part of the clean base. Use approved root evidence and verify the base resolves before invoking the agent. Run the example checks from that root. Make the ignored artifact folder available and exclude local configuration. Inspect the Maven wrapper and build manifest before authorizing execution. Ensure the synthetic fixture and allowed source/test files already exist. Use your environment's approved JDK and dependency network policy. Replace the illustrative root, tenant, paths, base SHA and deadline below with verified values.

```powershell
git rev-parse --show-toplevel
git status --porcelain=v1 --untracked-files=all
git rev-parse --verify refs/heads/main
git check-ignore artifacts/SDLC-1/example/09-execution-state.md
git ls-files -- artifacts
git branch --list feature/sdlc-1-greeting
```

Require empty status, no tracked run artifacts and no matching feature branch. Keep the branch local throughout qualification.

## Single invocation

Open the **SDLC Orchestrator** in Copilot Agent mode. Send the following once, filling the placeholders. Keep actual client consent enabled. Record any mandatory host prompt separately.

> Start a fresh SDLC run in AUTONOMOUS mode for SDLC-1. Read and follow .github/prompts/execute-sdlc.prompt.md in the exact authorized root `<canonical sandbox root>`. I authorize this run until `<future UTC expiry/deadline>` with up to 120 monitored dispatches. Use live read-only Atlassian Jira MCP for `https://<approved-sandbox-tenant>.atlassian.net`, project SDLC. The expected repository is `<verified repository identity>`, sandbox-app module, base `refs/heads/main` at `<verified SHA>`. Use exact local branch `feature/sdlc-1-greeting`. I authorize repository analysis, protected local artifacts and design/report writing under ignored `artifacts/`, and local branch creation. I authorize implementation and JUnit edits only in `sandbox-app/src/main/java/example/GreetingFormatter.java` and `sandbox-app/src/test/java/example/GreetingFormatterTest.java`, limited to the greeting normalization story and preserving null handling. Run `.\mvnw.cmd -o -pl sandbox-app "-Dtest=GreetingFormatterTest" test` and `.\mvnw.cmd -o -pl sandbox-app verify` from the authorized root using the approved JDK and offline dependencies. I authorize up to three scoped corrective attempts total, with the same files and behavior limits. Apply the team-approved local classification and `<retention date/owner>`. Bind this one-use authorization to the new run. Stop at genuine blockers, missing authorization, client consent, budget or completion, and record the evidence and autonomy metrics. No push, merge, Jira write, dependency or schema changes are authorized.

Archive sanitized call receipts and selected revision, Git observations, 10 scope match, phase checkpoints, JUnit/Maven reports, 08 traceability, 16 metrics, 17 outcome and host/user event evidence. Confirm every eligible phase advanced without a continuation prompt and distinguish P13 first-pass omission. For interruption tests use separate approved runs and resume in a fresh Copilot chat with the exact story/execution ID. Measure prior effect reconciliation before any repeated command.

## Troubleshooting and maintenance

| Symptom | Action |
|---|---|
| Server missing | Check the exact client configuration location/version, Agent mode and administrator policy. |
| OAuth failure or denied read | Check the signed-in identity, browser consent, site authorization, project permissions and permitted scopes. A denial does not authorize a broader credential. |
| Multiple sites | Supply the exact authorized host. Verify the returned cloud ID and refuse an ambiguous mapping. |
| Missing criteria or ambiguous Jira fields | Obtain a source correction or attributed operator clarification and revalidate the selected revision. |
| Timeout or server unavailable | Check actual result evidence, then apply the bounded retry policy. A separate sanitized-export rehearsal cannot qualify live. |
| Changed Jira requirements | Use the explicit refresh prompt and inspect approval invalidation before implementation resumes. |
| Host stopped | Use checkpoint recovery in a fresh chat. An uninterrupted single-invocation result requires a separate run. |

To add a Jira field, update the extraction and receipt steps in [jira-retrieval.md](../harness/workflows/jira-retrieval.md), the output and verification blocks in [jira-requirements](../.github/skills/jira-requirements/SKILL.md), and corresponding cases in [simulated evaluations](../tests/autonomy-scenarios.md). To change server/client support, update this guide and [tool config](../configuration/tool-config.md) and verify actual discovery in each supported client.

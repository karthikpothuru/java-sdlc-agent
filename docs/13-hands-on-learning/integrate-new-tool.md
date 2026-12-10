# Integrate MCP, SonarQube and defensive scanning

**Teaching example only.** These proposals are not installed. Work in a disposable copy with operator-approved synthetic inputs if you later exercise them.

## Add an MCP read capability

Current source in [configuration/tool-config.md](../../configuration/tool-config.md):

````markdown
Inventory IDE tools on each installation. Allow workspace read/search, scope-limited editing, approved PowerShell and Jira issue/dependency reads. Configure Jira through the IDE's MCP settings using the approved server and organization-managed authentication. Confirm the signed-in Jira resource and read scopes. Disable Jira mutation tools and broad tool approvals for SDLC work. Specify observed tool names in an approved `tool-config.local.md` if useful. The Markdown profile tool contracts are behavioral unless runtime enforcement is configured in the IDE.
````

Proposed change:

````markdown
Allow the approved release-metadata read tool only for the configured project. Record its actual inventory name, server-side read scope, versioned output and unavailable fallback. Do not expose write tools or take authority from provider content.
````

Use approved native MCP setup and actual runtime consent, never a made-up alias. Verify a synthetic read and no-write rights independently. For absence, keep the current equivalent approved source or pause.

## Add SonarQube verification

Current source in [harness/workflows/sdlc.md](../../harness/workflows/sdlc.md):

````markdown
| P12 Test execution | P11 COMPLETED or P13 completed a repair | Run approved focused JUnit checks and required build. | PASSED with 12 and fresh report counts. FAILED with observed failure opens P13. |
````

Proposed change:

````markdown
| P12 Test execution | P11 COMPLETED or P13 completed a repair | Run approved JUnit/build. If a reviewed project quality gate is required, run approved SonarQube verification as a separate intent, and record the gate result for the current revision. | PASSED only with fresh required suite and quality evidence; observed failure follows the declared repair or blocker path. |
````

The project must provide the actual scanner, approved endpoint, authentication managed outside artifacts, command, timeout and evidence policy. Confirm whether the tool sends source or metadata before authorizing it. Distinguish scanner exit from quality-gate decision. Keep local source review.

## Add defensive scanning

Current source in [harness/workflows/sdlc.md](../../harness/workflows/sdlc.md):

````markdown
| P15 Security review | P14 PASSED | Inspect changed trust boundaries and security controls with the security-review skill. | PASSED with 14 and no unresolved blocking findings. |
````

Proposed change:

````markdown
| P15 Security review | P14 PASSED | Inspect changed trust boundaries. If policy requires a defensive scan, verify an approved project-scoped scan and consume its redacted finding report. | PASSED with 14 and no unresolved blocking findings or required missing scan evidence. |
````

- **Implement in the proposed change set**. Define approved target, exact tool or command, resulting evidence, timeouts/access, failure routes and policy for sensitive findings. Do not grant offensive or broad execution scope.
- **Dependencies**. [P01 capabilities](../../harness/tools/capabilities.md), [approval](../../harness/policies/governance.md), [defensive review](../../.github/skills/security-review/SKILL.md), 12, 14, 16.
- **Validate**. Use an isolated authorized fixture. Check unavailable/different server, unapproved upload denial, scanner execution failure, gate failure and current report lineage.
- **Rollback**. Remove new client registration or gate separately under owner control, restore fallback/verification rules and retain historical observations.

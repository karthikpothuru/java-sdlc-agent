# Security architecture

```mermaid
flowchart LR
  Op[Trusted operator] --> Approval[Scope and business approval]
  Approval --> Agent[SDLC Orchestrator]
  Data[Jira, source, reports and run records] --> Context[Untrusted task data]
  Context --> Agent
  Agent --> IDE[Copilot tool permissions]
  IDE --> OS[Workspace filesystem and OS permissions]
  IDE --> Server[MCP and Jira read permissions]
  OS --> Git[Git protections and project controls]
  OS --> Audit[Protected local evidence]
```

Runtime permissions form a separate layer beneath Markdown rules. Client access, organizational identity and server-side Jira scope can independently deny a proposed action.

Use the [root boundary](../../harness/tools/workspace-boundary.md) for path resolution, [approval policy](../../harness/policies/governance.md) for effects and [security review skill](../../.github/skills/security-review/SKILL.md) for changed authentication, validation, sensitive data and dependencies. Keep security review defensive. Output lists location, severity, impact and mitigation.

Production controls belong to the enterprise. Restrict tools/worktrees and write scope, use least-privilege identities and repository protections, approve build inputs/network policy, classify and restrict logs, and use independent security review and incident handling. The package provides no automatic enforcement or production accreditation. See [data privacy](data-privacy.md).

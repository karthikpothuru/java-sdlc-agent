# Enterprise architecture

The enterprise boundary separates a human operator, the IDE and Copilot service, and project systems with independent authorization. The operator owns business scope and approves changes. Jira ownership, identity, repository protection and data classification remain with organizational owners.

```mermaid
flowchart LR
  Operator[Operator and approver] --> IDE[IntelliJ IDEA]
  IDE --> Copilot[GitHub Copilot]
  Copilot --> Model[Enterprise enabled model]
  IDE --> Repo[Authorized Java worktree]
  Copilot --> Jira[Approved Jira read connector]
  Repo --> Build[Git and verification tools]
  Repo --> Artifacts[Protected local run artifacts]
```

The IDE anchors the target worktree. The Jira connector and model are separate trust boundaries. Run artifacts live inside the approved repository workspace.

| Boundary | Governing contract |
|---|---|
| Actor, action and external destination | [Governance rules](../../harness/policies/governance.md) |
| Root and tool path | [Workspace boundary](../../harness/tools/workspace-boundary.md) |
| Jira identity and consent | [Tool configuration](../../configuration/tool-config.md) |
| Retention and access | [Memory model](../../harness/memory/model.md) |

Enterprise adoption requires runtime filesystem restrictions where available, scoped Jira identity, repository protections and independent review. A prior sandbox chat reported an out-of-root read, showing the difference between an instruction and a runtime security boundary. See [security architecture](../04-governance/security-architecture.md).

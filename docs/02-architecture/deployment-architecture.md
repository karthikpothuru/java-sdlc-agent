# Deployment architecture

```mermaid
flowchart TD
  Source[Markdown package] --> Workspace[Target Java repository workspace]
  Workspace --> Copilot[Copilot plugin in IntelliJ]
  Copilot --> Service[Copilot model service]
  Copilot --> Jira[Approved external Jira MCP]
  Workspace --> Local[Ignored run storage]
  Workspace --> Build[Local JDK and project build runner]
```

Install the repository package as workspace files. The IDE plugin, model service and Jira integration are provisioned separately under organizational controls.

Merge `.github`, `harness` and `configuration` into the target root and preserve existing instructions and ignores. Commit reviewed shareable contracts through normal repository review. Keep local overrides and run artifacts out of version control. Provision model access, tool policy and Jira identity separately. Example configuration lives in [installation guide](../06-user-guide/installation-guide.md). An unattended hosted runner would require a separately designed and qualified runtime.

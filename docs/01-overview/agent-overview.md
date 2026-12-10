# Agent overview

The agent turns an approved Jira story into a local, reviewable Java change set. It reduces gaps between a requirement, the affected files, the tests that exercise it, and the final disposition. Its audience is a developer or architect with authority over a Java worktree, a reviewer approving a bounded change, or a support engineer recovering a run.

| Concept | Practical meaning |
|---|---|
| Declarative | Repository Markdown describes conditions, responsibilities, allowed actions and outputs. The [orchestrator](../../.github/agents/sdlc-orchestrator.agent.md) interprets those contracts through Copilot. |
| LLM | The selected model reasons over tasks and tool results and proposes or carries out eligible actions in the Copilot session. Its judgments require evidence. |
| Copilot Agent mode | The host manages model calls, chat context, offered tools and tool approvals. |
| IntelliJ IDEA | The operator opens the target worktree, configures Copilot and observes edits and chat. |
| MCP | An optional protocol connection exposes approved Jira reads through the IDE. A sanitized export is the documented fallback. |
| Runtime and credentials | Use an entitled Copilot account and enterprise-approved model. This package has no separate Java/Python agent process or separate LLM key. A Jira integration may have separately managed authentication. |

A Java application has a compiled or interpreted execution contract. Here the Java application is the target of the work. A reusable prompt covers one task. This package adds dependent phases, approval scope, artifacts and checkpoints across tasks. A programmatic agent can enforce transitions and own retries at runtime. Here phase transitions and recovery are instruction-driven, with independent Git, build and test observations.

Normal execution ends in local reporting. Push, merge, deployment, Jira updates and destructive operations are separate governed activities. See [harness architecture](../02-architecture/agent-harness-architecture.md) and [governance policy](../../harness/policies/governance.md).

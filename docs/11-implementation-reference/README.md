# Implementation reference

For schema 2, Jira MCP and autonomous execution, start with the [controller architecture and file map](../02-architecture/autonomous-controller.md) and [Jira guide](../jira-mcp.md).

Start with the [entry points](01-agent-entry-point.md) and [orchestrator](02-master-orchestrator.md). The [source coverage matrix](../12-source-walkthrough/README.md) maps each implementation contract to the actual file and full listing. The [labs](../13-hands-on-learning/README.md) show changes as proposals only.

- [Start and resume entry points](01-agent-entry-point.md)
- [Master orchestrator implementation](02-master-orchestrator.md)
- [Repository and scoped instruction implementation](03-repository-instructions.md)
- [Specialist role implementation](04-specialist-agents.md)
- [Skill selection and implementation](05-skills-implementation.md)
- [Reusable prompt implementation](06-prompt-implementation.md)
- [Workflow implementation and transitions](07-workflow-implementation.md)
- [Context engineering implementation](08-context-engineering-implementation.md)
- [Memory implementation with sample records](09-memory-implementation.md)
- [Execution-state implementation](10-execution-state-implementation.md)
- [Checkpoint creation and validation](11-checkpoint-implementation.md)
- [Tool and MCP implementation](12-tool-and-mcp-implementation.md)
- [Guardrail rules and failure responses](13-guardrails-implementation.md)
- [Approval implementation](14-approval-implementation.md)
- [Evaluation implementation and worked score](15-evaluation-implementation.md)
- [Observability implementation and sample entries](16-observability-implementation.md)
- [Recovery implementation](17-recovery-implementation.md)
- [Artifact creation and lineage](18-artifact-implementation.md)
- [Implementation configuration reference](19-configuration-reference.md)
- [Complete implementation-level execution trace](20-complete-execution-trace.md)

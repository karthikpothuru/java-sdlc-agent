# Declarative SDLC AI Agent documentation

This manual describes the Markdown SDLC package as installed into an authorized Java repository. The [SDLC Orchestrator](../.github/agents/sdlc-orchestrator.agent.md) is the primary agent entry point. GitHub Copilot Agent mode provides the interactive runtime. Read the [autonomous architecture](02-architecture/autonomous-controller.md) and [Jira MCP qualification guide](jira-mcp.md) for fresh runs.

| If you need to… | Start here |
|---|---|
| Run your first story | [Quick start](06-user-guide/quick-start-guide.md) and [complete operator guide](06-user-guide/complete-user-guide.md) |
| Understand how the repository extends Copilot | [Harness architecture](02-architecture/agent-harness-architecture.md) |
| Recover an interrupted run | [Resume guide](06-user-guide/resume-execution-guide.md) and [operational runbook](05-quality-and-operations/operational-runbook.md) |
| Change a workflow, skill, policy, tool or schema | [File catalog](07-developer-guide/complete-file-catalog.md) and [impact matrix](08-maintenance/enhancement-impact-matrix.md) |
| Review an actual run or verify a claim | [Project status](../PROJECT-STATUS.md), [documentation validation](DOCUMENTATION-STATUS.md) and [known issues](08-maintenance/known-issues.md) |

## Recommended reading paths

| Reader | Read in order | Outcome |
|---|---|---|
| **Enterprise AI Architect** | [Executive summary](01-overview/executive-summary.md) → [enterprise architecture](02-architecture/enterprise-architecture.md) → [harness responsibilities](02-architecture/agent-harness-architecture.md) → [governance](04-governance/governance-and-compliance.md) → [runtime and evidence gaps](08-maintenance/known-issues.md) | Identify the trust boundaries, enforcement owners, and evidence required before wider adoption. |
| **Agentic AI Developer** | [Entry point](03-agent-engineering/agent-entry-point.md) → [orchestrator implementation](11-implementation-reference/02-master-orchestrator.md) → [execution trace](11-implementation-reference/20-complete-execution-trace.md) → [per-file walkthroughs](12-source-walkthrough/README.md) → [hands-on labs](13-hands-on-learning/README.md) | Trace a phase to its source contracts and design a compatible enhancement. |
| **Application Developer and Agent User** | [Prerequisites](06-user-guide/prerequisites.md) → [installation](06-user-guide/installation-guide.md) → [quick start](06-user-guide/quick-start-guide.md) → [operator guide](06-user-guide/complete-user-guide.md) → [reading artifacts](06-user-guide/artifact-reading-guide.md) | Start an authorized Jira story, review the approval gate, and verify the delivered change. |
| **Agent Maintainer and Support Engineer** | [Runbook](05-quality-and-operations/operational-runbook.md) → [troubleshooting](06-user-guide/troubleshooting-guide.md) → [recovery implementation](11-implementation-reference/17-recovery-implementation.md) → [impact matrix](08-maintenance/enhancement-impact-matrix.md) → [validation](07-developer-guide/testing-and-validation-guide.md) | Diagnose a stuck run, recover without replay, and check the impact of a package change. |

For a guided progression across roles, follow the [structured learning path](LEARNING-PATH.md).

## Documentation index

### Overview

- [Executive summary](01-overview/executive-summary.md)
- [Agent overview](01-overview/agent-overview.md)
- [Capabilities and limitations](01-overview/capabilities-and-limitations.md)
- [Terminology glossary](01-overview/terminology-glossary.md)

### Architecture

- [Enterprise architecture](02-architecture/enterprise-architecture.md)
- [Solution architecture](02-architecture/solution-architecture.md)
- [Component architecture](02-architecture/component-architecture.md)
- [Logical architecture](02-architecture/logical-architecture.md)
- [Agent harness architecture](02-architecture/agent-harness-architecture.md)
- [Runtime architecture](02-architecture/runtime-architecture.md)
- [Deployment architecture](02-architecture/deployment-architecture.md)
- [Architecture decisions](02-architecture/architecture-decisions.md)
- [Technology stack](02-architecture/technology-stack.md)

### Agent engineering

- [Agent entry point](03-agent-engineering/agent-entry-point.md)
- [Agent execution lifecycle](03-agent-engineering/agent-execution-lifecycle.md)
- [Agent orchestration](03-agent-engineering/agent-orchestration.md)
- [Multi-agent design](03-agent-engineering/multi-agent-design.md)
- [Prompt engineering](03-agent-engineering/prompt-engineering.md)
- [Context engineering](03-agent-engineering/context-engineering.md)
- [Memory management](03-agent-engineering/memory-management.md)
- [Skills engineering](03-agent-engineering/skills-engineering.md)
- [Tool and MCP management](03-agent-engineering/tool-management.md)
- [State management](03-agent-engineering/state-management.md)
- [Checkpoint and recovery](03-agent-engineering/checkpoint-and-recovery.md)

### Governance

- [Guardrails architecture](04-governance/guardrails-architecture.md)
- [Security architecture](04-governance/security-architecture.md)
- [Human approval workflow](04-governance/human-approval-workflow.md)
- [Data privacy](04-governance/data-privacy.md)
- [Governance and compliance](04-governance/governance-and-compliance.md)

### Quality and operations

- [Evaluation framework](05-quality-and-operations/evaluation-framework.md)
- [Verification strategy](05-quality-and-operations/verification-strategy.md)
- [Observability architecture](05-quality-and-operations/observability-architecture.md)
- [Error handling](05-quality-and-operations/error-handling.md)
- [Failure recovery](05-quality-and-operations/failure-recovery.md)
- [Operational runbook](05-quality-and-operations/operational-runbook.md)

### User guide

- [Prerequisites](06-user-guide/prerequisites.md)
- [Installation guide](06-user-guide/installation-guide.md)
- [GitHub Copilot setup](06-user-guide/github-copilot-setup.md)
- [IntelliJ configuration](06-user-guide/intellij-configuration.md)
- [Jira MCP configuration](06-user-guide/jira-mcp-configuration.md)
- [Quick start](06-user-guide/quick-start-guide.md)
- [Complete user guide](06-user-guide/complete-user-guide.md)
- [Execution examples](06-user-guide/execution-examples.md)
- [Resume an execution](06-user-guide/resume-execution-guide.md)
- [Reading artifacts](06-user-guide/artifact-reading-guide.md)
- [Troubleshooting guide](06-user-guide/troubleshooting-guide.md)

### Developer guide

- [Repository structure](07-developer-guide/repository-structure.md)
- [Complete package file catalog](07-developer-guide/complete-file-catalog.md)
- [File dependency matrix](07-developer-guide/file-dependency-matrix.md)
- [Configuration reference](07-developer-guide/configuration-reference.md)
- [Developer onboarding](07-developer-guide/developer-onboarding.md)
- [Agent customization guide](07-developer-guide/agent-customization-guide.md)
- [Skill development guide](07-developer-guide/skill-development-guide.md)
- [Workflow extension guide](07-developer-guide/workflow-extension-guide.md)
- [Memory extension guide](07-developer-guide/memory-extension-guide.md)
- [Evaluation extension guide](07-developer-guide/evaluation-extension-guide.md)
- [Guardrail extension guide](07-developer-guide/guardrail-extension-guide.md)
- [Tool integration guide](07-developer-guide/tool-integration-guide.md)
- [Testing and validation guide](07-developer-guide/testing-and-validation-guide.md)

### Maintenance

- [Enhancement impact matrix](08-maintenance/enhancement-impact-matrix.md)
- [Maintenance guide](08-maintenance/maintenance-guide.md)
- [Change management](08-maintenance/change-management-guide.md)
- [Version management](08-maintenance/version-management.md)
- [Known issues](08-maintenance/known-issues.md)
- [Technical debt](08-maintenance/technical-debt.md)
- [Future roadmap](08-maintenance/future-roadmap.md)

### Reference

- [Architecture component mapping](09-reference/architecture-component-mapping.md)
- [Package requirement traceability](09-reference/requirement-traceability-matrix.md)
- [Agent capability matrix](09-reference/agent-capability-matrix.md)
- [Runtime compatibility matrix](09-reference/runtime-compatibility-matrix.md)
- [Workflow state reference](09-reference/workflow-state-reference.md)
- [Artifact reference](09-reference/artifact-reference.md)
- [Frequently asked questions](09-reference/frequently-asked-questions.md)

### Walkthroughs

- [End-to-end SDLC walkthrough](10-walkthrough/end-to-end-sdlc-walkthrough.md)
- [Successful execution — historical sandbox](10-walkthrough/successful-execution.md)
- [Failed test execution and alternate outcomes](10-walkthrough/failed-test-execution.md)
- [Interrupted execution and resume](10-walkthrough/interrupted-execution.md)
- [Adding an agent capability](10-walkthrough/adding-a-new-agent-capability.md)

## Implementation learning

- [Implementation reference](11-implementation-reference/README.md) covers the master profile, lifecycle, memory, governance, evidence, and complete execution trace.
- [Source walkthrough and coverage matrix](12-source-walkthrough/README.md) maps actual package files to complete listings and block-by-block explanations.
- [Hands-on learning](13-hands-on-learning/README.md) contains proposed before-and-after changes, validation cases, and rollback guidance.

## Existing references

- [Installation notes](installation.md)
- [Existing compatibility matrix](compatibility.md)
- [Original operator guide](user-guide.md)
- [Original troubleshoot notes](troubleshooting.md)
- [Original design index](design-index.md)

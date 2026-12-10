# Future roadmap

| Level | Capability | Evidence or work remaining |
|---|---|---|
| 1 | Declarative single-agent execution | Implemented; historical Copilot run completed P18 with synthetic Jira export |
| 2 | Modular skills and persistent state | Implemented; scoped live non-replay demonstrated, with open validation defects |
| 3 | Governed specialist orchestration | Contracts for nine sequential roles and human gates exist. Level 3 is provisionally reached for sequential orchestration; native read-only delegation and enforcement require proof. |
| 4 | Programmatic validation and automated telemetry | Proposed. Add schema/transition checks, trusted event capture, correlation, redaction and repeatable policy-denial tests. |
| 5 | Enterprise durable execution | Proposed. Add transaction/concurrency safety, authenticated state, managed retention, monitoring and operational support. |

The next move is to validate boundary enforcement, current checkpoints, Jira MCP and native role restrictions in the actual client. Then establish a versioned validation and telemetry design with enterprise controls. See [architecture records](../02-architecture/architecture-decisions.md) and [observability](../05-quality-and-operations/observability-architecture.md).

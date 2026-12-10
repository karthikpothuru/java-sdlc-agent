# Specialist role implementation

The nine specialists define distinct Markdown contracts. The orchestrator passes identity, phase, generation and approved input, then verifies the returned evidence and decides the next state. The default arrangement is sequential role interpretation. Apply this phase by phase. In P07, Testing produces the plan before test approval or execution. The shared Testing profile's unqualified input and completion lines also describe later phases and need a phase-specific split. [Testing contract mismatch](../08-maintenance/known-issues.md)

| Profile | Active stage | Consumer-facing output |
|---|---|---|
| [Solution Architect](../12-source-walkthrough/agents/architecture.agent.md) | P05–P06 | 04–06 and design references |
| [Java Code Analyst](../12-source-walkthrough/agents/code-analysis.agent.md) | P03–P04 | 02–03 inventory and impact |
| [Code Reviewer](../12-source-walkthrough/agents/code-review.agent.md) | P14 | 13 scoped review findings |
| [Java Developer](../12-source-walkthrough/agents/development.agent.md) | P10, P13 | 15 changes and approved repair notes |
| [Evaluation Specialist](../12-source-walkthrough/agents/evaluation.agent.md) | P16–P17 | 08 and 16 evidence-backed dispositions |
| [Reporting Specialist](../12-source-walkthrough/agents/reporting.agent.md) | P18/interim | 15, 17 or interim report |
| [Requirements Analyst](../12-source-walkthrough/agents/requirements.agent.md) | P02 | 01 and initial 08 |
| [Security Reviewer](../12-source-walkthrough/agents/security-review.agent.md) | P15 | 14 defensive findings |
| [Test Engineer](../12-source-walkthrough/agents/testing.agent.md) | P07, P11–P12 | 07, 08 and 12 |

For P14, include the approved diff, design and current test evidence. The reviewer returns a read-only assessment. The main chat reopens P10/P11 only if the finding warrants and approval allows. Native delegation is optional, subject to target-client support and enforceable read-only tools. [Actual handoff content](../12-source-walkthrough/workflows/handoffs.md).

# Agent capability matrix

| Role | Phase(s) | Capability and disposition |
|---|---|---|
| SDLC Orchestrator | P01, P08, P09 and all lifecycle transitions | Owns approvals, branch gate, shared state and validation |
| Requirements Analyst | P02 | Authorized Jira read/export, criteria and ambiguity resolution |
| Java Code Analyst | P03–P04 | Repository baseline and impact, read scope |
| Solution Architect | P05–P06 | HLD/LLD and implementation plan |
| Test Engineer | P07, P11–P12 | Plan, approved test edits and verified configured execution |
| Java Developer | P10, P13 | Approved source edits and bounded repair |
| Code Reviewer | P14 | Defensive quality/diff assessment, read-only |
| Security Reviewer | P15 | Defensive security/privacy assessment, read-only |
| Evaluation Specialist | P16–P17 | Acceptance evidence and scoring |
| Reporting Specialist | P18/interim | Local summaries and final disposition |

The full role files and their tool limits are in [role contracts](../03-agent-engineering/multi-agent-design.md). Native subagents and discovery are Copilot features. The repository defines conditional sequential execution, approval and retry behavior. Historical outcomes do not demonstrate each role as a separately running agent.

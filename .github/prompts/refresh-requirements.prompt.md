# Refresh Jira requirements

Require the canonical approved root, Jira key and execution ID. Bind the [workspace boundary](../../harness/tools/workspace-boundary.md) before workspace reads. Use the [SDLC Orchestrator](../agents/sdlc-orchestrator.agent.md), validate the [resume procedure](../../harness/recovery/resume.md), and apply the [explicit refresh protocol](../../harness/workflows/jira-retrieval.md#resume-and-refresh).

Perform only the authorized refresh and report its result and next eligible action. Preserve the last approved baseline, stage the candidate, and request adoption only for a material change. Start a fresh run if the original run is closed.

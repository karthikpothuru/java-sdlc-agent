# Refresh Jira requirements · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [refresh-requirements.prompt.md](../../../.github/prompts/refresh-requirements.prompt.md) |
| Relative path | .github/prompts/refresh-requirements.prompt.md |
| Referenced by | [harness/workflows/jira-retrieval.md](../../../harness/workflows/jira-retrieval.md) |
| Depends on | [harness/tools/workspace-boundary.md](../../../harness/tools/workspace-boundary.md), [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [harness/recovery/resume.md](../../../harness/recovery/resume.md), [harness/workflows/jira-retrieval.md](../../../harness/workflows/jira-retrieval.md) |

## B. Responsibility

Operator entry to a separate explicit refresh. The orchestrator validates identity and selected run before any new Jira call.

## C. Complete implementation

Verbatim source from [refresh-requirements.prompt.md](../../../.github/prompts/refresh-requirements.prompt.md), lines 1–5. Line endings are normalized for display.

~~~~~markdown
# Refresh Jira requirements

Require the canonical approved root, Jira key and execution ID. Bind the [workspace boundary](../../harness/tools/workspace-boundary.md) before workspace reads. Use the [SDLC Orchestrator](../agents/sdlc-orchestrator.agent.md), validate the [resume procedure](../../harness/recovery/resume.md), and apply the [explicit refresh protocol](../../harness/workflows/jira-retrieval.md#resume-and-refresh).

Perform only the authorized refresh and report its result and next eligible action. Preserve the last approved baseline, stage the candidate, and request adoption only for a material change. Start a fresh run if the original run is closed.
~~~~~

## D. Block-by-block explanation

| Block | Lines | Contract |
|---|---|---|
| Refresh Jira requirements | 1–5 | Operator entry to a separate explicit refresh. The orchestrator validates identity and selected run before any new Jira call. |

## E. Runtime and change verification

Read the [controller architecture](../../02-architecture/autonomous-controller.md) for interfaces and the [fixture suite](../../../tests/autonomy-scenarios.md) for expected decisions. Recheck callers and evidence consumers when changing this source block. Review previous checkpoint compatibility if state changes. Validate the positive path and the associated denied or missing input separately.

Return to the [source coverage matrix](../README.md).

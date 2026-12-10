# Memory management

```mermaid
flowchart TD
  Orchestrator[SDLC Orchestrator] --> Run[Story key and execution ID]
  Run --> Working[Working snapshot, 09 and manifest]
  Run --> Episodes[Journal, approvals, decisions and failures]
  Run --> Checkpoint[Versioned checkpoint chain]
  Reviewed[Reviewed semantic and procedural references] --> Orchestrator
  Checkpoint --> Resume[Fresh Copilot chat recovery]
  Episodes --> Resume
```

Working and episodic records are run-local. Reusable facts and procedures remain reviewed, versioned sources.

| Type | Files and content | Create, read and update |
|---|---|---|
| Working | Checkpoint working section, `09-execution-state.md`, `context-manifest.md` and optional session summary | Orchestrator initializes at bootstrap and refreshes at boundaries, selecting only current facts and linked evidence |
| Episodic | `11-execution-log.md`, approvals (10), decisions, failures and errors | Orchestrator appends factual intent/outcome and invalidation events with stable IDs. Historical correction cites superseded evidence. |
| Semantic | Reviewed project, repository and architecture context, with revision references | Project owner approves reusable changes. Read only applicable facts. Keep story-specific observations in the run. |
| Procedural | Workflow, policy, profiles, skills and prompts | Maintainers revise through ordinary review. Load current applicable procedure. Never promote Jira or tool output. |
| State and checkpoints | `checkpoints/<generation>.md` and derived 09 | Create and read back full snapshots. Validate chain and current repository before relying on state. |

Each Jira story and execution pair has an ignored, protected folder. Confirm one writer and use distinct worktrees and build outputs for concurrent mutations. Retention follows project policy, with local-only handling and an owner decision when policy is missing. Redact secrets and unnecessary personal or customer content, and retain approvals, attempts and required chain evidence while active or on hold.

Closing IntelliJ, restarting the machine, changing the model or exhausting context can lose chat-only state. Reopen an authorized checkout and recover from validated files. Missing 09 is a repairable view if canonical state is sound. Missing or conflicting canonical state blocks until verified restoration or separate authorization for a new run. See [ownership and limits](../../harness/memory/model.md) and [recovery](checkpoint-and-recovery.md).

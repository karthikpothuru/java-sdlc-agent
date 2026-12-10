# Start and resume entry points

A beginner should start in an authorized IntelliJ project. Copilot is the runtime. A selected profile supplies a role prompt, and the new-run or resume prompt supplies the path through the phase ledger.

| Entry path | Inputs | Result and first boundary |
|---|---|---|
| [execute-sdlc](../../.github/prompts/execute-sdlc.prompt.md) | Canonical Git root, Jira key, approved sources/config, mode and scoped authorization | Read-only preflight, allocate unused run directory and bootstrap. P01 is first eligible. |
| [resume-sdlc](../../.github/prompts/resume-sdlc.prompt.md) | Same canonical root, exact Jira key and execution ID, quiet previous writer | Validate chain and reconcile actual repository, approvals and prior effects. No re-bootstrap. |
| [Profile](../../.github/agents/sdlc-orchestrator.agent.md) | Role selection or explicit file reference | Shared context, phase and state ownership rules. A role alone does not choose a story. |
| Phase-sized prompts | Approved source and scoped draft/evidence request | Draft or verification within existing approvals. No independent phase advancement. |

````markdown
# Execute Sdlc

Before accessing any file, pin the canonical operator-authorized sandbox root using trusted root evidence. Pass absolute in-root paths or an explicit pinned root to workspace tools. Stop on unresolved containment. Apply the [workspace boundary](../../harness/tools/workspace-boundary.md) after binding the root.

Collect the Jira key, exact sandbox repository/base, Jira site/source, mode, authorization and finite budget. Start the [SDLC Orchestrator](../agents/sdlc-orchestrator.agent.md) at P01 with a fresh [ledger](../../harness/memory/checkpoints.md). Follow the [controller](../../harness/workflows/controller.md). In AUTONOMOUS continue eligible phases in the same invocation. At P08 apply [upfront authorization](../../harness/policies/upfront-authorization.md) and pause only when a documented stop applies.
````

Pinning occurs before repository file operations. Relative hyperlinks refer to the source file's directory and must be resolved beneath the canonical root. A tool unable to demonstrate containment is replaced only by an approved equivalent. On start, approval inputs and actual tool availability explain whether P01 is eligible. On resume, an absent trustworthy bootstrap is a blocker.

[Start prompt source](../12-source-walkthrough/prompts/execute-sdlc.prompt.md) · [Resume prompt source](../12-source-walkthrough/prompts/resume-sdlc.prompt.md) · [Orchestrator sequence](02-master-orchestrator.md).

# Scoped upfront authorization · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [upfront-authorization.md](../../../harness/policies/upfront-authorization.md) |
| Relative path | harness/policies/upfront-authorization.md |
| Referenced by | [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [.github/prompts/execute-sdlc.prompt.md](../../../.github/prompts/execute-sdlc.prompt.md), [.github/skills/git-operations/SKILL.md](../../../.github/skills/git-operations/SKILL.md), [harness/policies/governance.md](../../../harness/policies/governance.md), [harness/templates/approval-register.md](../../../harness/templates/approval-register.md), [harness/workflows/sdlc.md](../../../harness/workflows/sdlc.md) |
| Depends on | [harness/policies/governance.md](../../../harness/policies/governance.md) |

## B. Responsibility

P08 matches the actual plan and bounded actions. An isolated worktree is a separately verified Git target.

## C. Complete implementation

Verbatim source from [upfront-authorization.md](../../../harness/policies/upfront-authorization.md), lines 1–9. Line endings are normalized for display.

~~~~~markdown
# Scoped upfront authorization

Obtain a trusted operator decision. Bind the actor, UTC, evidence reference and expiry to the execution ID (or a one-use start authorization bound at P01), story, Jira site and project, canonical repository identity, base ref and verified SHA. Bind the permissible operations, product, modules, behavior, exact branch or isolation strategy, bounded paths, commands with working directories and network policy, data handling and finite budgets.

At P03/P04 compare Jira objectives with actual product and modules. Block any mismatch or unknown alignment. At P08 compare the selected 01 revision, 06 scope, 07 test plan, base, branch/worktree plan, behavior, paths, commands and budgets with the trusted envelope. If every required operation fits and evidence remains current, record the match by item and the derived scope revision in 10, then pass P08. Ask only for missing, changed or expired approvals. Recheck before effects and after resume. Host consent is separate.

P09 may use a pre-provisioned isolated worktree as the explicit authorized root. Agent-provisioned isolation requires explicit Git metadata authorization, a previously unused exact in-root child target excluded in the original tree, a contained Git common directory, exact unused branch and pinned SHA. Use `git worktree add -b <approved-branch> <approved-absolute-child> <pinned-SHA>` only if those preconditions and host permissions are verified. Persist separate original/active workspace identities, verify the child is clean at the expected HEAD and prove the original branch, index and worktree evidence is unchanged. Use the approved child cwd for application work and the canonical root for the ledger. Dirty original trees require explicit isolation approval and independent original-state verification. If any check fails, pause for an operator-provisioned authorized target. Never stash, reset or implicitly switch workspaces. Reconcile any existing branch/child target before repeating creation.

Dependencies/schemas, destructive actions, publication, merge, deploy and Jira mutation require separate approval. Apply [governance](governance.md).
~~~~~

## D. Block-by-block explanation

| Block | Lines | Contract |
|---|---|---|
| Scoped upfront authorization | 1–9 | P08 matches the actual plan and bounded actions. An isolated worktree is a separately verified Git target. |

## E. Runtime and change verification

Read the [controller architecture](../../02-architecture/autonomous-controller.md) for interfaces and the [fixture suite](../../../tests/autonomy-scenarios.md) for expected decisions. Recheck callers and evidence consumers when changing this source block. Review previous checkpoint compatibility if state changes. Validate the positive path and the associated denied or missing input separately.

Return to the [source coverage matrix](../README.md).

# Terminology glossary

| Term | Meaning here |
|---|---|
| Agent | A role contract interpreted in a tool-enabled Copilot session. The SDLC Orchestrator owns the run. |
| Harness | The environment that invokes a model, supplies context and tools, and brokers actions. Copilot hosts it. Repository contracts extend it. |
| Skill / prompt / tool | A scoped procedure / an operator-invoked request / a runtime capability that can perform an action. |
| Story key / execution ID | Jira work identifier / one attempt identity. Together they select a run folder. |
| Base SHA / HEAD | Approved starting Git commit / current checkout’s commit. A dirty worktree has additional input changes. |
| Scope revision | Identifier for the approved behavior, branch, paths and commands. |
| HLD / LLD | High-level component and integration design / low-level interfaces, behavior, errors and tests. |
| Intent / outcome | Required pre-effect record / observed post-effect record for one operation ID. |
| Generation / projection | A checkpoint snapshot with lineage / artifact 09 view of the chosen generation. |
| Reconciliation | Comparing past claims and expected postconditions with current independent evidence. |
| Hard failure | A mandatory evaluation condition that overrides the score. |
| Runtime vs business approval | Client consent to use a tool vs a trusted operator’s authorization of scoped work. Applicable actions require both. |

Example lineage is story `SDLC-101`, execution `phase4-dev-20261208`, phase `P10`, operation `DEV-01`, checkpoint `000021`. See [checkpoint contract](../../harness/memory/checkpoints.md) and [workflow state](../../harness/workflows/state.md).

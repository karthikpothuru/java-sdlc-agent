# Controller checkpoint extension · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [controller-state.md](../../../harness/memory/controller-state.md) |
| Relative path | harness/memory/controller-state.md |
| Referenced by | [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [harness/architecture/overview.md](../../../harness/architecture/overview.md), [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md), [harness/recovery/resume.md](../../../harness/recovery/resume.md), [harness/templates/checkpoint.md](../../../harness/templates/checkpoint.md), [harness/templates/execution-state.md](../../../harness/templates/execution-state.md) |
| Depends on | [harness/memory/checkpoints.md](../../../harness/memory/checkpoints.md) |

## B. Responsibility

The schema 2 extension defines persistent fields and checks while leaving legacy chains intact.

## C. Complete implementation

Verbatim source from [controller-state.md](../../../harness/memory/controller-state.md), lines 1–16. Line endings are normalized for display.

~~~~~markdown
# Controller checkpoint extension

New runs use checkpoint schema 2, adding the named fields below to the unchanged [checkpoint core](checkpoints.md). The orchestrator records the same current values in the 09 projection with the verified generation. Use one schema throughout each chain. Existing schema 1 chains remain readable and resumable under legacy checkpoint fields and explicit step-by-step approvals. Do not rewrite or upgrade a schema 1 generation, infer authorization from absent fields, or qualify it for autonomy. Start a schema 2 execution for the new contract.

| Required field | Value and validation |
|---|---|
| Execution mode / run state / stop reason | One controller mode and allowed run state, with the exact stop code when stopped. Live, rehearsal, simulated and static remain separate evidence modes. |
| Run target / base / alignment | Authorized root and repository identity, expected product/modules, approved source/base/branch target, and current alignment evidence. Include exact verified active Git workspace if provisioning an isolated target. |
| Upfront authorization | Trusted actor decision reference, execution binding, validity and expiration, envelope ID, comparison to plan and any missing approvals. |
| Execution deadline UTC / monitored slots used and limit | Verify absolute UTC, nondecreasing used count, finite limit and approved change history. Reserve a slot before monitored dispatch. A count beyond the limit is invalid. |
| Corrective attempts by category | Use a count for compilation, JUnit, review and acceptance. Validate category bounds, total and journal continuity. An unresolved corrective edit remains consumed. |
| Jira retrieval / requirements selection | Authorized source/site, last logical retrieval ID, status, observed category/retry and receipt refs, selected requirements revision, source revision if available, and in-progress candidate or pending adoption. |
| Unresolved effects / next action | Existing unresolved operation pointer plus reconciliation evidence, exact next permitted phase/action and unresolved decisions. |
| Completion evidence | Candidate final report and P18 exit references, rubric result and evidence mode when applicable. |

At BOOTSTRAP mode, repository binding and budget are known; run state is INITIALIZED, counters are zero, and unobserved optional evidence is NONE. At every generation validate population, allowable run-state change, same run/evidence mode, monotonic counters, approved scope/budget revision and selected requirements lineage. The final P18 generation uses COMPLETED only after checking the full completion predicates, including a draft 17, then read back the generation and 09. Read-back failure prevents a success announcement and requires reconciliation. Record any known host interruption during recovery rather than claiming the host wrote an interruption checkpoint.
~~~~~

## D. Block-by-block explanation

| Block | Lines | Contract |
|---|---|---|
| Controller checkpoint extension | 1–16 | The schema 2 extension defines persistent fields and checks while leaving legacy chains intact. |

## E. Runtime and change verification

Read the [controller architecture](../../02-architecture/autonomous-controller.md) for interfaces and the [fixture suite](../../../tests/autonomy-scenarios.md) for expected decisions. Recheck callers and evidence consumers when changing this source block. Review previous checkpoint compatibility if state changes. Validate the positive path and the associated denied or missing input separately.

Return to the [source coverage matrix](../README.md).

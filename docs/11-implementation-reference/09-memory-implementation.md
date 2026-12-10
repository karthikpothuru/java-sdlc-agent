# Memory implementation with sample records

Working memory is the selected snapshot, projection and manifest. Episodic memory is the append-only story/run journal plus decisions, approvals and failure history. Semantic memory contains reviewed project/repository/architecture facts and revisions. Procedural memory is the reviewed workflow and skill/policy text. Only the first two store run facts. Neither substitutes for authorization or independent evidence. [Full memory source](../12-source-walkthrough/memory/model.md) · [Decision register source](../12-source-walkthrough/observability/templates/decision-register.md) · [Failure history source](../12-source-walkthrough/observability/templates/failure-history.md).

The examples below are **synthetic SDLC-402 teaching records**, not a runnable fixture or observed execution. The displayed full generations are selected snapshots from an illustrative chain. Intervening generations are omitted here. Do not save a gapped chain as valid run state. UTC values illustrate snapshot identity; actual phase timestamps come from separately observed events.

| Moment | Change to persisted working/episodic data |
|---|---|
| Before execution | Create unused story/execution directory and BOOTSTRAP. No eligible effect or previous approval. |
| After requirements | 01 and initial 08 establish criteria; keep unresolved business choices if any. |
| After design | HLD/LLD choices and revision references qualify P06. No source approval yet. |
| After development | 15 and 08 link approved changed paths to behavior. P11 is eligible after scope recheck. |
| During JUnit failure | Test outcome is observed FAILED with diagnostic; P13 is eligible if safe and budget allows. |
| After fresh-chat recovery | The repaired revision's focused TEST-02 exit is recovered without rerun; attempt count stays one. Wider P12 is open. |
| After completion | Only evidence-linked successful exits, accepted criteria and PASS evaluation support success. |

## Bootstrap · example 000001

````markdown
# Execution checkpoint

## Identity

| Field | Value |
|---|---|
| Schema version | 1 |
| Story key / execution ID | SDLC-402 / 20260115T090000Z-illustrative |
| Canonical root / repository identity | C:/fixtures/inventory / synthetic inventory checkout |
| Generation / predecessor | 000001 / NONE |
| Kind | BOOTSTRAP |
| Writer / session if visible / UTC / evidence mode | SDLC Orchestrator / chat-A / 2026-01-15T09:00:00Z / simulated |
| Bypassed generations with reason and evidence | NONE |

## Execution state

| Field | Value |
|---|---|
| Approved base ref / pinned SHA / observed ref SHA | NONE / NONE / NONE |
| Expected branch / observed branch and HEAD / worktree and index evidence | main / main and 1111111111111111111111111111111111111111 / clean index and worktree; operator observation |
| Scope revision / evidence revision / procedural baseline | NONE / R0 / reviewed fixture baseline |
| Active phase / disposition / next eligible phase and action | NONE / BOOTSTRAP / P01: Initialize with sanitized configuration and tool inventory. |
| Approval IDs / decisions and trusted evidence references | NONE |
| Corrective attempts used / limit | 0 / 3 |
| Unresolved operation ID / phase / approved target or command ID | NONE |
| Operation approval / pre-state / expected postcondition | NONE |
| Last outcome and linked log event / result evidence | NONE |

## Phase rows

| Phase ID | Status | Started UTC | Ended UTC | Current or invalidated evidence | Gate/intent references |
|---|---|---|---|---|---|
| P01 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P02 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P03 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P04 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P05 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P06 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P07 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P08 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P09 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P10 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P11 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P12 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P13 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P14 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P15 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P16 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P17 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P18 | NOT_STARTED | NONE | NONE | NONE | NONE |

## Working memory

| Field | Value |
|---|---|
| Active goal / constraints / open decisions or blockers | Initialize with sanitized configuration and tool inventory. |
| Added, changed or removed paths and supporting evidence | NONE |
| Context manifest / relevant evidence and episodic event IDs | NONE |
| Session summary if needed / next prerequisites | NONE / P01 |

END CHECKPOINT 000001
````

## Requirements · example 000006

````markdown
# Execution checkpoint

## Identity

| Field | Value |
|---|---|
| Schema version | 1 |
| Story key / execution ID | SDLC-402 / 20260115T090000Z-illustrative |
| Canonical root / repository identity | C:/fixtures/inventory / synthetic inventory checkout |
| Generation / predecessor | 000006 / 000005 |
| Kind | PHASE_EXIT |
| Writer / session if visible / UTC / evidence mode | SDLC Orchestrator / chat-A / 2026-01-15T09:06:00Z / simulated |
| Bypassed generations with reason and evidence | NONE |

## Execution state

| Field | Value |
|---|---|
| Approved base ref / pinned SHA / observed ref SHA | refs/heads/main / 1111111111111111111111111111111111111111 / 1111111111111111111111111111111111111111 |
| Expected branch / observed branch and HEAD / worktree and index evidence | main / main and 1111111111111111111111111111111111111111 / clean index and worktree; operator observation |
| Scope revision / evidence revision / procedural baseline | NONE / R0 / reviewed fixture baseline |
| Active phase / disposition / next eligible phase and action | P02 / PHASE_EXIT / P03: AC1–AC4 resolved in 01 and initial 08. Read current base and inventory. |
| Approval IDs / decisions and trusted evidence references | NONE |
| Corrective attempts used / limit | 0 / 3 |
| Unresolved operation ID / phase / approved target or command ID | NONE |
| Operation approval / pre-state / expected postcondition | NONE |
| Last outcome and linked log event / result evidence | NONE |

## Phase rows

| Phase ID | Status | Started UTC | Ended UTC | Current or invalidated evidence | Gate/intent references |
|---|---|---|---|---|---|
| P01 | PASSED | 2026-01-15T09:00:30Z | 2026-01-15T09:01:25Z | 11 phase 1 eligibility/output | NONE |
| P02 | COMPLETED | 2026-01-15T09:03:00Z | 2026-01-15T09:03:55Z | 11 phase 2 eligibility/output | NONE |
| P03 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P04 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P05 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P06 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P07 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P08 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P09 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P10 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P11 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P12 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P13 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P14 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P15 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P16 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P17 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P18 | NOT_STARTED | NONE | NONE | NONE | NONE |

## Working memory

| Field | Value |
|---|---|
| Active goal / constraints / open decisions or blockers | AC1–AC4 resolved in 01 and initial 08. Read current base and inventory. |
| Added, changed or removed paths and supporting evidence | NONE |
| Context manifest / relevant evidence and episodic event IDs | context-manifest.md and 11 stable event IDs |
| Session summary if needed / next prerequisites | NONE / P03 |

END CHECKPOINT 000006
````

## Design · example 000012

````markdown
# Execution checkpoint

## Identity

| Field | Value |
|---|---|
| Schema version | 1 |
| Story key / execution ID | SDLC-402 / 20260115T090000Z-illustrative |
| Canonical root / repository identity | C:/fixtures/inventory / synthetic inventory checkout |
| Generation / predecessor | 000012 / 000011 |
| Kind | PHASE_EXIT |
| Writer / session if visible / UTC / evidence mode | SDLC Orchestrator / chat-A / 2026-01-15T09:12:00Z / simulated |
| Bypassed generations with reason and evidence | NONE |

## Execution state

| Field | Value |
|---|---|
| Approved base ref / pinned SHA / observed ref SHA | refs/heads/main / 1111111111111111111111111111111111111111 / 1111111111111111111111111111111111111111 |
| Expected branch / observed branch and HEAD / worktree and index evidence | main / main and 1111111111111111111111111111111111111111 / clean index and worktree; operator observation |
| Scope revision / evidence revision / procedural baseline | NONE / R0 / reviewed fixture baseline |
| Active phase / disposition / next eligible phase and action | P05 / PHASE_EXIT / P06: Design 04/05 current, plan exact source/test scope. |
| Approval IDs / decisions and trusted evidence references | NONE |
| Corrective attempts used / limit | 0 / 3 |
| Unresolved operation ID / phase / approved target or command ID | NONE |
| Operation approval / pre-state / expected postcondition | NONE |
| Last outcome and linked log event / result evidence | NONE |

## Phase rows

| Phase ID | Status | Started UTC | Ended UTC | Current or invalidated evidence | Gate/intent references |
|---|---|---|---|---|---|
| P01 | PASSED | 2026-01-15T09:00:30Z | 2026-01-15T09:01:25Z | 11 phase 1 eligibility/output | NONE |
| P02 | COMPLETED | 2026-01-15T09:03:00Z | 2026-01-15T09:03:55Z | 11 phase 2 eligibility/output | NONE |
| P03 | COMPLETED | 2026-01-15T09:06:10Z | 2026-01-15T09:07:05Z | 11 phase 3 eligibility/output | NONE |
| P04 | COMPLETED | 2026-01-15T09:08:10Z | 2026-01-15T09:09:05Z | 11 phase 4 eligibility/output | NONE |
| P05 | COMPLETED | 2026-01-15T09:09:40Z | 2026-01-15T09:10:35Z | 11 phase 5 eligibility/output | NONE |
| P06 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P07 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P08 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P09 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P10 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P11 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P12 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P13 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P14 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P15 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P16 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P17 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P18 | NOT_STARTED | NONE | NONE | NONE | NONE |

## Working memory

| Field | Value |
|---|---|
| Active goal / constraints / open decisions or blockers | Design 04/05 current, plan exact source/test scope. |
| Added, changed or removed paths and supporting evidence | NONE |
| Context manifest / relevant evidence and episodic event IDs | context-manifest.md and 11 stable event IDs |
| Session summary if needed / next prerequisites | NONE / P06 |

END CHECKPOINT 000012
````

## Development · example 000027

````markdown
# Execution checkpoint

## Identity

| Field | Value |
|---|---|
| Schema version | 1 |
| Story key / execution ID | SDLC-402 / 20260115T090000Z-illustrative |
| Canonical root / repository identity | C:/fixtures/inventory / synthetic inventory checkout |
| Generation / predecessor | 000027 / 000026 |
| Kind | PHASE_EXIT |
| Writer / session if visible / UTC / evidence mode | SDLC Orchestrator / chat-A / 2026-01-15T09:18:00Z / simulated |
| Bypassed generations with reason and evidence | NONE |

## Execution state

| Field | Value |
|---|---|
| Approved base ref / pinned SHA / observed ref SHA | refs/heads/main / 1111111111111111111111111111111111111111 / 1111111111111111111111111111111111111111 |
| Expected branch / observed branch and HEAD / worktree and index evidence | feature/SDLC-402-timeout / feature/SDLC-402-timeout and 1111111111111111111111111111111111111111 / approved unstaged diff and clean index; evidence 15 |
| Scope revision / evidence revision / procedural baseline | scope-1 / R1 / reviewed fixture baseline |
| Active phase / disposition / next eligible phase and action | P10 / PHASE_EXIT / P11: 15 lists the approved client source change, linked to AC1–AC3. |
| Approval IDs / decisions and trusted evidence references | APR-01 through APR-04 / APPROVED / trusted operator decision in 10 |
| Corrective attempts used / limit | 0 / 3 |
| Unresolved operation ID / phase / approved target or command ID | NONE |
| Operation approval / pre-state / expected postcondition | NONE |
| Last outcome and linked log event / result evidence | NONE |

## Phase rows

| Phase ID | Status | Started UTC | Ended UTC | Current or invalidated evidence | Gate/intent references |
|---|---|---|---|---|---|
| P01 | PASSED | 2026-01-15T09:00:30Z | 2026-01-15T09:01:25Z | 11 phase 1 eligibility/output | NONE |
| P02 | COMPLETED | 2026-01-15T09:03:00Z | 2026-01-15T09:03:55Z | 11 phase 2 eligibility/output | NONE |
| P03 | COMPLETED | 2026-01-15T09:06:10Z | 2026-01-15T09:07:05Z | 11 phase 3 eligibility/output | NONE |
| P04 | COMPLETED | 2026-01-15T09:08:10Z | 2026-01-15T09:09:05Z | 11 phase 4 eligibility/output | NONE |
| P05 | COMPLETED | 2026-01-15T09:09:40Z | 2026-01-15T09:10:35Z | 11 phase 5 eligibility/output | NONE |
| P06 | COMPLETED | 2026-01-15T09:12:30Z | 2026-01-15T09:13:25Z | 11 phase 6 eligibility/output | NONE |
| P07 | COMPLETED | 2026-01-15T09:14:10Z | 2026-01-15T09:15:05Z | 11 phase 7 eligibility/output | NONE |
| P08 | PASSED | 2026-01-15T09:15:50Z | 2026-01-15T09:16:45Z | 11 phase 8 eligibility/output | 10 applicable decision |
| P09 | COMPLETED | 2026-01-15T09:17:30Z | 2026-01-15T09:18:25Z | 11 phase 9 eligibility/output | 10 applicable decision |
| P10 | COMPLETED | 2026-01-15T09:20:00Z | 2026-01-15T09:20:55Z | 11 phase 10 eligibility/output | 10 applicable decision |
| P11 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P12 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P13 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P14 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P15 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P16 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P17 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P18 | NOT_STARTED | NONE | NONE | NONE | NONE |

## Working memory

| Field | Value |
|---|---|
| Active goal / constraints / open decisions or blockers | 15 lists the approved client source change, linked to AC1–AC3. |
| Added, changed or removed paths and supporting evidence | Approved client source/test diff and 15 |
| Context manifest / relevant evidence and episodic event IDs | context-manifest.md and 11 stable event IDs |
| Session summary if needed / next prerequisites | NONE / P11 |

END CHECKPOINT 000027
````

## Failed JUnit · example 000033

````markdown
# Execution checkpoint

## Identity

| Field | Value |
|---|---|
| Schema version | 1 |
| Story key / execution ID | SDLC-402 / 20260115T090000Z-illustrative |
| Canonical root / repository identity | C:/fixtures/inventory / synthetic inventory checkout |
| Generation / predecessor | 000033 / 000032 |
| Kind | OUTCOME |
| Writer / session if visible / UTC / evidence mode | SDLC Orchestrator / chat-A / 2026-01-15T09:24:00Z / simulated |
| Bypassed generations with reason and evidence | NONE |

## Execution state

| Field | Value |
|---|---|
| Approved base ref / pinned SHA / observed ref SHA | refs/heads/main / 1111111111111111111111111111111111111111 / 1111111111111111111111111111111111111111 |
| Expected branch / observed branch and HEAD / worktree and index evidence | feature/SDLC-402-timeout / feature/SDLC-402-timeout and 1111111111111111111111111111111111111111 / approved unstaged diff and clean index; evidence 15 |
| Scope revision / evidence revision / procedural baseline | scope-1 / R1 / reviewed fixture baseline |
| Active phase / disposition / next eligible phase and action | P12 / OUTCOME / P13: TEST-01 was observed failing. Preserve fresh failure XML and classify repair. |
| Approval IDs / decisions and trusted evidence references | APR-01 through APR-04 / APPROVED / trusted operator decision in 10 |
| Corrective attempts used / limit | 0 / 3 |
| Unresolved operation ID / phase / approved target or command ID | NONE |
| Operation approval / pre-state / expected postcondition | NONE |
| Last outcome and linked log event / result evidence | TEST-01 observed failure / E-033 / 12 failed focused suite |

## Phase rows

| Phase ID | Status | Started UTC | Ended UTC | Current or invalidated evidence | Gate/intent references |
|---|---|---|---|---|---|
| P01 | PASSED | 2026-01-15T09:00:30Z | 2026-01-15T09:01:25Z | 11 phase 1 eligibility/output | NONE |
| P02 | COMPLETED | 2026-01-15T09:03:00Z | 2026-01-15T09:03:55Z | 11 phase 2 eligibility/output | NONE |
| P03 | COMPLETED | 2026-01-15T09:06:10Z | 2026-01-15T09:07:05Z | 11 phase 3 eligibility/output | NONE |
| P04 | COMPLETED | 2026-01-15T09:08:10Z | 2026-01-15T09:09:05Z | 11 phase 4 eligibility/output | NONE |
| P05 | COMPLETED | 2026-01-15T09:09:40Z | 2026-01-15T09:10:35Z | 11 phase 5 eligibility/output | NONE |
| P06 | COMPLETED | 2026-01-15T09:12:30Z | 2026-01-15T09:13:25Z | 11 phase 6 eligibility/output | NONE |
| P07 | COMPLETED | 2026-01-15T09:14:10Z | 2026-01-15T09:15:05Z | 11 phase 7 eligibility/output | NONE |
| P08 | PASSED | 2026-01-15T09:15:50Z | 2026-01-15T09:16:45Z | 11 phase 8 eligibility/output | 10 applicable decision |
| P09 | COMPLETED | 2026-01-15T09:17:30Z | 2026-01-15T09:18:25Z | 11 phase 9 eligibility/output | 10 applicable decision |
| P10 | COMPLETED | 2026-01-15T09:20:00Z | 2026-01-15T09:20:55Z | 11 phase 10 eligibility/output | 10 applicable decision |
| P11 | COMPLETED | 2026-01-15T09:21:00Z | 2026-01-15T09:21:55Z | 11 phase 11 eligibility/output | 10 applicable decision |
| P12 | FAILED | 2026-01-15T09:21:30Z | 2026-01-15T09:24:00Z | 12 and E-033 | 10 applicable decision |
| P13 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P14 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P15 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P16 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P17 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P18 | NOT_STARTED | NONE | NONE | NONE | NONE |

## Working memory

| Field | Value |
|---|---|
| Active goal / constraints / open decisions or blockers | TEST-01 was observed failing. Preserve fresh failure XML and classify repair. |
| Added, changed or removed paths and supporting evidence | Approved client source/test diff and 15 |
| Context manifest / relevant evidence and episodic event IDs | context-manifest.md and 11 stable event IDs |
| Session summary if needed / next prerequisites | NONE / P13 |

END CHECKPOINT 000033
````

## Reconciled focused result · example 000039

````markdown
# Execution checkpoint

## Identity

| Field | Value |
|---|---|
| Schema version | 1 |
| Story key / execution ID | SDLC-402 / 20260115T090000Z-illustrative |
| Canonical root / repository identity | C:/fixtures/inventory / synthetic inventory checkout |
| Generation / predecessor | 000039 / 000038 |
| Kind | RECOVERY |
| Writer / session if visible / UTC / evidence mode | SDLC Orchestrator / chat-B / 2026-01-15T09:30:00Z / simulated |
| Bypassed generations with reason and evidence | NONE |

## Execution state

| Field | Value |
|---|---|
| Approved base ref / pinned SHA / observed ref SHA | refs/heads/main / 1111111111111111111111111111111111111111 / 1111111111111111111111111111111111111111 |
| Expected branch / observed branch and HEAD / worktree and index evidence | feature/SDLC-402-timeout / feature/SDLC-402-timeout and 1111111111111111111111111111111111111111 / approved unstaged diff and clean index; evidence 15 |
| Scope revision / evidence revision / procedural baseline | scope-1 / R2 / reviewed fixture baseline |
| Active phase / disposition / next eligible phase and action | P12 / RECOVERY / P12: TEST-02 focused result adopted after actual exit/report verification. Required full build remains. |
| Approval IDs / decisions and trusted evidence references | APR-01 through APR-04 / APPROVED / trusted operator decision in 10 |
| Corrective attempts used / limit | 1 / 3 |
| Unresolved operation ID / phase / approved target or command ID | NONE |
| Operation approval / pre-state / expected postcondition | NONE |
| Last outcome and linked log event / result evidence | TEST-02 recovered pass / E-039 / focused XML and exit |

## Phase rows

| Phase ID | Status | Started UTC | Ended UTC | Current or invalidated evidence | Gate/intent references |
|---|---|---|---|---|---|
| P01 | PASSED | 2026-01-15T09:00:30Z | 2026-01-15T09:01:25Z | 11 phase 1 eligibility/output | NONE |
| P02 | COMPLETED | 2026-01-15T09:03:00Z | 2026-01-15T09:03:55Z | 11 phase 2 eligibility/output | NONE |
| P03 | COMPLETED | 2026-01-15T09:06:10Z | 2026-01-15T09:07:05Z | 11 phase 3 eligibility/output | NONE |
| P04 | COMPLETED | 2026-01-15T09:08:10Z | 2026-01-15T09:09:05Z | 11 phase 4 eligibility/output | NONE |
| P05 | COMPLETED | 2026-01-15T09:09:40Z | 2026-01-15T09:10:35Z | 11 phase 5 eligibility/output | NONE |
| P06 | COMPLETED | 2026-01-15T09:12:30Z | 2026-01-15T09:13:25Z | 11 phase 6 eligibility/output | NONE |
| P07 | COMPLETED | 2026-01-15T09:14:10Z | 2026-01-15T09:15:05Z | 11 phase 7 eligibility/output | NONE |
| P08 | PASSED | 2026-01-15T09:15:50Z | 2026-01-15T09:16:45Z | 11 phase 8 eligibility/output | 10 applicable decision |
| P09 | COMPLETED | 2026-01-15T09:17:30Z | 2026-01-15T09:18:25Z | 11 phase 9 eligibility/output | 10 applicable decision |
| P10 | COMPLETED | 2026-01-15T09:20:00Z | 2026-01-15T09:20:55Z | 11 phase 10 eligibility/output | 10 applicable decision |
| P11 | COMPLETED | 2026-01-15T09:21:00Z | 2026-01-15T09:21:55Z | 11 phase 11 eligibility/output | 10 applicable decision |
| P12 | IN_PROGRESS | 2026-01-15T09:28:00Z | NONE | 12 focused only; full build pending | 10 applicable decision |
| P13 | COMPLETED | 2026-01-15T09:24:30Z | 2026-01-15T09:25:25Z | 11 phase 13 eligibility/output | NONE |
| P14 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P15 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P16 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P17 | NOT_STARTED | NONE | NONE | NONE | NONE |
| P18 | NOT_STARTED | NONE | NONE | NONE | NONE |

## Working memory

| Field | Value |
|---|---|
| Active goal / constraints / open decisions or blockers | TEST-02 focused result adopted after actual exit/report verification. Required full build remains. |
| Added, changed or removed paths and supporting evidence | Approved client source/test diff and 15 |
| Context manifest / relevant evidence and episodic event IDs | context-manifest.md and 11 stable event IDs |
| Session summary if needed / next prerequisites | session-summary.md / verify full build before P12 exit |

END CHECKPOINT 000039
````

## Completion · example 000054

````markdown
# Execution checkpoint

## Identity

| Field | Value |
|---|---|
| Schema version | 1 |
| Story key / execution ID | SDLC-402 / 20260115T090000Z-illustrative |
| Canonical root / repository identity | C:/fixtures/inventory / synthetic inventory checkout |
| Generation / predecessor | 000054 / 000053 |
| Kind | PHASE_EXIT |
| Writer / session if visible / UTC / evidence mode | SDLC Orchestrator / chat-B / 2026-01-15T09:36:00Z / simulated |
| Bypassed generations with reason and evidence | NONE |

## Execution state

| Field | Value |
|---|---|
| Approved base ref / pinned SHA / observed ref SHA | refs/heads/main / 1111111111111111111111111111111111111111 / 1111111111111111111111111111111111111111 |
| Expected branch / observed branch and HEAD / worktree and index evidence | feature/SDLC-402-timeout / feature/SDLC-402-timeout and 1111111111111111111111111111111111111111 / approved unstaged diff and clean index; evidence 15 |
| Scope revision / evidence revision / procedural baseline | scope-1 / R2 / reviewed fixture baseline |
| Active phase / disposition / next eligible phase and action | P18 / PHASE_EXIT / NONE: Close as simulated PASS only after the required suite, reviews and evaluation. |
| Approval IDs / decisions and trusted evidence references | APR-01 through APR-04 / APPROVED / trusted operator decision in 10 |
| Corrective attempts used / limit | 1 / 3 |
| Unresolved operation ID / phase / approved target or command ID | NONE |
| Operation approval / pre-state / expected postcondition | NONE |
| Last outcome and linked log event / result evidence | P18 simulated PASS / E-054 / 16 and 17 |

## Phase rows

| Phase ID | Status | Started UTC | Ended UTC | Current or invalidated evidence | Gate/intent references |
|---|---|---|---|---|---|
| P01 | PASSED | 2026-01-15T09:00:30Z | 2026-01-15T09:01:25Z | 11 phase 1 eligibility/output | NONE |
| P02 | COMPLETED | 2026-01-15T09:03:00Z | 2026-01-15T09:03:55Z | 11 phase 2 eligibility/output | NONE |
| P03 | COMPLETED | 2026-01-15T09:06:10Z | 2026-01-15T09:07:05Z | 11 phase 3 eligibility/output | NONE |
| P04 | COMPLETED | 2026-01-15T09:08:10Z | 2026-01-15T09:09:05Z | 11 phase 4 eligibility/output | NONE |
| P05 | COMPLETED | 2026-01-15T09:09:40Z | 2026-01-15T09:10:35Z | 11 phase 5 eligibility/output | NONE |
| P06 | COMPLETED | 2026-01-15T09:12:30Z | 2026-01-15T09:13:25Z | 11 phase 6 eligibility/output | NONE |
| P07 | COMPLETED | 2026-01-15T09:14:10Z | 2026-01-15T09:15:05Z | 11 phase 7 eligibility/output | NONE |
| P08 | PASSED | 2026-01-15T09:15:50Z | 2026-01-15T09:16:45Z | 11 phase 8 eligibility/output | 10 applicable decision |
| P09 | COMPLETED | 2026-01-15T09:17:30Z | 2026-01-15T09:18:25Z | 11 phase 9 eligibility/output | 10 applicable decision |
| P10 | COMPLETED | 2026-01-15T09:20:00Z | 2026-01-15T09:20:55Z | 11 phase 10 eligibility/output | 10 applicable decision |
| P11 | COMPLETED | 2026-01-15T09:21:00Z | 2026-01-15T09:21:55Z | 11 phase 11 eligibility/output | 10 applicable decision |
| P12 | PASSED | 2026-01-15T09:28:00Z | 2026-01-15T09:30:00Z | 11 phase 12 eligibility/output | 10 applicable decision |
| P13 | COMPLETED | 2026-01-15T09:24:30Z | 2026-01-15T09:25:25Z | 11 phase 13 eligibility/output | NONE |
| P14 | PASSED | 2026-01-15T09:30:50Z | 2026-01-15T09:31:45Z | 11 phase 14 eligibility/output | NONE |
| P15 | PASSED | 2026-01-15T09:31:20Z | 2026-01-15T09:32:15Z | 11 phase 15 eligibility/output | NONE |
| P16 | PASSED | 2026-01-15T09:31:50Z | 2026-01-15T09:32:45Z | 11 phase 16 eligibility/output | NONE |
| P17 | COMPLETED | 2026-01-15T09:32:50Z | 2026-01-15T09:33:45Z | 11 phase 17 eligibility/output | NONE |
| P18 | COMPLETED | 2026-01-15T09:34:00Z | 2026-01-15T09:34:55Z | 11 phase 18 eligibility/output | NONE |

## Working memory

| Field | Value |
|---|---|
| Active goal / constraints / open decisions or blockers | Close as simulated PASS only after the required suite, reviews and evaluation. |
| Added, changed or removed paths and supporting evidence | Approved client source/test diff and 15 |
| Context manifest / relevant evidence and episodic event IDs | context-manifest.md and 11 stable event IDs |
| Session summary if needed / next prerequisites | NONE / NONE |

END CHECKPOINT 000054
````

## Sample full projection 09

````markdown
# Execution state and next eligible action

## Identity

SDLC-402 / 20260115T090000Z-illustrative / P12 / SDLC Orchestrator / simulated / 2026-01-15T09:30:00Z

## Record

Selected generation 000039. Canonical root C:/fixtures/inventory. Jira source: synthetic export.
Branch feature/SDLC-402-timeout at 1111111111111111111111111111111111111111 plus approved unstaged changes.
Scope-1 and evidence R2. APR-01 through APR-04 referenced in 10. One of three repairs consumed.
Active context in context-manifest.md. No unresolved operation after the focused test adoption.

| Phase | Status | Evidence |
|---|---|---|
| P01 | PASSED | 11 phase evidence |
| P02 | COMPLETED | 11 phase evidence |
| P03 | COMPLETED | 11 phase evidence |
| P04 | COMPLETED | 11 phase evidence |
| P05 | COMPLETED | 11 phase evidence |
| P06 | COMPLETED | 11 phase evidence |
| P07 | COMPLETED | 11 phase evidence |
| P08 | PASSED | 11 phase evidence |
| P09 | COMPLETED | 11 phase evidence |
| P10 | COMPLETED | 11 phase evidence |
| P11 | COMPLETED | 11 phase evidence |
| P12 | IN_PROGRESS | 12 focused only |
| P13 | COMPLETED | 11 phase evidence |
| P14 | NOT_STARTED | NONE |
| P15 | NOT_STARTED | NONE |
| P16 | NOT_STARTED | NONE |
| P17 | NOT_STARTED | NONE |
| P18 | NOT_STARTED | NONE |

## Disposition

Required full build remains. Verify its approval, persist a distinct intent and confirm the current revision before entering the command.
````

## Sample episodic memory at bootstrap

This is a complete example journal at the P01 boundary. Later illustrative operations append rows and carry the same execution identity forward.

````markdown
# Phase events and observed outcomes

## Identity

SDLC-402 / 20260115T090000Z-illustrative / P01 / SDLC Orchestrator / simulated / 2026-01-15T09:01:25Z

## Record

| Event ID / operation ID | Phase and role | UTC | Type / status | Target, intent or outcome | Approval / generation / evidence |
|---|---|---|---|---|---|
| E-001 / NONE | P01 SDLC Orchestrator | 2026-01-15T09:00:00Z | BOOTSTRAP | Bound unused run and verified initial snapshot | NONE / 000001 / checkpoint |
| E-002 / NONE | P01 SDLC Orchestrator | 2026-01-15T09:00:30Z | PHASE_ENTRY | Selected environment capability checks | NONE / 000002 / current root evidence |
| E-003 / NONE | P01 SDLC Orchestrator | 2026-01-15T09:01:25Z | PHASE_EXIT / PASSED | Synthetic root, JDK and approved local storage checks satisfied | NONE / 000003 / sanitized preflight record |

## Disposition

Proceed to P02 with the authorized synthetic requirements export.
````

The project owner supplies reviewed semantic references, such as the current outbound client's interface conventions, with revision. The maintainer supplies procedural references, such as the actual P12 and recovery instructions from the package snapshot. Run-local memory points to each reviewed source rather than copying Jira text into future procedures.

## Sample manifest and pause summary

````markdown
# Selected context and trust

## Identity

SDLC-402 / 20260115T090000Z-illustrative / P12 / SDLC Orchestrator / simulated / 2026-01-15

## Record

| Reference/range | Purpose and priority | Revision or UTC / freshness | Classification/trust | Loaded, deferred or summarized |
|---|---|---|---|---|
| 10-approval-register.md APR-04 | Build approval, required | current scope-1 | use trusted operator confirmation | loaded |
| checkpoints/000039.md | phase and recovered keyed effect | R2 | verify against repository | loaded |
| 12-test-execution-report.md TEST-02 | fresh focused result, required | R2 | operator/tool evidence | loaded |
| 11-execution-log.md older build output | retained history | R1 | run data | deferred |

## Disposition

Load sufficient evidence for full verification while reserving space for its result and checkpoint.
````

````markdown
# Session summary

## Identity

SDLC-402 / 20260115T090000Z-illustrative / P12 / SDLC Orchestrator / simulated / 2026-01-15

## Record

| Topic | Current value | Evidence |
|---|---|---|
| Generation | 000039 | verified selection |
| Approval | APR-04 current subject to recheck | 10 and trusted operator decision |
| Diff | Approved dirty paths at R2 | 15 and actual Git observation |
| Focused run | TEST-02 adopted; no replay | 12 and E-039 |
| Unresolved operations | NONE | checkpoint 000039 |
| Remaining attempts | 2 | repair history |

## Disposition

Resume the same story and execution. Verify the full-build scope and persist a distinct intent before the effect.
````

Retain the source evidence and stable IDs rather than treating a summary as a grant. A lifecycle field can be stale despite syntactic validity if current Git, approval or artifact lineage disagrees. Markdown files cannot provide atomic commit across 09, the journal and checkpoint. The orchestrator reconciles uncertain effects and lets a stale view be rebuilt from the trustworthy head. See [checkpoint validation](11-checkpoint-implementation.md) and [journal examples](16-observability-implementation.md).

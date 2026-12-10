# Execution checkpoint

Replace placeholders with structured values. Use this layout for `checkpoints/<six-digit-generation>.md` and apply the [checkpoint contract](../memory/checkpoints.md).

## Identity

| Field | Value |
|---|---|
| Schema version | 2 for new runs. Retain 1 for an existing schema 1 chain. |
| Story key / execution ID | |
| Canonical root / repository identity | |
| Generation / predecessor | |
| Kind | BOOTSTRAP, PHASE_ENTRY, INTENT, OUTCOME, PHASE_EXIT, PAUSE or RECOVERY |
| Writer / session if visible / UTC / evidence mode | |
| Bypassed generations with reason and evidence | NONE |

## Execution state

| Field | Value |
|---|---|
| Approved base ref / pinned SHA / observed ref SHA | |
| Expected branch / observed branch and HEAD / worktree and index evidence | |
| Scope revision / evidence revision / procedural baseline | |
| Active phase / disposition / next eligible phase and action | |
| Approval IDs / decisions and trusted evidence references | |
| Corrective attempts used / limit | |
| Unresolved operation ID / phase / approved target or command ID | NONE |
| Operation approval / pre-state / expected postcondition | NONE |
| Last outcome and linked log event / result evidence | NONE |

## Schema 2 controller fields

Copy all [controller checkpoint fields](../memory/controller-state.md) into each schema 2 generation and mirror them in the 09 projection. Include the [governance binding](../memory/controller-state.md#governance-profile-binding) for profile-aware runs. Preserve the original shape of verified legacy chains.

## Phase rows

Keep exactly one row each for P01–P18. The initial rows below are for BOOTSTRAP. Replace values with the observed phase state in later generations. A superseded row retains its previous status until actual reentry and records the invalidation event.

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
| Active goal / constraints / open decisions or blockers | |
| Added, changed or removed paths and supporting evidence | |
| Context manifest / relevant evidence and episodic event IDs | |
| Session summary if needed / next prerequisites | |

END CHECKPOINT <generation>

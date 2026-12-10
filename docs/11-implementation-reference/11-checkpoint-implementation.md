# Checkpoint creation and validation

The authoritative state is the newest validated generation, not the most recent file by timestamp. The terminal marker and predecessor are integrity checks by convention. No database commits the journal, snapshot and projection together.

````markdown
## Commit procedure

1. For start only, create the unused run directory and ledger files, then persist a BOOTSTRAP generation with all phases NOT_STARTED, zero consumed repairs, no unresolved operation and P01 as the first eligible phase. Record the observed repository identity and any known preflight facts. Scope and approvals that do not exist yet are NONE. This is the only state initialization path. Only reads and creation of the authorized memory ledger are allowed before it. Checkpoint, projection, context, approval, audit and pause-report writes under the authorized run directory are ledger maintenance and do not require recursive operation intents. Apply normal redaction and verification to those writes.
2. Before each phase, select and validate the latest generation, check actual prerequisites, branch/worktree and applicable approvals, and persist PHASE_ENTRY with the validated prerequisite evidence and selected context references. For an explicitly skipped phase, record the qualifying condition and checkpoint its exit. Before each side-effecting operation, append a unique keyed intent to 11 and commit an INTENT generation. Record the exact approved target or command/config ID, pre-state including dirty and untracked scope as applicable, expected postcondition, approval reference where required and evidence to collect. Allow at most one unresolved side-effecting operation (including a build command) in a run. Consume a corrective attempt in the intent checkpoint before a corrective edit. An attempt whose edit outcome is uncertain stays consumed.
3. Create the next file without overwriting, checking that the observed directory and predecessor still match and no competing writer or target exists. Write the full record with the terminal marker last. Reread and validate the whole file and its referenced intent/evidence for the checkpoint kind. Then refresh 09 and reread its generation reference. Immediately before an operation, recheck the verified INTENT is still the head and the target preconditions and authorization still hold. If any write, read-back or validation fails, or the preconditions change, suspend new side effects and run reconciliation. An existing valid checkpoint may be adopted after interruption even if the 09 refresh did not happen.
4. After each operation, observe its outcome, append an event linked by operation ID, and commit an OUTCOME generation before the next side effect. Record uncertainty as unresolved and pause. At each phase exit, verify exit conditions and evidence, record phase status and modified paths, update working memory, append the phase event and commit a PHASE_EXIT generation. Identify the next eligible phase from current prerequisites and verify it on entry. Use PAUSE for blocked/waiting work and a session summary, and RECOVERY for reconciled state before continuing. Keep prior checkpoint files unchanged.
````

| Generation kind | Validation point |
|---|---|
| BOOTSTRAP | Unused run ID, 000001, all phases NOT_STARTED, no approval or unresolved operation |
| PHASE_ENTRY | Reconciled dependencies, approvals and selected context |
| INTENT | Original operation ID, exact target, approval, pre-state and expected postcondition. Reread before effect. |
| OUTCOME | Actual observed outcome linked to the same operation and scope |
| PHASE_EXIT | Current evidence meets the row exit and next eligible step is derived |
| PAUSE | Blocker and any unresolved operation survive session closure |
| RECOVERY | Current evidence reconciles earlier effects, scope and attempts before continuing |

Read the marker, identity, predecessor, all rows and event references. A stalled 09 can be re-projected. A rejected contiguous tail requires evidence and confirmation before an explicit bypass. Gaps, competing history, unsupported schema and unresolved effects block. Never mutate prior generations to make the chain look valid. [Protocol source](../12-source-walkthrough/memory/checkpoints.md) · [Schema source](../12-source-walkthrough/memory/templates/checkpoint.md) · [complete sample generations](09-memory-implementation.md).

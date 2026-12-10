# Checkpoint and recovery

```mermaid
sequenceDiagram
  actor U as Operator
  participant O as Fresh Copilot chat
  participant L as Checkpoint chain and journal
  participant E as Git, worktree and test evidence
  U->>O: Exact Jira key and execution ID
  O->>L: Verify marker, lineage and pending operation
  O->>E: Match branch, HEAD, scope and postcondition
  E-->>O: Verified effect, absent effect or unknown
  alt Evidence and approval valid
    O->>L: Persist recovery and any recovered outcome
    O-->>U: Continue eligible work without replaying verified effect
  else Uncertain ownership, approval or effect
    O-->>U: Report blocker and preserve records
  end
```

A recovered outcome retains the original operation ID. An authorized retry of a proven absent or unverifiable effect needs its own linked intent.

Generations start at `000001.md` and contain full records plus an exact end marker. Verify filename, identity, predecessor, 18 unique phase rows, valid transitions, allowed references and nondecreasing attempts. Write checkpoint, read it back, then refresh 09. Never allow an incomplete tail to erase uncertainty about later side effects. An attributable torn suffix requires evidence, operator confirmation and an explicit bypass record. An unexplained gap, missing canonical bootstrap, mismatch or suspected tampering blocks.

In the live JUnit case, pending intent 000025 pointed to JUNIT-03. The operator continued the same paused JVM. The fresh chat compared the exit, unchanged inputs and fresh Surefire XML, then wrote RECOVERY 000026 and OUTCOME 000027 without rerunning. Broader P12 stayed active. Alternate case: a partial report with no exit is insufficient. Confirm the prior process stopped before considering an authorized retry.

See [full protocol](../../harness/memory/checkpoints.md), [recovery procedure](../../harness/recovery/resume.md) and [interruption walkthrough](../10-walkthrough/interrupted-execution.md).

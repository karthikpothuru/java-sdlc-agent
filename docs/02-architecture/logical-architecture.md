# Logical architecture

```mermaid
flowchart TD
  Entry[Entry prompts and role profile] --> Control[Workflow, state and governance]
  Control --> Work[Scoped specialist skills]
  Control --> Context[Context manifest]
  Context --> Work
  Work --> Evidence[Tool and repository evidence]
  Evidence --> Ledger[Checkpoint chain, journal and state view]
  Ledger --> Control
  Ledger --> Eval[Evaluation and reporting]
```

Control, execution evidence and persisted data have different trust roles. Documented fields may inform a transition only after reconciliation.

The [repository instructions](../../.github/copilot-instructions.md) bootstrap the contract. [State transitions](../../harness/workflows/state.md) define eligible edges. [Context selection](../../harness/context/selection.md) narrows each step, and [the checkpoint schema](../../harness/templates/checkpoint.md) captures operational facts. In P10, diff evidence supports a phase exit while approval must come from the trusted operator. Platform restrictions sit outside this logical flow. See [runtime architecture](runtime-architecture.md).

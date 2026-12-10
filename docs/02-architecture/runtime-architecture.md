# Runtime architecture

```mermaid
sequenceDiagram
  actor U as Operator
  participant C as Copilot in IntelliJ
  participant M as LLM
  participant T as Authorized native tool
  participant R as Worktree and run storage
  U->>C: Request and approved scope
  C->>M: Supply selected context
  M-->>C: Propose tool call
  alt Available and authorized
    C->>T: Invoke under client controls
    T->>R: Observe or perform scoped action
    R-->>T: Actual effect or read result
    T-->>C: Tool result
    C->>M: Reconcile result and next action
  else Tool unavailable or denied
    C->>M: Report denial or unavailability
  end
```

The model requests actions through Copilot. The model's written assertion and the tool's observed result are separate evidence.

The interactive session can end while a tool or build is unresolved. Resume begins with a fresh authorized root and current tool inventory. Changing the model or closing IntelliJ does not prove the state was saved. See [environment configuration](../../configuration/environment-config.md), [checkpoint and recovery](../03-agent-engineering/checkpoint-and-recovery.md) and [compatibility](../09-reference/runtime-compatibility-matrix.md).

# Solution architecture

The orchestrator follows phase exit conditions and composes specialist procedures. Inputs are an authorized root, Jira story, project constraints and human decisions. Outputs include a local change set, traceability, observed test evidence, evaluation and an execution disposition.

```mermaid
flowchart LR
  Inputs[Story and project configuration] --> O[SDLC Orchestrator]
  O --> P[Requirements and design]
  P --> H[Human approval]
  H -->|Approved| I[Branch, Java changes and tests]
  H -->|Waiting or denied| S[Pause and report]
  I --> V[Verification]
  V -->|Observed failure| X[Scoped repair if eligible]
  X -->|Repair verified| V
  X -->|Blocked or exhausted| S
  V -->|Passed and repair resolved| Y[Review and acceptance]
  Y --> R[Evaluation and final report]
  O <--> M[Checkpoint chain and journal]
```

The approval boundary separates planning from branch and file changes. A failed verification can enter the scoped repair loop or end with a blocker.

The canonical phase order comes from [the workflow](../../harness/workflows/sdlc.md), the artifact exchange from [handoffs](../../harness/workflows/handoffs.md), and persistence from [checkpoint management](../../harness/memory/checkpoints.md). Example P07 ties planned tests to requirements. P12 shows what actually ran. P16 resolves the requirement against both. See [artifact reference](../09-reference/artifact-reference.md).

---
name: memory-management
description: Manage run-scoped working and episodic memory and reference reviewed semantic and procedural memory.
---

# Memory Management

## Purpose

Manage the lifecycle, ownership and retention of file-based SDLC memory.

## Trigger conditions

Before bootstrap, phase entry and exit, pause, resume or closure.

## Required inputs

Authorized root, Jira key, execution ID, data policy, selected generation and phase evidence.

## Preconditions

Run identity, path containment, approved local storage and single writer are established.

## Required tools

Native Copilot file read, search, create and edit tools scoped to the run.

## Execution instructions

Follow the [memory model](../../../harness/memory/model.md). Refresh working facts and append relevant episodic events with stable IDs and evidence. Reference reviewed semantic and procedural sources by revision. Apply redaction before writing and review retention on closure.

## Expected outputs

Working snapshot, relevant episodic events and project retention reference.

## Verification criteria

Check each record belongs to the selected Jira key and execution ID and remains traceable to current evidence.

## Guardrails

Prevent cross-run reads or writes, unauthorized promotion to shared guidance and persistence of sensitive data.

## Failure handling

Pause on disputed ownership or suspect memory. Report a sanitized incident and preserve affected records.

## Completion conditions

Phase memory is ready for checkpointing, or the unresolved memory blocker is recorded.

Follow the [shared governance policy](../../../harness/policies/governance.md) and [workflow](../../../harness/workflows/sdlc.md).

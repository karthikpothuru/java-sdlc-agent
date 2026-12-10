---
name: execution-recovery
description: Reconcile interrupted or resumed GitHub Copilot executions against actual repository and approval evidence.
---

# Execution Recovery

## Purpose

Recover the next valid incomplete phase while preserving existing effects and work.

## Trigger conditions

Fresh Copilot session, interruption, inconsistent state or uncertain operation outcome.

## Required inputs

Exact Jira key and execution ID, canonical root, authorized scope, chain, approval evidence and current Git/tool results.

## Preconditions

Repository identity is independently established and the prior writer has stopped.

## Required tools

Native Copilot file tools and approved read-only Git or build-evidence inspection. Retried operations use normally approved tools.

## Execution instructions

Apply the [resume procedure](../../../harness/recovery/resume.md). Validate the latest chain and actual Git state, independently verify approvals, then classify pending effects. Record verified prior work, reconcile attempts and invalidations, and checkpoint before reentry.

## Expected outputs

RECOVERY checkpoint and earliest eligible incomplete phase, or a sanitized blocker.

## Verification criteria

Correlate each prior result with an exact effect or test invocation and current revision.

## Guardrails

Never repeat a verified completed operation or override user changes to match persisted state.

## Failure handling

If effect, authority, ownership or canonical state is uncertain, preserve records and pause for resolution.

## Completion conditions

Reenter with validated prerequisites and approval, or report the precise blocker.

Follow the [shared governance policy](../../../harness/policies/governance.md) and [workflow](../../../harness/workflows/sdlc.md).

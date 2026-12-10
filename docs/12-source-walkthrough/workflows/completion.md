# Evidence-backed completion · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [completion.md](../../../harness/workflows/completion.md) |
| Relative path | harness/workflows/completion.md |
| Referenced by | [.github/agents/sdlc-orchestrator.agent.md](../../../.github/agents/sdlc-orchestrator.agent.md), [harness/evaluations/rubric.md](../../../harness/evaluations/rubric.md), [harness/templates/final-execution-report.md](../../../harness/templates/final-execution-report.md), [harness/workflows/sdlc.md](../../../harness/workflows/sdlc.md), [harness/workflows/controller.md](../../../harness/workflows/controller.md) |
| Depends on | [harness/evaluations/rubric.md](../../../harness/evaluations/rubric.md), [harness/observability/autonomy.md](../../../harness/observability/autonomy.md) |

## B. Responsibility

P18 validates dependency exits, current revision and report evidence before announcing completion.

## C. Complete implementation

Verbatim source from [completion.md](../../../harness/workflows/completion.md), lines 1–7. Line endings are normalized for display.

~~~~~markdown
# Evidence-backed completion

During P18 reconcile 01–17 and the ledger. Verify current authoritative requirements (P02), alignment and approved plan (P03–P08), authorized Git and diff (P09–P11), fresh test evidence on current revision (P12), documented repair dispositions (P13), reviews (P14–P15), every mandatory criterion (P16) and rubric PASS (P17). All mandatory exits must be valid and no operation, blocker or mandatory decision may remain unresolved. P13 SKIPPED with first-pass test evidence satisfies its conditional exit. Count it as accounted for and report it separately from executed phases. Apply hard failures in the [rubric](../evaluations/rubric.md).

Draft artifact 17 with the candidate outcome and planned P18 exit generation. Write and reread P18 exit evidence and verify the schema 2 COMPLETED disposition and 09 generation reference. Only then announce success, and qualify it with the actual evidence mode. A rejected evaluation may still close P18 for reporting and produces FAILED, even if the report was written successfully. A halt before P18 produces an interim or halted-run report and never satisfies P18.

Record [autonomy metrics](../observability/autonomy.md) in 16 and finalize them in 17. Live qualification needs actual authenticated Jira retrieval and a recorded native Copilot session reaching P18 in the designated sandbox. Rehearsal and simulation outcomes cannot establish that qualification.
~~~~~

## D. Block-by-block explanation

| Block | Lines | Contract |
|---|---|---|
| Evidence-backed completion | 1–7 | P18 validates dependency exits, current revision and report evidence before announcing completion. |

## E. Runtime and change verification

Read the [controller architecture](../../02-architecture/autonomous-controller.md) for interfaces and the [fixture suite](../../../tests/autonomy-scenarios.md) for expected decisions. Recheck callers and evidence consumers when changing this source block. Review previous checkpoint compatibility if state changes. Validate the positive path and the associated denied or missing input separately.

Return to the [source coverage matrix](../README.md).

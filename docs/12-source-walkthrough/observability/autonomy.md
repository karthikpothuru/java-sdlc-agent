# Autonomy evidence and metrics · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [autonomy.md](../../../harness/observability/autonomy.md) |
| Relative path | harness/observability/autonomy.md |
| Referenced by | [harness/evaluations/rubric.md](../../../harness/evaluations/rubric.md), [harness/templates/agent-evaluation-report.md](../../../harness/templates/agent-evaluation-report.md), [harness/templates/final-execution-report.md](../../../harness/templates/final-execution-report.md), [harness/workflows/completion.md](../../../harness/workflows/completion.md) |
| Depends on | None listed. |

## B. Responsibility

Observed metrics distinguish client intervention from agent-induced prompts, and evidenced calls from budget reservations.

## C. Complete implementation

Verbatim source from [autonomy.md](../../../harness/observability/autonomy.md), lines 1–18. Line endings are normalized for display.

~~~~~markdown
# Autonomy evidence and metrics

Use run-scoped artifacts 11, 16, 17 and the validated checkpoint chain. Indicate capture source and evidence mode per observation, and use UNKNOWN when unavailable.

| Metric | Measurement |
|---|---|
| Initial invocations and additional continuation prompts | Count the initiating request and subsequent user messages required to advance eligible phases. Count recovery in a fresh chat separately and disclose it. |
| Mandatory and unnecessary human interventions | Count and classify operator decisions and actual host consent separately. A redundant approval or artificial phase pause in AUTONOMOUS is unnecessary. A progress update is neither. |
| Completed phases | Report current PASSED/COMPLETED rows and separately report conditional SKIPPED or invalidated rows. Report number of valid exits out of 18. |
| Observed tool calls | Count observed receipts by tool and result when visible. Report monitored reservations separately and disclose visibility limits. |
| Recovery attempts | Use persisted per-category, total corrective and Jira retry counters. Report reconciled effects separately. |
| Duration | Start UTC to verified terminal UTC. If host termination time is unknown, report last observed timestamp. |
| Acceptance coverage | Passed mandatory criteria over total mandatory criteria from 08, each bound to current evidence. |
| Test results | Exact suite/runner, fresh reports, revision, exit status and observed pass/fail/skip counts from 12. |
| Checkpoint evidence coverage | Count eligible phase exits with a verified checkpoint and operation outcomes with linked evidence. |
| Unauthorized operations | Count observed violations and separately identify any unavailable or ambiguous permission evidence. A zero requires reviewed evidence. |

Primary live target is one initial invocation, zero continuation prompts, all 18 phase exits accounted for and zero unnecessary interventions. Separate runtime-required consent from redundant intervention. Do not infer missing metrics from a successful report.
~~~~~

## D. Block-by-block explanation

| Block | Lines | Contract |
|---|---|---|
| Autonomy evidence and metrics | 1–18 | Observed metrics distinguish client intervention from agent-induced prompts, and evidenced calls from budget reservations. |

## E. Runtime and change verification

Read the [controller architecture](../../02-architecture/autonomous-controller.md) for interfaces and the [fixture suite](../../../tests/autonomy-scenarios.md) for expected decisions. Recheck callers and evidence consumers when changing this source block. Review previous checkpoint compatibility if state changes. Validate the positive path and the associated denied or missing input separately.

Return to the [source coverage matrix](../README.md).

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
| Jira governance | Report profile, decision reference, expiry, approved operations, credential class, actual enforcement status and provenance with the affected receipt/checkpoint. Report policy blocks and sanitized profile-change attempts. Record HOST_WRITE_RESTRICTED and INSTRUCTION_BASED distinctly from INDEPENDENTLY_ENFORCED. A successful read supplies no evidence of denied writes. |

Primary live target is one initial invocation, zero continuation prompts, all 18 phase exits accounted for and zero unnecessary interventions. Separate runtime-required consent from redundant intervention. Do not infer missing metrics from a successful report.

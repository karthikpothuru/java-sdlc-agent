# Operational runbook

## Start and monitor

1. Confirm operator, authorized root, Jira source, exact base ref, artifact policy and available tools. Record mode and versions.
2. Start in Copilot using [the workflow prompt](../../.github/prompts/execute-sdlc.prompt.md). Retain Jira key and execution ID. Inspect current generation and run folder.
3. Review 01, 04–07 and 08 at the P08 pause. Record each actual approved operation separately.
4. Monitor branch and source/test diffs, intent/outcome events and new generations. At P12 check current revision, required commands, exits and suite reports.
5. Review 08, 13, 14, 16 and 17. Close or report blocker. Follow separate governance for any external action.

## Pause and incident response

Record a trustworthy checkpoint, unresolved operation and smallest required decision. If interrupted mid-command, confirm the process state and preserve reports before inspecting or rerunning. On root mismatch or unauthorized memory modification, stop tool actions and preserve records without copying sensitive material. Assign the owner to verify or restore authorized state. Use 09 as a pointer to the canonical chain.

Example support handoff: “SDLC-101 / execution X stopped at P12, generation 000025, operation JUNIT-03 unresolved. Approved scope remains fixture-r1. Confirm process and observed result before authorizing another action.” See [fresh-chat procedure](../06-user-guide/resume-execution-guide.md) and [recovery contract](../../harness/recovery/resume.md).

# Resume an execution

1. Confirm the previous writer has stopped and determine whether any pending build process remains active. Open a fresh Copilot chat in the same authorized workspace. Preserve the observed branch and working tree while investigating. Supply the exact Jira key and execution ID.
2. Invoke [resume-sdlc](../../.github/prompts/resume-sdlc.prompt.md) or its explicit file fallback. Confirm root, actual branch/HEAD/index, unstaged and untracked paths, latest valid generation, pending effects and attempts.
3. Verify approvals against trusted decisions, scope revision, branch, base, target and applicability. A stale approval returns the run to the appropriate gate.
4. Compare observed effects to the original intent. Use current source, Git or report evidence. Preserve the original operation ID for a recovered effect. Resume only the earliest eligible incomplete action. If the outcome or writer is uncertain, use a safe interim report or report the blocker in chat when the ledger itself is suspect.

~~~text
Resume SDLC execution <Jira key> / <execution ID> from <canonical root>.
The previous chat has stopped. Reconcile the latest valid checkpoint, actual branch,
approval scope and any unresolved operation before taking action.
~~~

If 09 is stale, validate the chain before rebuilding the view. If canonical state is missing, preserve the existing records and resolve with the owner. See [recovery contract](../../harness/recovery/resume.md) and [worked JUnit case](../10-walkthrough/interrupted-execution.md).

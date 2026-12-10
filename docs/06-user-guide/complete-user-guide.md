# Complete user guide

For an explicitly authorized schema 2 sandbox run, use the [AUTONOMOUS prompt and configuration](../jira-mcp.md#single-invocation). Historical stepwise examples use an explicitly approved rehearsal source.

## First execution

1. Install the workspace Markdown, verify tools and open the authorized checkout. Start Agent mode with the approved model and select the profile or explicit fallback. [Quick start](quick-start-guide.md)
2. Start with Jira key, source, approved root and project context. Correct unclear requirements in 01/08 and review the P03 inventory, P04 impact and P05 HLD/LLD for affected interfaces and constraints.
3. Review 06 scope, 07 suites and 08 traceability. At P08 approve or deny each applicable gate explicitly. Confirm branch and base SHA and use any separate tool consent. Keep execution ID and artifact location.
4. Monitor P09/P10 Git and diff evidence, and P11 tests. Check P12's current revision, focused and full build exit codes and fresh counts. Review 13/14 findings and 08 criterion results. At P17/P18 compare evaluation and final report with evidence.
5. To stop, request a safe pause. If you use the client's stop control mid-call, record what might still be running and follow the fresh-chat recovery procedure. The client's completion message does not prove an effect.

## Copy-ready operations

Prepend “The authorized canonical Git root is <verified absolute path>. Pin that root before file access.” Replace placeholders with approved values. The two start/resume entries manage workflow state. Drafting and focused reviews have the scope stated below.

### Requirements only

~~~text
Read .github/prompts/analyse-requirements.prompt.md for <Jira key> and <approved source>. Produce requirements and 08 rows in chat. Keep application files and Jira read-only.
~~~

### Architecture only

~~~text
Read .github/prompts/generate-design.prompt.md. Use <requirements>, <repository analysis> and <impact analysis>. Produce HLD, LLD and proposed scope with references. Stop at the draft.
~~~

### JUnit only

~~~text
Read .github/prompts/generate-junit.prompt.md. Use <LLD, criteria and conventions>. Draft tests or a proposed patch in chat. Apply workspace edits only if I supply valid P08 test-path approval and current branch evidence.
~~~

### Code review

~~~text
Read .github/agents/code-review.agent.md and apply its role to <approved current diff and evidence>. Report findings and severity in chat. Keep source and tests read-only.
~~~

### Security review

~~~text
Read .github/agents/security-review.agent.md. Examine <scope and current diff> defensively. Report controls, risks, location and mitigations. Use scoped read-only inspection.
~~~

### Evaluate

~~~text
Read .github/prompts/evaluate-execution.prompt.md. Score <execution folder>, with mode <mode> and current revision <SHA plus dirty inputs>. Apply hard failures and cite evidence.
~~~

### Resume

~~~text
Read .github/prompts/resume-sdlc.prompt.md. Resume <Jira key> / <execution ID>. The old writer is stopped. Reconcile current Git, approval, pending effects and checkpoint chain first.
~~~

### Pause

~~~text
Pause <execution ID> before further effects. Record the last safe generation and unresolved operation or report if persistence cannot be completed.
~~~

### Reject approval

~~~text
I deny <approval ID or operation> for <execution ID>. Record the decision, preserve work and report the blocker.
~~~

### Restart a failed phase

~~~text
Resume <Jira key> / <execution ID>. Reconcile the <phase> failure and attempt counter. Reenter only if evidence and current approval permit it. Report what needs renewal.
~~~

### New story

~~~text
Start a new execution for <Jira key> following .github/prompts/execute-sdlc.prompt.md. Allocate a distinct execution ID and pause for scoped approval.
~~~

### Locate and read evidence

~~~text
For <Jira key>/<execution ID>, show the authorized artifact folder, validated generation, approval, evidence and blocked decisions. Use scoped read-only inspection.
~~~

See [approval policy](../../harness/policies/governance.md) and [recovery steps](resume-execution-guide.md).

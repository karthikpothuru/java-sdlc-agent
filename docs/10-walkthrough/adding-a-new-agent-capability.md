# Adding an agent capability

The API contract-testing extension is a proposed worked example. The current package can plan and invoke an approved project runner. It does not ship a contract-test tool.

1. Decide whether P07/P12 can cover the change without a new phase. Identify actual interface baseline, provider, fixture, runner authorization and evidence format.
2. Define the new skill contract using [the sample skill](../07-developer-guide/skill-development-guide.md). Bind it to [Test Engineer](../../.github/agents/testing.agent.md) and update [handoffs](../../harness/workflows/handoffs.md).
3. Add contract case IDs to 07 and 08; map the approved command and revision-bound results to 12. Define stale or absent result as missing verification. Use approval and checkpoint rules for the tool call.
4. Rehearse a pass, contract failure, stale report, denied runner and fresh chat recovery. Verify actual capability in a disposable environment.
5. Roll back the skill reference, gate and evidence schema together if the change fails. Preserve existing historical reports and current approvals.

For other extensions see [all 35 impact mappings](../08-maintenance/enhancement-impact-matrix.md).

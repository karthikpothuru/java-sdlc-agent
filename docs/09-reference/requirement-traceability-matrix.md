# Package requirement traceability

This matrix traces package capabilities to authored contracts and independent evidence. For execution-specific requirements use [artifact 08 template](../../harness/templates/requirements-traceability.md).

| ID | Capability requirement | Implementation | Validation and gap |
|---|---|---|---|
| R01 | Select authorized root, project and tools | [Capabilities](../../harness/tools/capabilities.md), [boundary](../../harness/tools/workspace-boundary.md) | Static, prior observed runs and one reported out-of-root read |
| R02 | Resolve Jira story with read scope | [Jira skill](../../.github/skills/jira-integration/SKILL.md) | Synthetic export verified, live MCP pending |
| R03 | Design, plan and trace change | [P02–P07](../../harness/workflows/sdlc.md), [templates](../../harness/templates/README.md) | Historical artifact trail |
| R04 | Require scoped human decisions | [Governance](../../harness/policies/governance.md), [register](../../harness/templates/approval-register.md) | Historical P08 pause and recorded gates |
| R05 | Apply bounded Git and Java/test edits | [Git skill](../../.github/skills/git-operations/SKILL.md), [development](../../.github/skills/java-development/SKILL.md), [JUnit generation](../../.github/skills/junit-generation/SKILL.md) | Historical SDLC-101 and bounded development resume |
| R06 | Verify tests/build and bound repairs | [Test execution](../../.github/skills/test-execution/SKILL.md), [failure analysis](../../.github/skills/failure-analysis/SKILL.md) | Maven/JUnit observed, Gradle and full newer-format run unverified |
| R07 | Review, accept, evaluate and report | [Roles](../../harness/workflows/handoffs.md), [rubric](../../harness/evaluations/rubric.md) | Historical P18 evidence, latest rubric validated statically |
| R08 | Persist, isolate and resume execution | [Checkpoints](../../harness/memory/checkpoints.md), [recovery](../../harness/recovery/resume.md) | Bounded live M01/M02 recovery, schema/boundary issues open |
| R09 | Preserve sanitized audit evidence | [Evidence](../../harness/observability/evidence.md), [retention](../../harness/memory/model.md) | Logs observed, no automated audit or tamper resistance |

See [project status](../../PROJECT-STATUS.md) and [documentation coverage](../DOCUMENTATION-STATUS.md).

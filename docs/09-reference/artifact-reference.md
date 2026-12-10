# Artifact reference

Artifact templates become run files beneath `artifacts/<story-key>/<execution-id>/` by default. Use same-run relative links and separately validated workspace evidence. The orchestrator writes shared run artifacts from scoped handoff outputs, and the operator reviews scope/approvals and final evidence.

| Runtime filename | Template | Producer and purpose |
|---|---|---|
| `01-requirements-analysis.md` | [requirements-analysis.md](../../harness/templates/requirements-analysis.md) | P02 requirements and decisions |
| `02-repository-analysis.md` | [repository-analysis.md](../../harness/templates/repository-analysis.md) | P03 repo shape and baseline |
| `03-impact-analysis.md` | [impact-analysis.md](../../harness/templates/impact-analysis.md) | P04 impact map and boundaries |
| `04-high-level-design.md` | [high-level-design.md](../../harness/templates/high-level-design.md) | P05 component design |
| `05-low-level-design.md` | [low-level-design.md](../../harness/templates/low-level-design.md) | P05 low-level contracts |
| `06-implementation-plan.md` | [implementation-plan.md](../../harness/templates/implementation-plan.md) | P06 scoped plan |
| `07-test-plan.md` | [test-plan.md](../../harness/templates/test-plan.md) | P07 cases and runner |
| `08-requirements-traceability.md` | [requirements-traceability.md](../../harness/templates/requirements-traceability.md) | P02 initial criteria; P05/P07/P10–P12/P16 add evidence |
| `09-execution-state.md` | [execution-state.md](../../harness/templates/execution-state.md) | Every verified checkpoint projection |
| `10-approval-register.md` | [approval-register.md](../../harness/templates/approval-register.md) | P08 and all approval changes |
| `11-execution-log.md` | [execution-log.md](../../harness/templates/execution-log.md) | Every phase event and effect |
| `12-test-execution-report.md` | [test-execution-report.md](../../harness/templates/test-execution-report.md) | P12 current test/build observations |
| `13-code-review-report.md` | [code-review-report.md](../../harness/templates/code-review-report.md) | P14 code and test findings |
| `14-security-review-report.md` | [security-review-report.md](../../harness/templates/security-review-report.md) | P15 changed security controls |
| `15-code-modification-report.md` | [code-modification-report.md](../../harness/templates/code-modification-report.md) | P10/P18 modified file and diff inventory |
| `16-agent-evaluation-report.md` | [agent-evaluation-report.md](../../harness/templates/agent-evaluation-report.md) | P17 rubric and hard failures |
| `17-final-execution-report.md` | [final-execution-report.md](../../harness/templates/final-execution-report.md) | P18 final or separately recorded halted disposition |

## Supplemental records

- [checkpoint](../../harness/templates/checkpoint.md)
- [project-context](../../harness/templates/project-context.md)
- [requirement-context](../../harness/templates/requirement-context.md)
- [repository-context](../../harness/templates/repository-context.md)
- [architecture-context](../../harness/templates/architecture-context.md)
- [decision-register](../../harness/templates/decision-register.md)
- [failure-history](../../harness/templates/failure-history.md)
- [session-summary](../../harness/templates/session-summary.md)
- [context-manifest](../../harness/templates/context-manifest.md)
- [agent-activity-log](../../harness/templates/agent-activity-log.md)
- [tool-execution-log](../../harness/templates/tool-execution-log.md)
- [error-register](../../harness/templates/error-register.md)

Generations use `checkpoints/<six-digit-generation>.md`. Current 09 may lag interruption. Stable operation IDs link 11 events and generations. Local approval, evidence and retention rules govern dissemination. See [canonical artifact catalog](../../harness/templates/README.md) and [reading order](../06-user-guide/artifact-reading-guide.md).

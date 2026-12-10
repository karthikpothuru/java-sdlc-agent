# Artifact creation and lineage

The catalog names 17 numbered records and supplementary templates. The orchestrator copies an applicable template to the authorized run folder, replacing placeholder guidance with observed data. References within a run stay relative to its folder. Source files cited by an artifact must resolve inside the pinned workspace, and actual checked revision must accompany results.

````markdown
| Execution filename | Template |
|---|---|
| `01-requirements-analysis.md` | [requirements-analysis](requirements-analysis.md) |
| `02-repository-analysis.md` | [repository-analysis](repository-analysis.md) |
| `03-impact-analysis.md` | [impact-analysis](impact-analysis.md) |
| `04-high-level-design.md` | [high-level-design](high-level-design.md) |
| `05-low-level-design.md` | [low-level-design](low-level-design.md) |
| `06-implementation-plan.md` | [implementation-plan](implementation-plan.md) |
| `07-test-plan.md` | [test-plan](test-plan.md) |
| `08-requirements-traceability.md` | [requirements-traceability](requirements-traceability.md) |
| `09-execution-state.md` | [execution-state](execution-state.md) |
| `10-approval-register.md` | [approval-register](approval-register.md) |
| `11-execution-log.md` | [execution-log](execution-log.md) |
| `12-test-execution-report.md` | [test-execution-report](test-execution-report.md) |
| `13-code-review-report.md` | [code-review-report](code-review-report.md) |
| `14-security-review-report.md` | [security-review-report](security-review-report.md) |
| `15-code-modification-report.md` | [code-modification-report](code-modification-report.md) |
| `16-agent-evaluation-report.md` | [agent-evaluation-report](agent-evaluation-report.md) |
| `17-final-execution-report.md` | [final-execution-report](final-execution-report.md) |
````

Read 01→08 for requirement and design lineage, 09→11 for phase/authority/event lineage, 12→15 for current tool and review evidence, and 16→17 for scoring and outcome. 09 is a projection; checkpoint generations are not an eighteenth numbered artifact. A paused or failed run can have interim reporting and still leave phases ineligible. If a required artifact is missing or stale, the corresponding gate or evidence claim cannot be accepted.

[Artifact index source](../12-source-walkthrough/observability/templates/README.md) · [individual template walkthroughs](../12-source-walkthrough/README.md) · [operator artifact reference](../09-reference/artifact-reference.md).

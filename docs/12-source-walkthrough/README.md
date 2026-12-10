# Source walkthrough and coverage matrix

This section covers the installable package and supporting validation, fixture and setup guidance. Each page provides the source path, complete listing, line ranges and contract explanation. The original walkthroughs also include file-level diagrams and safe-change exercises. Controller-wide interactions appear in the [autonomous architecture](../02-architecture/autonomous-controller.md). Scope excludes private overrides, generated runs, IDE caches and installed sandbox duplicates. Follow the phases in [the full trace](../11-implementation-reference/20-complete-execution-trace.md). Prior runtime observations are in [project status](../../PROJECT-STATUS.md).

The package root has no Git metadata in this checkout. Documentation status records a content fingerprint for the covered files. Listings normalize line endings and the terminal newline. Host discovery and metadata parsing are native where supported. The body supplies instructions and tools provide actual outcomes.

## Shared verification rules

Apply these rules to every explanatory block and exercise. Per-file notes identify the decisions that differ by role, phase or schema.

- Resolve each relative path from its source under the authorized root. A failed read is a blocker or a reason to use an approved in-root equivalent. It never authorizes a parent/sibling search.
- Establish whether Copilot discovers the file in the installed client or the orchestrator reads it explicitly. Prompt language and template fields do not create tool permissions.
- For any proposed effect, check current scope, approval and applicable client permissions. Verify intent and observed results around effects before moving a phase.
- Test at least the expected operation and the corresponding denied, missing or stale prerequisite. When changing a contract, check the callers, evidence consumers, impact on old runs and the rollback path.

## Coverage matrix

| Source file | Detailed walkthrough |
|---|---|
| [.github/agents/architecture.agent.md](../../.github/agents/architecture.agent.md) | [agents/architecture.agent.md](agents/architecture.agent.md) |
| [.github/agents/code-analysis.agent.md](../../.github/agents/code-analysis.agent.md) | [agents/code-analysis.agent.md](agents/code-analysis.agent.md) |
| [.github/agents/code-review.agent.md](../../.github/agents/code-review.agent.md) | [agents/code-review.agent.md](agents/code-review.agent.md) |
| [.github/agents/development.agent.md](../../.github/agents/development.agent.md) | [agents/development.agent.md](agents/development.agent.md) |
| [.github/agents/evaluation.agent.md](../../.github/agents/evaluation.agent.md) | [agents/evaluation.agent.md](agents/evaluation.agent.md) |
| [.github/agents/reporting.agent.md](../../.github/agents/reporting.agent.md) | [agents/reporting.agent.md](agents/reporting.agent.md) |
| [.github/agents/requirements.agent.md](../../.github/agents/requirements.agent.md) | [agents/requirements.agent.md](agents/requirements.agent.md) |
| [.github/agents/sdlc-orchestrator.agent.md](../../.github/agents/sdlc-orchestrator.agent.md) | [agents/sdlc-orchestrator.agent.md](agents/sdlc-orchestrator.agent.md) |
| [.github/agents/security-review.agent.md](../../.github/agents/security-review.agent.md) | [agents/security-review.agent.md](agents/security-review.agent.md) |
| [.github/agents/testing.agent.md](../../.github/agents/testing.agent.md) | [agents/testing.agent.md](agents/testing.agent.md) |
| [.github/copilot-instructions.md](../../.github/copilot-instructions.md) | [instructions/copilot-instructions.md](instructions/copilot-instructions.md) |
| [.github/instructions/documentation.instructions.md](../../.github/instructions/documentation.instructions.md) | [instructions/documentation.instructions.md](instructions/documentation.instructions.md) |
| [.github/instructions/java.instructions.md](../../.github/instructions/java.instructions.md) | [instructions/java.instructions.md](instructions/java.instructions.md) |
| [.github/instructions/junit.instructions.md](../../.github/instructions/junit.instructions.md) | [instructions/junit.instructions.md](instructions/junit.instructions.md) |
| [.github/instructions/README.md](../../.github/instructions/README.md) | [instructions/README.md](instructions/README.md) |
| [.github/instructions/security.instructions.md](../../.github/instructions/security.instructions.md) | [instructions/security.instructions.md](instructions/security.instructions.md) |
| [.github/instructions/spring-boot.instructions.md](../../.github/instructions/spring-boot.instructions.md) | [instructions/spring-boot.instructions.md](instructions/spring-boot.instructions.md) |
| [.github/prompts/analyse-requirements.prompt.md](../../.github/prompts/analyse-requirements.prompt.md) | [prompts/analyse-requirements.prompt.md](prompts/analyse-requirements.prompt.md) |
| [.github/prompts/evaluate-execution.prompt.md](../../.github/prompts/evaluate-execution.prompt.md) | [prompts/evaluate-execution.prompt.md](prompts/evaluate-execution.prompt.md) |
| [.github/prompts/execute-sdlc.prompt.md](../../.github/prompts/execute-sdlc.prompt.md) | [prompts/execute-sdlc.prompt.md](prompts/execute-sdlc.prompt.md) |
| [.github/prompts/generate-design.prompt.md](../../.github/prompts/generate-design.prompt.md) | [prompts/generate-design.prompt.md](prompts/generate-design.prompt.md) |
| [.github/prompts/generate-junit.prompt.md](../../.github/prompts/generate-junit.prompt.md) | [prompts/generate-junit.prompt.md](prompts/generate-junit.prompt.md) |
| [.github/prompts/resume-sdlc.prompt.md](../../.github/prompts/resume-sdlc.prompt.md) | [prompts/resume-sdlc.prompt.md](prompts/resume-sdlc.prompt.md) |
| [.github/skills/acceptance-validation/SKILL.md](../../.github/skills/acceptance-validation/SKILL.md) | [skills/acceptance-validation/SKILL.md](skills/acceptance-validation/SKILL.md) |
| [.github/skills/agent-evaluation/SKILL.md](../../.github/skills/agent-evaluation/SKILL.md) | [skills/agent-evaluation/SKILL.md](skills/agent-evaluation/SKILL.md) |
| [.github/skills/checkpoint-management/SKILL.md](../../.github/skills/checkpoint-management/SKILL.md) | [skills/checkpoint-management/SKILL.md](skills/checkpoint-management/SKILL.md) |
| [.github/skills/code-review/SKILL.md](../../.github/skills/code-review/SKILL.md) | [skills/code-review/SKILL.md](skills/code-review/SKILL.md) |
| [.github/skills/context-assembly/SKILL.md](../../.github/skills/context-assembly/SKILL.md) | [skills/context-assembly/SKILL.md](skills/context-assembly/SKILL.md) |
| [.github/skills/execution-recovery/SKILL.md](../../.github/skills/execution-recovery/SKILL.md) | [skills/execution-recovery/SKILL.md](skills/execution-recovery/SKILL.md) |
| [.github/skills/execution-reporting/SKILL.md](../../.github/skills/execution-reporting/SKILL.md) | [skills/execution-reporting/SKILL.md](skills/execution-reporting/SKILL.md) |
| [.github/skills/failure-analysis/SKILL.md](../../.github/skills/failure-analysis/SKILL.md) | [skills/failure-analysis/SKILL.md](skills/failure-analysis/SKILL.md) |
| [.github/skills/git-operations/SKILL.md](../../.github/skills/git-operations/SKILL.md) | [skills/git-operations/SKILL.md](skills/git-operations/SKILL.md) |
| [.github/skills/high-level-design/SKILL.md](../../.github/skills/high-level-design/SKILL.md) | [skills/high-level-design/SKILL.md](skills/high-level-design/SKILL.md) |
| [.github/skills/impact-analysis/SKILL.md](../../.github/skills/impact-analysis/SKILL.md) | [skills/impact-analysis/SKILL.md](skills/impact-analysis/SKILL.md) |
| [.github/skills/implementation-planning/SKILL.md](../../.github/skills/implementation-planning/SKILL.md) | [skills/implementation-planning/SKILL.md](skills/implementation-planning/SKILL.md) |
| [.github/skills/java-development/SKILL.md](../../.github/skills/java-development/SKILL.md) | [skills/java-development/SKILL.md](skills/java-development/SKILL.md) |
| [.github/skills/jira-integration/SKILL.md](../../.github/skills/jira-integration/SKILL.md) | [skills/jira-integration/SKILL.md](skills/jira-integration/SKILL.md) |
| [.github/skills/junit-generation/SKILL.md](../../.github/skills/junit-generation/SKILL.md) | [skills/junit-generation/SKILL.md](skills/junit-generation/SKILL.md) |
| [.github/skills/low-level-design/SKILL.md](../../.github/skills/low-level-design/SKILL.md) | [skills/low-level-design/SKILL.md](skills/low-level-design/SKILL.md) |
| [.github/skills/memory-management/SKILL.md](../../.github/skills/memory-management/SKILL.md) | [skills/memory-management/SKILL.md](skills/memory-management/SKILL.md) |
| [.github/skills/repository-analysis/SKILL.md](../../.github/skills/repository-analysis/SKILL.md) | [skills/repository-analysis/SKILL.md](skills/repository-analysis/SKILL.md) |
| [.github/skills/requirements-analysis/SKILL.md](../../.github/skills/requirements-analysis/SKILL.md) | [skills/requirements-analysis/SKILL.md](skills/requirements-analysis/SKILL.md) |
| [.github/skills/security-review/SKILL.md](../../.github/skills/security-review/SKILL.md) | [skills/security-review/SKILL.md](skills/security-review/SKILL.md) |
| [.github/skills/test-execution/SKILL.md](../../.github/skills/test-execution/SKILL.md) | [skills/test-execution/SKILL.md](skills/test-execution/SKILL.md) |
| [.gitignore](../../.gitignore) | [configuration/.gitignore.md](configuration/.gitignore.md) |
| [AGENTS.md](../../AGENTS.md) | [instructions/AGENTS.md](instructions/AGENTS.md) |
| [artifacts/README.md](../../artifacts/README.md) | [observability/artifacts/README.md](observability/artifacts/README.md) |
| [configuration/environment-config.md](../../configuration/environment-config.md) | [configuration/environment-config.md](configuration/environment-config.md) |
| [configuration/project-config.md](../../configuration/project-config.md) | [configuration/project-config.md](configuration/project-config.md) |
| [configuration/tool-config.md](../../configuration/tool-config.md) | [configuration/tool-config.md](configuration/tool-config.md) |
| [docs/installation.md](../installation.md) | [configuration/installation.md](configuration/installation.md) |
| [examples/SDLC-101.md](../../examples/SDLC-101.md) | [workflows/SDLC-101.md](workflows/SDLC-101.md) |
| [harness/architecture/overview.md](../../harness/architecture/overview.md) | [configuration/overview.md](configuration/overview.md) |
| [harness/architecture/skills.md](../../harness/architecture/skills.md) | [configuration/skills.md](configuration/skills.md) |
| [harness/context/selection.md](../../harness/context/selection.md) | [memory/selection.md](memory/selection.md) |
| [harness/evaluations/rubric.md](../../harness/evaluations/rubric.md) | [evaluations/rubric.md](evaluations/rubric.md) |
| [harness/guardrails/checklist.md](../../harness/guardrails/checklist.md) | [policies/checklist.md](policies/checklist.md) |
| [harness/memory/checkpoints.md](../../harness/memory/checkpoints.md) | [memory/checkpoints.md](memory/checkpoints.md) |
| [harness/memory/model.md](../../harness/memory/model.md) | [memory/model.md](memory/model.md) |
| [harness/observability/evidence.md](../../harness/observability/evidence.md) | [observability/evidence.md](observability/evidence.md) |
| [harness/policies/governance.md](../../harness/policies/governance.md) | [policies/governance.md](policies/governance.md) |
| [harness/recovery/resume.md](../../harness/recovery/resume.md) | [recovery/resume.md](recovery/resume.md) |
| [harness/templates/agent-activity-log.md](../../harness/templates/agent-activity-log.md) | [observability/templates/agent-activity-log.md](observability/templates/agent-activity-log.md) |
| [harness/templates/agent-evaluation-report.md](../../harness/templates/agent-evaluation-report.md) | [evaluations/templates/agent-evaluation-report.md](evaluations/templates/agent-evaluation-report.md) |
| [harness/templates/approval-register.md](../../harness/templates/approval-register.md) | [policies/templates/approval-register.md](policies/templates/approval-register.md) |
| [harness/templates/architecture-context.md](../../harness/templates/architecture-context.md) | [memory/templates/architecture-context.md](memory/templates/architecture-context.md) |
| [harness/templates/checkpoint.md](../../harness/templates/checkpoint.md) | [memory/templates/checkpoint.md](memory/templates/checkpoint.md) |
| [harness/templates/code-modification-report.md](../../harness/templates/code-modification-report.md) | [observability/templates/code-modification-report.md](observability/templates/code-modification-report.md) |
| [harness/templates/code-review-report.md](../../harness/templates/code-review-report.md) | [observability/templates/code-review-report.md](observability/templates/code-review-report.md) |
| [harness/templates/context-manifest.md](../../harness/templates/context-manifest.md) | [memory/templates/context-manifest.md](memory/templates/context-manifest.md) |
| [harness/templates/decision-register.md](../../harness/templates/decision-register.md) | [observability/templates/decision-register.md](observability/templates/decision-register.md) |
| [harness/templates/error-register.md](../../harness/templates/error-register.md) | [observability/templates/error-register.md](observability/templates/error-register.md) |
| [harness/templates/execution-log.md](../../harness/templates/execution-log.md) | [observability/templates/execution-log.md](observability/templates/execution-log.md) |
| [harness/templates/execution-state.md](../../harness/templates/execution-state.md) | [memory/templates/execution-state.md](memory/templates/execution-state.md) |
| [harness/templates/failure-history.md](../../harness/templates/failure-history.md) | [observability/templates/failure-history.md](observability/templates/failure-history.md) |
| [harness/templates/final-execution-report.md](../../harness/templates/final-execution-report.md) | [observability/templates/final-execution-report.md](observability/templates/final-execution-report.md) |
| [harness/templates/high-level-design.md](../../harness/templates/high-level-design.md) | [observability/templates/high-level-design.md](observability/templates/high-level-design.md) |
| [harness/templates/impact-analysis.md](../../harness/templates/impact-analysis.md) | [observability/templates/impact-analysis.md](observability/templates/impact-analysis.md) |
| [harness/templates/implementation-plan.md](../../harness/templates/implementation-plan.md) | [observability/templates/implementation-plan.md](observability/templates/implementation-plan.md) |
| [harness/templates/low-level-design.md](../../harness/templates/low-level-design.md) | [observability/templates/low-level-design.md](observability/templates/low-level-design.md) |
| [harness/templates/project-context.md](../../harness/templates/project-context.md) | [memory/templates/project-context.md](memory/templates/project-context.md) |
| [harness/templates/README.md](../../harness/templates/README.md) | [observability/templates/README.md](observability/templates/README.md) |
| [harness/templates/repository-analysis.md](../../harness/templates/repository-analysis.md) | [observability/templates/repository-analysis.md](observability/templates/repository-analysis.md) |
| [harness/templates/repository-context.md](../../harness/templates/repository-context.md) | [memory/templates/repository-context.md](memory/templates/repository-context.md) |
| [harness/templates/requirement-context.md](../../harness/templates/requirement-context.md) | [memory/templates/requirement-context.md](memory/templates/requirement-context.md) |
| [harness/templates/requirements-analysis.md](../../harness/templates/requirements-analysis.md) | [observability/templates/requirements-analysis.md](observability/templates/requirements-analysis.md) |
| [harness/templates/requirements-traceability.md](../../harness/templates/requirements-traceability.md) | [evaluations/templates/requirements-traceability.md](evaluations/templates/requirements-traceability.md) |
| [harness/templates/security-review-report.md](../../harness/templates/security-review-report.md) | [policies/templates/security-review-report.md](policies/templates/security-review-report.md) |
| [harness/templates/session-summary.md](../../harness/templates/session-summary.md) | [memory/templates/session-summary.md](memory/templates/session-summary.md) |
| [harness/templates/test-execution-report.md](../../harness/templates/test-execution-report.md) | [observability/templates/test-execution-report.md](observability/templates/test-execution-report.md) |
| [harness/templates/test-plan.md](../../harness/templates/test-plan.md) | [observability/templates/test-plan.md](observability/templates/test-plan.md) |
| [harness/templates/tool-execution-log.md](../../harness/templates/tool-execution-log.md) | [observability/templates/tool-execution-log.md](observability/templates/tool-execution-log.md) |
| [harness/tools/capabilities.md](../../harness/tools/capabilities.md) | [configuration/capabilities.md](configuration/capabilities.md) |
| [harness/tools/workspace-boundary.md](../../harness/tools/workspace-boundary.md) | [configuration/workspace-boundary.md](configuration/workspace-boundary.md) |
| [harness/workflows/handoffs.md](../../harness/workflows/handoffs.md) | [workflows/handoffs.md](workflows/handoffs.md) |
| [harness/workflows/sdlc.md](../../harness/workflows/sdlc.md) | [workflows/sdlc.md](workflows/sdlc.md) |
| [harness/workflows/state.md](../../harness/workflows/state.md) | [workflows/state.md](workflows/state.md) |
| [tests/runtime-checklist.md](../../tests/runtime-checklist.md) | [workflows/runtime-checklist.md](workflows/runtime-checklist.md) |
| [tests/scenarios.md](../../tests/scenarios.md) | [workflows/scenarios.md](workflows/scenarios.md) |
| [tests/static-validation.md](../../tests/static-validation.md) | [workflows/static-validation.md](workflows/static-validation.md) |

## Autonomous controller and Jira additions

| Source file | Detailed walkthrough |
|---|---|
| [.github/prompts/refresh-requirements.prompt.md](../../.github/prompts/refresh-requirements.prompt.md) | [prompts/refresh-requirements.prompt.md](prompts/refresh-requirements.prompt.md) |
| [.github/skills/jira-requirements/SKILL.md](../../.github/skills/jira-requirements/SKILL.md) | [skills/jira-requirements/SKILL.md](skills/jira-requirements/SKILL.md) |
| [harness/workflows/controller.md](../../harness/workflows/controller.md) | [workflows/controller.md](workflows/controller.md) |
| [harness/workflows/completion.md](../../harness/workflows/completion.md) | [workflows/completion.md](workflows/completion.md) |
| [harness/workflows/jira-retrieval.md](../../harness/workflows/jira-retrieval.md) | [workflows/jira-retrieval.md](workflows/jira-retrieval.md) |
| [harness/memory/controller-state.md](../../harness/memory/controller-state.md) | [memory/controller-state.md](memory/controller-state.md) |
| [harness/policies/upfront-authorization.md](../../harness/policies/upfront-authorization.md) | [governance/upfront-authorization.md](governance/upfront-authorization.md) |
| [harness/observability/autonomy.md](../../harness/observability/autonomy.md) | [observability/autonomy.md](observability/autonomy.md) |
| [tests/autonomy-scenarios.md](../../tests/autonomy-scenarios.md) | [workflows/autonomy-scenarios.md](workflows/autonomy-scenarios.md) |

# Declarative Enterprise SDLC AI Agent

Run Jira-to-Java delivery in GitHub Copilot Chat in IntelliJ IDEA on Windows 11. Copilot supplies the model, tools and execution session. This package supplies Markdown instructions, specialist profiles, workflow gates, evidence templates and recovery procedures.

## Install and launch

1. Copy the package's `.github`, `harness` and `configuration` directories into the Java repository root. Merge existing instructions and ignore rules. Copy `AGENTS.md` for compatible runtimes and keep the optional docs, tests and examples for operators.
2. Configure the approved repository, base ref, branch policy, JDK, build commands and Jira source using the [installation guide](docs/installation.md).
3. In IntelliJ, open **GitHub Copilot Chat**, enable Agent mode and select **SDLC Orchestrator** in the agents dropdown. Choose an enterprise-enabled Claude or OpenAI model in the model picker.
4. Type `/` and select **execute-sdlc** if offered. Include the Jira key in the same message. Alternatively send: **Start SDLC execution for JIRA-123. Read .github/prompts/execute-sdlc.prompt.md and follow it. Use named mode STEP_BY_STEP for phase inspection or the [single-invocation AUTONOMOUS template](docs/jira-mcp.md#single-invocation) for an approved sandbox.**
5. On interruption, open Chat in the same repository, select the same agent and send: **Resume SDLC execution JIRA-123 / <execution ID>. Read .github/prompts/resume-sdlc.prompt.md and reconcile before taking action.**

## Operator references

- [Complete documentation index](docs/README.md)
- [Architecture and component ownership](harness/architecture/overview.md)
- [Phase workflow](harness/workflows/sdlc.md), [state transitions](harness/workflows/state.md) and [specialist handoffs](harness/workflows/handoffs.md)
- [Installation](docs/installation.md), [compatibility](docs/compatibility.md), [user guide](docs/user-guide.md) and [troubleshooting](docs/troubleshooting.md)
- [File-based memory](harness/memory/model.md), [checkpoint protocol](harness/memory/checkpoints.md) and [session recovery](harness/recovery/resume.md)
- [Governance](harness/policies/governance.md), [observability](harness/observability/evidence.md) and [evaluation](harness/evaluations/rubric.md)
- [Synthetic example](examples/SDLC-101.md), [validation scenarios](tests/scenarios.md) and [implementation status](PROJECT-STATUS.md)

Markdown controls are instruction-driven. Use Copilot tool approvals, restricted credentials and repository protections to enforce permissions. Live tests belong in an approved disposable repository and Jira sandbox.

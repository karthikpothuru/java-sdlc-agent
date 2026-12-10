# Repository structure

| Location | Role | Entry for a maintainer |
|---|---|---|
| `.github/agents`, `.github/prompts`, `.github/skills`, `.github/instructions` | Runtime-facing Markdown and behaviors | [Master profile](../../.github/agents/sdlc-orchestrator.agent.md) |
| `harness/` | Architecture, context, memory, workflow, policy, recovery, tools, evaluation, observability and templates | [Architecture overview](../../harness/architecture/overview.md) |
| `configuration/` | Tool, project and environment instructions | [Project contract](../../configuration/project-config.md) |
| `tests/`, `examples/` | Static/rehearsal/live verification contracts and synthetic story | [Static checklist](../../tests/static-validation.md) · [Story](../../examples/SDLC-101.md) |
| `artifacts/` | Ignored protected run state by default, plus operator notes where supplied | [Run folder policy](../../artifacts/README.md) |
| `sandbox-sdlc-101-rerun/`, `sandbox-phase4-live/` | Local validation copies with Java application code and evidence | [Validation history](../../PROJECT-STATUS.md) |
| `docs/` | Operator and maintainer documentation | [Documentation index](../README.md) |

Treat sandbox copies as historical/experimental fixtures. Modify the installable package through reviewed change, then copy it into a disposable target for validation. See [file catalog](complete-file-catalog.md).

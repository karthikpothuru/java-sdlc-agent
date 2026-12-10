# Technology stack

| Layer | Current baseline | Responsibility |
|---|---|---|
| Authoring and contracts | Markdown with YAML frontmatter for skills/profiles and scoped instructions | Repository contributors maintain instructions and schemas |
| IDE and agent host | IntelliJ IDEA, GitHub Copilot Agent mode on Windows baseline | Provides chat, model/tool selection, editing and consent |
| Working project | Java, optionally Spring Boot | Project defines its source layout, JDK and build |
| Tooling | Git, approved PowerShell, Maven or Gradle, JUnit | Emits Git/build/test observations |
| External requirements | Approved Jira read integration via optional MCP or sanitized export | Separate identity and data governance |
| Run storage | Ignored local Markdown and approved supporting tool reports | Orchestrator verifies writes and operator manages retention |

The live bounded record used IntelliJ IDEA 2026.2.4, Copilot 1.22.0-261, Fusion Standard Agent mode, Maven 3.10.0 and JDK 17.0.12. The observed combination is evidence for that test, not a package-wide minimum. See [live record](../../artifacts/phase4-live-validation-20261208.md) and [project constraints](../../configuration/project-config.md).

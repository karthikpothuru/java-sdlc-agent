# Prerequisites

- Use IntelliJ IDEA, an organization-approved compatible Copilot plugin, an entitled GitHub account and an enabled model. Confirm the actual client version and available features with your administrator. The recorded trial used IntelliJ IDEA 2026.2.4 and Copilot 1.22.0-261. This is an observed baseline. [GitHub installation documentation](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/set-up-copilot/install-copilot-extension?tool=jetbrains) · [Plugin version compatibility](https://plugins.jetbrains.com/plugin/17718-github-copilot/versions) · [Live test record](../../artifacts/phase4-live-validation-20261208.md)
- Install Git and the JDK expected by the target project. Identify its approved Maven or Gradle runner, required suites, wrapper and report paths. Keep use and dependency access inside project policy.
- Obtain approved root and base ref, branch naming policy, expected source/test scope and permitted commands. Use a read-only Jira identity and authorized tenant/project or a sanitized operator export.
- Provide an ignored local artifact location, data classification, responsible owner and retention decision. Enable applicable client consent and limited tool scope.

Read [environment](../../configuration/environment-config.md), [project configuration](../../configuration/project-config.md) and [tool configuration](../../configuration/tool-config.md) before the first run. Proceed to [installation](installation-guide.md).

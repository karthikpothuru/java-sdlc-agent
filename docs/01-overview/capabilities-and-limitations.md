# Capabilities and limitations

| Capability | Status and provider | Practical limit |
|---|---|---|
| Jira-to-Java phase flow, scoped approval, branch, source, JUnit, reporting | Implemented by Markdown contracts. A historical synthetic-export sandbox run recorded P18 and eight passed tests under an earlier state format. | No full run on the current format is established by that history. |
| File-based memory and checkpoints | Implemented. Bounded live development and focused JUnit cases showed adoption without replay. | Broader recovery scenarios are static or unverified. Open path-boundary and metadata issues remain. |
| Jira MCP | Integration instructions implemented. Copilot and the configured server supply tools and authentication. | Live provider integration remains unverified. |
| Specialists | Nine role contracts implemented, with sequential use in the main chat as the baseline. | Independent read-only native delegation requires installed-client proof. Parallel state writers are disallowed. |
| Other runtime capabilities | Copilot supplies model calls, native tools, client consent and optional customization discovery. Git, Maven/Gradle and JUnit supply verification. | Verification depends on client, policy, project trust and observed build evidence. Gradle is described and lacks the cited Maven sandbox evidence. |
| Automated governance or telemetry | File-based instructions and evidence templates exist. Automated validation, tamper-resistant audit and OpenTelemetry are future enhancements. | No guaranteed state machine, atomic writes, locking, automatic persistence, autonomous daemon or first-class scanner integration. |

A live result applies to the tested revision and scenario. A static check validates contracts and references. A simulated outcome is illustrative. Source of record is [project status](../../PROJECT-STATUS.md). See [known issues](../08-maintenance/known-issues.md) and [runtime compatibility](../09-reference/runtime-compatibility-matrix.md).

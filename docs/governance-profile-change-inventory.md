# Governance profile change inventory

## Master harness

These 32 package paths are included in the installed update.

- `.github/agents/sdlc-orchestrator.agent.md`
- `.github/prompts/execute-sdlc.prompt.md`
- `.github/prompts/resume-sdlc.prompt.md`
- `.github/skills/jira-integration/SKILL.md`
- `configuration/project-config.md`
- `configuration/tool-config.md`
- `docs/02-architecture/autonomous-controller.md`
- `docs/customer-api-sandbox-qualification.md`
- `docs/installation.md`
- `docs/jira-mcp.md`
- `docs/user-guide.md`
- `harness/evaluations/rubric.md`
- `harness/memory/checkpoints.md`
- `harness/memory/controller-state.md`
- `harness/memory/model.md`
- `harness/observability/autonomy.md`
- `harness/policies/governance-profiles.md`
- `harness/policies/governance.md`
- `harness/recovery/resume.md`
- `harness/templates/README.md`
- `harness/templates/approval-register.md`
- `harness/templates/checkpoint.md`
- `harness/templates/execution-state.md`
- `harness/templates/jira-profile-authorization.md`
- `harness/workflows/controller.md`
- `harness/workflows/jira-retrieval.md`
- `tests/autonomy-scenarios.md`
- `tests/governance-profile-scenarios.md`
- `tests/governance-profile-validation.md`
- `tests/runtime-checklist.md`
- `tests/scenarios.md`
- `tests/static-validation.md`

This inventory is a master-only maintenance record.

## Installed harness metadata

The application update adds changes to these two existing installation records.

- `docs/sdlc-harness-files.sha256`
- `docs/sdlc-harness-installation.md`

The installed inventory covers 120 package paths. It excludes the two installation metadata files and retains the two baseline companion-document link adaptations. The local installation commit on `main` is `b08f812412b50be40227df43fbda153876a7e969`, with direct parent `c38ad05f282d287cf878fc05898fd5fe79f25c82`. All 120 inventory hashes were verified against the checked-out and committed content. The checkout was clean after commit.

| Fingerprint | SHA-256 |
|---|---|
| Source snapshot for the 120 paths | `088e3e752f8c4dc54e48960fa4f942c8093cc34ddcfd1d84b6fb35704eee8c7f` |
| Installed snapshot for the 120 paths | `77b29833588370c6d3802b81046f762c92862e84bd0b85a2d07080ba4c22da1c` |

Fingerprints use ordinally sorted relative paths, a NUL, normalized UTF-8 file content with LF and a single final newline, and a NUL for each path.

## Validation evidence

- Static checks resolved 181 relative links from affected master files and 389 in the prepared installation. The staged package has 10 agent profiles, 22 skills, seven prompts, five scoped instructions, 18 ordered phases, 16 matching state transitions, 17 numbered artifact templates and a 100-point evaluation rubric.
- The governance and regression walkthroughs exercised 73 scenario cards in simulation.
- Offline Surefire ran all three `SandboxDataSourceTest` cases successfully on a scratch copy of the baseline compiled classes. A fresh Maven compilation was blocked by Windows access errors resolving cached JARs through the JDK ZIP filesystem. PostgreSQL integration and Copilot/Jira live qualification were outside this run.

[Simulated evaluations](../tests/governance-profile-validation.md) · [Qualification prompts](customer-api-sandbox-qualification.md)

# Installation guide

1. Open the exact authorized Git repository in IntelliJ IDEA and verify project identity. Select the required JDK and confirm project runner and test discovery without running unapproved code.
2. Merge the package's `.github`, `harness` and `configuration` trees into the repository root. Preserve existing team-specific sections, filenames and metadata. Follow existing review policy for conflicts. Include the link targets referenced by the installed profiles and guides, especially `docs/installation.md`, `docs/compatibility.md` and their linked checks in `tests/`. If you copy `AGENTS.md`, include its static checklist. Verify the resulting paths in the target before relying on those instructions. [Known fixture packaging issue](../08-maintenance/known-issues.md)
3. Merge ignore rules for artifacts, local Markdown overrides and local MCP configuration. Test an intended artifact path with authorized `git check-ignore`, check that generated artifacts are untracked, and keep approvals and secrets out of version control.
4. Review the nonsecret configuration and explicitly supply missing authority in chat. A sample is below.
5. Confirm Copilot customizations and tool access using [Copilot setup](github-copilot-setup.md). Verify with a bounded synthetic run.

~~~markdown
Repository: operator-verified canonical local checkout
Approved base: refs/heads/main
Branch naming: feature/<story>-<short-description>
Modules: catalog source and test paths only
JDK and runner: JDK 17; repository wrapper and approved focused/full commands
Jira: SDLC project, authorized sanitized export for smoke test
Artifacts: ignored artifacts directory, local access and owner-managed retention
Repairs: maximum 2 automatic edits for this project
~~~

This illustrative configuration does not grant authorization. See [configuration reference](../07-developer-guide/configuration-reference.md) and [existing installation notes](../installation.md).

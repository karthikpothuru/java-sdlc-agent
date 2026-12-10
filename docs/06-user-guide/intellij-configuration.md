# IntelliJ configuration

Open the target worktree as the project root, verify the Project view and Git root, and set the project's expected JDK and trusted build runner. Give Copilot an explicit root even when the project window title looks correct. Root discovery, tool default directories and UI selection are separate facts.

Use the workspace Customizations view for installed Markdown profiles. The documented tool configuration dialog allows selecting exposed tools for a custom profile. Existing profiles intentionally leave tool aliases unspecified. Configure actual site restrictions separately, keep runtime approvals enabled, and prefer sequential roles unless the installed client proves native read-only delegation. [GitHub custom agent tools](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-custom-agents?tool=jetbrains) · [Customization matrix](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)

Editor probe example: ask the orchestrator to list the one approved root, identify the project build manifests and report available tools without changing source. Compare its response with the actual checkout and [root policy](../../harness/tools/workspace-boundary.md). Native prompts and skills are version-dependent. See [client compatibility](../09-reference/runtime-compatibility-matrix.md).

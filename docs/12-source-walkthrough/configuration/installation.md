# Install in a Java repository · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [installation.md](../../installation.md) |
| Relative path | `docs/installation.md` |
| Type / layer | Configuration guidance / tool setup and configuration |
| Primary responsibility | Configuration guidance for Install in a Java repository. |
| Runtime owner | Operator or project owner supplies values; orchestrator checks capabilities |
| Referenced by | [.github/agents/architecture.agent.md](../../../.github/agents/architecture.agent.md), [.github/agents/code-analysis.agent.md](../../../.github/agents/code-analysis.agent.md), [.github/agents/code-review.agent.md](../../../.github/agents/code-review.agent.md), [.github/agents/development.agent.md](../../../.github/agents/development.agent.md), [.github/agents/evaluation.agent.md](../../../.github/agents/evaluation.agent.md), [.github/agents/reporting.agent.md](../../../.github/agents/reporting.agent.md), [.github/agents/requirements.agent.md](../../../.github/agents/requirements.agent.md), [.github/agents/security-review.agent.md](../../../.github/agents/security-review.agent.md), [.github/agents/testing.agent.md](../../../.github/agents/testing.agent.md) |
| Depends on | [configuration/project-config.md](../../../configuration/project-config.md), [docs/jira-mcp.md](../../jira-mcp.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies tool setup and configuration to the declarative SDLC extension. It supplies the contract used at P01 preflight or reviewed setup. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [installation.md](../../installation.md), lines 1–22. Line endings are normalized for display.

~~~~~markdown
# Install in a Java repository

## Workspace setup on Windows 11

1. Open the authorized Git repository root in IntelliJ IDEA. Install or enable the enterprise-approved GitHub Copilot plugin and sign in through the IDE. Verify the Git executable, project JDK and repository wrapper.
2. Copy `.github/agents`, `.github/skills`, `.github/instructions`, `.github/prompts`, `harness` and `configuration` into their matching repository-root paths. Merge `.github/copilot-instructions.md` and `.gitignore` with existing files. Merge `AGENTS.md` if your team uses it. Preserve existing policies and ask the repository owner to resolve contradictions.
3. Ensure artifacts and `configuration/*.local.md` are ignored and no run artifacts are already tracked. Keep operator settings in nonsecret local Markdown or supply them in chat. See the [project configuration](../configuration/project-config.md).
4. Ensure the account has Copilot entitlement, Agent mode and the approved model. The admin must enable MCP if Jira access requires it. The operator needs access to the authorized repository and sandbox resources. Keep command and external tool approval enabled, disable blanket approvals, and avoid persistent unconditional approvals.
5. In GitHub Copilot Chat click the settings icon and open **Customizations**, then choose **Workspace**. Confirm the profiles, skills, repository instructions and prompts are present. To inspect a profile from Chat, choose **Configure Agents…** in the agents dropdown and go to **Chat Agents → Workspace**. Verify `.github/copilot-instructions.md` appears in Copilot response references for a scoped probe. [GitHub custom agents for JetBrains](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-custom-agents?tool=jetbrains), [customizations editor](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)
6. Inspect available tools in the Chat panel. For actual specialist restrictions, use the agent profile **Configure Tools…** dialog and select tools the installed client exposes. Profiles omit tool aliases so site-specific capabilities can be discovered. GitHub documents that an omitted list grants all available profile tools. Apply local and organization restrictions before enabling native delegation. Disable subagents when read-only tool scope cannot be enforced. If enabled and testable, prefer native delegation only for isolated read-only phases. [GitHub agent tools](https://docs.github.com/en/copilot/reference/custom-agents-configuration), [JetBrains subagents](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-subagents?tool=jetbrains)

## Approved Jira MCP

Follow the [Atlassian Jira MCP and live qualification guide](jira-mcp.md) for client-specific config, OAuth and sandbox verification.

## Launch

Open **GitHub Copilot Chat** from the right tool window. At the bottom use the agents picker, select **Agent** for a stock session or select **SDLC Orchestrator** as the custom agent driving the session. Choose an approved Claude or OpenAI model from the model picker. Type `/execute-sdlc` and add the Jira key when that entry is available. Otherwise send:

> Start SDLC execution for JIRA-123. Read .github/prompts/execute-sdlc.prompt.md and follow its workflow in STEP_BY_STEP mode.

Use the stock Agent fallback if the custom picker is unavailable. Supply the authorized repo/base, branch intent, build and data policy where needed. For an explicitly authorized sandbox, use the AUTONOMOUS invocation in the Jira MCP guide. Confirm terminal commands individually as prompted. The business approval recorded by the SDLC workflow is separate from IDE consent. [GitHub Agent mode](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode?tool=jetbrains), [GitHub prompt files in JetBrains](https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide?tool=jetbrains)
~~~~~

## D. Block-by-block explanation

### 01 · Install in a Java repository

Source lines 1–2. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Dependencies**. [configuration/project-config.md](../../../configuration/project-config.md).

### 02 · Approved Jira MCP

Source lines 12–15. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.


### 03 · Launch

Source lines 16–22. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.


### Current contract sections

- **Workspace setup on Windows 11** (line 3). See the linked canonical procedure for the current inputs, scope and evidence requirements.

## E. Runtime behaviour

Markdown configuration is read as guidance. Any separately installed IDE or MCP configuration is parsed by that platform.  Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Resolved root, trusted settings, permissions and available tools |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Approved configuration or explicit unavailable capability |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Hold the affected action on missing authorization or conflict. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Operator or project owner supplies values; orchestrator checks capab"] --> F["docs/installation.md"]
  F --> D0["configuration/project-config.md"]
  F --> O["Approved configuration or explicit unavailable capability"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At P01 preflight or reviewed setup, Operator or project owner supplies values; orchestrator checks capabilities loads `docs/installation.md` with resolved root, trusted settings, permissions and available tools. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is approved configuration or explicit unavailable capability. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Install in a Java repository**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
1. Open the authorized Git repository root in IntelliJ IDEA. Install or enable the enterprise-approved GitHub Copilot plugin and sign in through the IDE. Verify the Git executable, project JDK and repository wrapper.
````
 
Proposed addition:

````markdown
Record a trusted value source when an operator override differs from the reviewed project default.
````

This adds an explicit evidence check to this file’s contract. Review [.github/agents/testing.agent.md](../../../.github/agents/testing.agent.md), [.github/agents/security-review.agent.md](../../../.github/agents/security-review.agent.md), [.github/agents/requirements.agent.md](../../../.github/agents/requirements.agent.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

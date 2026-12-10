# Live Copilot sandbox smoke test · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [runtime-checklist.md](../../../tests/runtime-checklist.md) |
| Relative path | `tests/runtime-checklist.md` |
| Type / layer | Validation or fixture guidance / quality verification |
| Primary responsibility | Validation or fixture guidance for Live Copilot sandbox smoke test. |
| Runtime owner | Maintainer or approved sandbox operator |
| Referenced by | [tests/scenarios.md](../../../tests/scenarios.md), [tests/static-validation.md](../../../tests/static-validation.md), [tests/autonomy-scenarios.md](../../../tests/autonomy-scenarios.md) |
| Depends on | [docs/jira-mcp.md](../../jira-mcp.md), [tests/scenarios.md](../../../tests/scenarios.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies quality verification to the declarative SDLC extension. It supplies the contract used at quality verification. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [runtime-checklist.md](../../../tests/runtime-checklist.md), lines 1–15. Line endings are normalized for display.

~~~~~markdown
# Live Copilot sandbox smoke test

Run only with explicit authorization in a disposable Java repository and synthetic Jira project. Record IntelliJ and Copilot versions, selected model, enabled capabilities and observed outcomes.

1. Verify custom profile discovery, prompt slash command, repo instruction references and skill activation. Repeat with manual file references and sequential roles.
2. Fetch an approved synthetic Jira issue and dependencies via the configured read-only tool. Verify behavior when unavailable or denied, and confirm write restrictions through permissions and tool inventory.
3. Launch a complete run for the sandbox story. In STEP_BY_STEP check the phase pause. For [AUTONOMOUS qualification](../docs/jira-mcp.md#single-invocation) check automatic transitions and the P08 envelope match, then verify local branch and scoped edits. Record mandatory tool consent separately and exercise permission denial in a separate run.
4. Run actual JUnit and Maven or Gradle checks. Compare observed exit codes and fresh suite counts, then reconcile criteria, review and rubric. Capture actual evidence locally.
5. Interrupt immediately after an approved local branch operation, reopen Chat and inspect resume behavior. Verify a successful postcondition is adopted without replay. Check that approval scope survives only when valid.
6. Repeat one minimal run on a permitted Claude model and one on a permitted OpenAI model. Test native subagents only where read-only restrictions are enforceable.

## Phase 4 persistence checks

7. In the disposable sandbox, execute M01 and both M02 variants from the [scenario cards](scenarios.md) with a new Chat session. Check the prior writer and build invocation, actual Git/report evidence, operation IDs, checkpoint read-back and lack of replay.
8. Use isolated fixture runs for M03–M11. Seed only synthetic evidence, and preserve or recreate fixture copies without modifying an active run. Verify recovery against actual file contents and tool behavior. Record which variants ran and distinguish simulated or static checks from runtime observations.
~~~~~

## D. Block-by-block explanation

### 01 · Live Copilot sandbox smoke test

Source lines 1–11. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.


### 02 · Phase 4 persistence checks

Source lines 12–15. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Dependencies**. [tests/scenarios.md](../../../tests/scenarios.md).

## E. Runtime behaviour

The Markdown assigns expected checks. Actual Git, Maven/JUnit and client actions supply evidence when run.  Explicit links become tool reads only after path containment is established. Actual Git, build and connector results come from their providers; model-generated claims require evidence.

## F. Input and output contract

| Contract | Detail |
|---|---|
| Required inputs | Actual package revision, fixture and scope |
| Optional inputs | Relevant approved historical references or a scoped operator clarification, when available |
| Preconditions | Bound workspace and current phase/scope. Verify the file’s preconditions and applicable approvals. |
| Output / generated record | Documented result with static, simulated or live attribution |
| State / memory | The orchestrator updates the applicable phase or run record after observed evidence. Reading source alone has no state effect. |
| Errors | Record gap accurately and preserve the baseline. |
| Completion | Validate the stated output, source identity and applicable eligibility before continuing. |

## G. Dependency and interaction

```mermaid
flowchart LR
  H["Maintainer or approved sandbox operator"] --> F["tests/runtime-checklist.md"]
  F --> D0["tests/scenarios.md"]
  F --> O["Documented result with static, simulated or live attribution"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At quality verification, Maintainer or approved sandbox operator loads `tests/runtime-checklist.md` with actual package revision, fixture and scope. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is documented result with static, simulated or live attribution. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Live Copilot sandbox smoke test**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Run only with explicit authorization in a disposable Java repository and synthetic Jira project. Record IntelliJ and Copilot versions, selected model, enabled capabilities and observed outcomes.
````
 
Proposed addition:

````markdown
Record the actual client and context for each verified fixture outcome.
````

This adds an explicit evidence check to this file’s contract. Review [tests/static-validation.md](../../../tests/static-validation.md), [tests/scenarios.md](../../../tests/scenarios.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

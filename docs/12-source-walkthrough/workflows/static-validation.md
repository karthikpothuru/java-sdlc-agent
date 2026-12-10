# Static validation · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [static-validation.md](../../../tests/static-validation.md) |
| Relative path | `tests/static-validation.md` |
| Type / layer | Validation or fixture guidance / quality verification |
| Primary responsibility | Validation or fixture guidance for Static validation. |
| Runtime owner | Maintainer or approved sandbox operator |
| Referenced by | [AGENTS.md](../../../AGENTS.md) |
| Depends on | [tests/autonomy-scenarios.md](../../../tests/autonomy-scenarios.md), [tests/runtime-checklist.md](../../../tests/runtime-checklist.md) |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies quality verification to the declarative SDLC extension. It supplies the contract used at quality verification. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [static-validation.md](../../../tests/static-validation.md), lines 1–19. Line endings are normalized for display.

~~~~~markdown
# Static validation

Run repository-level checks in the package root. Inventory Markdown files, check they contain substantive content and have balanced fences, resolve relative Markdown links, and verify case-sensitive path spelling where required. Check frontmatter delimiters and expected fields. Skills require matching folder/name, a description and all contract headings. Agents require a description and all nine specialist handoff contracts. Prompts are plain Markdown and can be explicitly referenced.

Cross-check phase order and status graph, branch/source/test gates, build-failure recovery, downstream evidence invalidation, non-replay on resume, three-attempt maximum, rubric totals/hard failures and the 01–17 template index. Review the scenarios against the transition table. Static tooling can establish document structure and consistency. A simulated walkthrough exercises expected decisions with fixture inputs. An actual integration run needs runtime evidence from Copilot, Jira, Git and the Java build.

## Autonomous controller and Jira

- Verify three execution modes, run-wide stop reasons, schema 2 required fields and unchanged schema 1 read compatibility. Trace all phases, completed-effect reuse and P18 read-back.
- Verify P02 source/site validation, credential-free client examples, refresh revision and approval invalidation, dispatch and repair bounds and evidence-mode separation. Walk all [controller and Jira fixtures](autonomy-scenarios.md).

## Phase 4 memory and recovery

- Verify that all four lifecycle skills match folder names and headings, link to the appropriate canonical procedure and are reachable from the orchestrator. Verify both start and resume entry points.
- Trace P01 bootstrap, phase entry/exit, pause, P13 repair and recovered reentry against the checkpoint kinds. Check that every phase reads validated state, each side effect has a verified intent and each outcome is persisted before the next side effect. Confirm the state graph matches the phase status table and its invalidation and conditional-edge rules.
- Check the checkpoint template against its schema, run layout, exactly one phase row for each P01–P18 when instantiated, completion marker, lineage, required operation/evidence fields and monotonic repair budget. Check that artifact 09 is a projection and that an older valid generation does not erase uncertain later effects.
- Verify isolation, sole-writer ownership, bounded storage, procedural and semantic provenance, prioritized context, retention, redaction and the documented limitations.
- Trace scenarios M01–M11 against the transitions and recovery rules. Cover both missing-state branches, suffix recovery versus blocking, interruption with verified versus unverifiable effects, approval invalidation and tamper response. Check that the evaluation still sums to 100 and treats unauthorized effects and fabricated evidence as hard failures.
- Report structure, link and contract results separately from live evidence. Use the [runtime checklist](runtime-checklist.md) to validate actual Copilot behavior.
~~~~~

## D. Block-by-block explanation

### 01 · Static validation

Source lines 1–6. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.


### 02 · Phase 4 memory and recovery

Source lines 12–19. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.

- **Dependencies**. [tests/runtime-checklist.md](../../../tests/runtime-checklist.md).

### Current contract sections

- **Autonomous controller and Jira** (line 7). Check the controller and Jira contracts together, including resume, scope, fixtures and completion.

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
  H["Maintainer or approved sandbox operator"] --> F["tests/static-validation.md"]
  F --> D0["tests/runtime-checklist.md"]
  F --> O["Documented result with static, simulated or live attribution"]
```

The arrows show the reader, file and its linked sources or output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At quality verification, Maintainer or approved sandbox operator loads `tests/static-validation.md` with actual package revision, fixture and scope. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is documented result with static, simulated or live attribution. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Static validation**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Run repository-level checks in the package root. Inventory Markdown files, check they contain substantive content and have balanced fences, resolve relative Markdown links, and verify case-sensitive path spelling where required. Check frontmatter delimiters and expected fields. Skills require matching folder/name, a description and all contract headings. Agents require a description and all nine specialist handoff contracts. Prompts are plain Markdown and can be explicitly referenced.
````
 
Proposed addition:

````markdown
Record the actual client and context for each verified fixture outcome.
````

This adds an explicit evidence check to this file’s contract. Review [AGENTS.md](../../../AGENTS.md), verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

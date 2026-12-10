# Synthetic Jira story SDLC-101 · source walkthrough

## A. File identification

| Property | Value |
|---|---|
| File | [SDLC-101.md](../../../examples/SDLC-101.md) |
| Relative path | `examples/SDLC-101.md` |
| Type / layer | Validation or fixture guidance / quality verification |
| Primary responsibility | Validation or fixture guidance for Synthetic Jira story SDLC-101. |
| Runtime owner | Maintainer or approved sandbox operator |
| Referenced by | None listed. |
| Depends on | No direct package link |

Links show explicit package references. Convention-based loading also applies where described below.

## B. Why this file exists

This file supplies quality verification to the declarative SDLC extension. It supplies the contract used at quality verification. The host interprets or exposes the relevant content; the repository owns its instructions and evidence conventions. Required wherever the active workflow or installation uses this contract. Removing it leaves the references above unresolved or removes the corresponding constraint from active context.

## C. Complete implementation

Verbatim source from [SDLC-101.md](../../../examples/SDLC-101.md), lines 1–40. Line endings are normalized for display.

````markdown
# Synthetic Jira story SDLC-101

## Business request

Add an optional `status` query filter to a fictional Spring Boot catalog endpoint `GET /v1/products`. Current clients use the unfiltered paginated list. The existing response schema, pagination, default sort and access policy must be preserved. Recognize exact values `ACTIVE` and `DISCONTINUED`. A blank or unsupported value is invalid.

| Requirement | Criterion | Acceptance condition |
|---|---|---|
| R1 | AC1 | With no filter, the response matches existing pagination and ordering behavior. |
| R2 | AC2 | Each supported value returns only matching records and a filtered total; a valid empty result is HTTP 200. |
| R3 | AC3 | Blank, lowercase or unknown values produce HTTP 400 with the existing validation error format. |
| R4 | AC4 | Existing authorization and response schema are preserved for filtered and unfiltered calls. |

Dependencies are the existing status field, query abstraction, response contract and security configuration. The fixture assumes the field is already persisted and tested. Confirm that assumption against a sandbox repository before approving implementation.

## Expected impact and design

Impact is bounded to the list controller, list service/query port, repository adapter as needed and corresponding JUnit tests. Verify existing consumers, sorting and count semantics. The HLD keeps the route and outward response stable and pushes filtering into the paginated repository query. The LLD parses the optional parameter at the controller, applies existing error mapping, passes a typed value to the service, and chooses the existing list method or status-aware page query. Preserve sort and count and avoid storing new data.

```mermaid
sequenceDiagram
  Client->>Controller: GET /v1/products with optional status
  Controller->>Controller: Validate optional filter
  Controller->>Service: List with page, sort and optional status
  Service->>Repository: Query and count with same filter
  Repository-->>Service: Page and count
  Service-->>Client: Existing response format
```

## Expected implementation and verification

1. Pin the sandbox baseline, inventory components and confirm fixture assumptions.
2. Approve the local branch, affected paths and commands. Create and switch to that branch.
3. Add optional filter handling using the existing status type, error format and query pattern. Keep behavior for absent filters.
4. Add JUnit cases for AC1 unchanged behavior, AC2 both valid values and empty results, AC3 invalid/blank/lowercase values, and AC4 authorized and denied requests plus response structure. Verify page totals and sorting for filtered queries.
5. Run the required focused suites and full build, then complete reviews and evaluate using the actual reports.

## Expected evaluation

For discussion, a fully evidenced simulated run could score 15 + 14 + 19 + 19 + 15 + 10 + 5 = 97, yielding a simulated PASS when all hard-failure checks clear. Missing required test execution yields FAIL at any score. This example has expected results and synthetic inputs only.
````

## D. Block-by-block explanation

### 01 · Synthetic Jira story SDLC-101

Source lines 1–14. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.


### 02 · Expected impact and design

Source lines 16–28. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.


### 03 · Expected implementation and verification

Source lines 30–36. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.


### 04 · Expected evaluation

Source lines 38–40. Read this block together with the following contract sections. It provides the entry or document context for the named inputs and outputs.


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
  H["Maintainer or approved sandbox operator"] --> F["examples/SDLC-101.md"]
  F --> O["Documented result with static, simulated or live attribution"]
```

The arrows show the reader, file and its output contract for this procedure.

## H. Practical execution example

**Illustrative SDLC-402.** The operator supplies the authorized root and asks to work on an outbound timeout change. At quality verification, Maintainer or approved sandbox operator loads `examples/SDLC-101.md` with actual package revision, fixture and scope. Apply the block above after matching the current scope. Use a tightly scoped native read of the relevant evidence, or an approved tool effect only when the active gate requires it. An example result is documented result with static, simulated or live attribution. Record the applicable observed evidence or missing prerequisite in the run ledger, then return to the orchestrator to select the eligible next step. These are example observations.

## I. Enhancement guide

Example change belongs in **Synthetic Jira story SDLC-101**. The source excerpt is current; the proposed additional sentence is illustrative and has not been applied.

````markdown
Add an optional `status` query filter to a fictional Spring Boot catalog endpoint `GET /v1/products`. Current clients use the unfiltered paginated list. The existing response schema, pagination, default sort and access policy must be preserved. Recognize exact values `ACTIVE` and `DISCONTINUED`. A blank or unsupported value is invalid.
````
 
Proposed addition:

````markdown
Record the actual client and context for each verified fixture outcome.
````

This adds an explicit evidence check to this file’s contract. Review No direct package link, verify that the affected phase still works with valid evidence and blocks without it, and run the package link/contract checks. The regression risk is a new expectation that an existing caller cannot satisfy. Roll back this sentence and any caller/template change together, retaining previously written run data.

## J. Common mistakes

Check the likely failure described by this file's contract before changing the caller. See [shared verification rules](../README.md#shared-verification-rules).

Return to [the source coverage matrix](../README.md) or [the static checklist](../../../tests/static-validation.md).

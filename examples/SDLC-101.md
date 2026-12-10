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

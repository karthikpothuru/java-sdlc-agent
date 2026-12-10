# Controller checkpoint extension

New runs use checkpoint schema 2, adding the named fields below to the unchanged [checkpoint core](checkpoints.md). The orchestrator records the same current values in the 09 projection with the verified generation. Use one schema throughout each chain. Existing schema 1 chains remain readable and resumable under legacy checkpoint fields and explicit step-by-step approvals. Do not rewrite or upgrade a schema 1 generation, infer authorization from absent fields, or qualify it for autonomy. Start a schema 2 execution for the new contract.

| Required field | Value and validation |
|---|---|
| Execution mode / run state / stop reason | One controller mode and allowed run state, with the exact stop code when stopped. Live, rehearsal, simulated and static remain separate evidence modes. |
| Run target / base / alignment | Authorized root and repository identity, expected product/modules, approved source/base/branch target, and current alignment evidence. Include exact verified active Git workspace if provisioning an isolated target. |
| Upfront authorization | Trusted actor decision reference, execution binding, validity and expiration, envelope ID, comparison to plan and any missing approvals. |
| Execution deadline UTC / monitored slots used and limit | Verify absolute UTC, nondecreasing used count, finite limit and approved change history. Reserve a slot before monitored dispatch. A count beyond the limit is invalid. |
| Corrective attempts by category | Use a count for compilation, JUnit, review and acceptance. Validate category bounds, total and journal continuity. An unresolved corrective edit remains consumed. |
| Jira retrieval / requirements selection | Authorized source/site, last logical retrieval ID, status, observed category/retry and receipt refs, selected requirements revision, source revision if available, and in-progress candidate or pending adoption. |
| Unresolved effects / next action | Existing unresolved operation pointer plus reconciliation evidence, exact next permitted phase/action and unresolved decisions. |
| Completion evidence | Candidate final report and P18 exit references, rubric result and evidence mode when applicable. |

At BOOTSTRAP mode, repository binding and budget are known; run state is INITIALIZED, counters are zero, and unobserved optional evidence is NONE. At every generation validate population, allowable run-state change, same run/evidence mode, monotonic counters, approved scope/budget revision and selected requirements lineage. The final P18 generation uses COMPLETED only after checking the full completion predicates, including a draft 17, then read back the generation and 09. Read-back failure prevents a success announcement and requires reconciliation. Record any known host interruption during recovery rather than claiming the host wrote an interruption checkpoint.

## Governance profile binding

New schema 2 runs include this extension from BOOTSTRAP onward. Use the procedural baseline and independently trusted run origin to distinguish earlier schema 2 runs and schema 1 runs. Only a confirmed pre-profile chain with no profile fields anywhere can use the legacy implicit ENTERPRISE_STRICT profile. Retain the legacy record layout, original mode and schema restrictions. Reverify strict controls before any live Jira call. If provenance cannot establish that the chain predates the extension, missing fields block as GOVERNANCE_PROFILE_INVALID. A missing projection alone follows normal projection recovery. Historical generations stay intact.

| Required field | Value and validation |
|---|---|
| Governance profile / selection UTC / policy revision | Explicit profile resolved at bootstrap, UTC selection time and verified procedural baseline binding. Immutable throughout the chain. |
| Operator decision / expiry UTC / residual risk | Sanitized trusted reference, exact absolute expiry and affirmative risk acceptance for personal runs. Use NONE where inapplicable for strict. Validate expiry and revocation against current trusted evidence, never from 09 alone. |
| Authorized Jira scope / operations | Source, connector, known approved site/cloud/project/key, principal and approved semantic operations, with NONE where inapplicable. Personal live scope must be fully bound at start. Reconcile against the trusted decision and pinned repository/base. |
| Actual Jira credential class / technical enforcement / evidence | Record READ_ONLY, READ_WRITE, UNKNOWN or NOT_APPLICABLE independently of the policy. Enforcement is INDEPENDENTLY_ENFORCED when both identity and MCP restrictions are verified, HOST_WRITE_RESTRICTED when MCP write restrictions are verified but the credential retains write access, INSTRUCTION_BASED when technical write restrictions cannot be verified under an authorized personal decision, PENDING before observation or NOT_APPLICABLE for nonlive sources. Include evidence references and UTC. Record changes as observations with provenance and reapply the policy. |

Mirror these fields in 09. Reject partial, inconsistent or switched bindings. Validate authorization independently on recovery, including before reusing an accepted Jira revision. New profile fields in a legacy suffix, or missing fields in a profile-aware suffix, are binding mismatches and cannot be bypassed as a torn write. See [profile policy](../policies/governance-profiles.md).

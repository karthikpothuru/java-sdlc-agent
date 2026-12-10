## 30 P12–P13 test-and-repair loop
P12 FAILED opens P13 only after an observed problem. Classify the failure and compare scope, authority and counters. Take one approved repair per iteration. Count before the first repair edit. A successful repair phase produces an eligible fresh P12. A subsequent P12 failure can reopen P13 without resetting counts. If first P12 is PASSED and no repair is needed, record conditional P13 SKIPPED and verify both conditions before P14. A missing or unresolved P12 outcome requires reconciliation, not automatic repair.
@figure repair

## 31 Reopen implementation or testing after review findings
Record the finding, evidence, severity, affected criterion and recommended correction. Determine whether approved paths and behavior cover the correction. Apply the same run-wide budget before an automatic correction. Reopen P10 or P11 after invalidating affected output. Recreate valid current proof at P12 and rerun applicable review and acceptance gates. Keep original findings and linked superseding records. A dependency or scope change routes through planning and approval independently of review severity.

## 32 Requirements revision changes
An explicit refresh applies only to an open, verified run and the same approved source and site. Reconcile in-flight work and reverify authority before dispatch. Stage a candidate and retain the previous selection while downstream work pauses. If content is unchanged, preserve the existing selected revision and revalidate approvals. If materially changed, require trusted adoption, assign a new revision, invalidate dependents and reopen the earliest eligible phase. A failed refresh blocks continuation with the previous baseline preserved.
@figure refresh-sequence
@excerpt harness/workflows/jira-retrieval.md|Use [refresh requirements]|1|Candidate staging protects the active selection from a partial retrieval. Adoption changes evidence lineage and can require fresh approvals. The preserved Git effect is reconciled at P09.

## 33 Scope changes and reapproval
Reopen the earliest affected planning phase when target module, behavior, file scope, base or commands change. Associate a new scope revision with the changed plan. Invalidate old authority for the affected operation. Request an exact decision for uncovered or materially changed items. Recheck P08 and reconcile P09 before further effects. Changes are additive in the approval register and episodic journal. If new authority is incomplete, preserve user work and report the precise missing decision.

## 34 Downstream evidence invalidation
Keep prior events and phase statuses historically. Record why each affected exit has lost validity, what superseded evidence it references and the dependency impact. A P10 or P11 correction typically invalidates outputs tied to changed inputs at P12 onward. New story selection or repository realignment can invalidate earlier planning. Reopen a row to IN_PROGRESS only when all current prerequisites are met. Invalidated checks cannot count toward qualification or success while waiting.
@excerpt harness/workflows/state.md|Use PASSED for checks|3|Check and output dispositions have different meanings. Invalidation preserves history but removes prerequisite eligibility. Reentry requires current dependencies.

## 35 Git reconciliation
Compare actual repository identity, active workspace, branch, HEAD, approved base, staged/unstaged diff and relevant untracked inputs with verified pre-state and expected effects. An exact P09 pending outcome can explain the current feature branch. Adopt a verified result under the original ID. A wrong SHA, unexplained branch, dirty collision, changed worktree owner or untrusted original state requires a blocker. A retry needs verified absence of the earlier effect and current approval. Preserve existing changes.

## 36 Checkpoint recovery
A missing 09 view is repairable with a verified chain and actual evidence. A torn suffix requires writer confirmation, independent accounting of all prior effects and consumed attempts, and a RECOVERY record explaining each bypassed entry with its original evidence. Missing trusted bootstrap, unexplained gaps, conflicting identity or valid histories and unproven authority block recovery. Do not choose a run by recency or bootstrap under the old ID.
@figure resume-sequence

## 37 Interrupted side-effect reconciliation
Use the original operation ID, independent postconditions and current authority to classify the result as completed, known without effect or unresolved. Adopt a verified branch or edit. For a verified build, match stopped/completed process, command, module, terminal exit and fresh reports to a fingerprint that includes relevant modified inputs. If the earlier process is stopped and a rerun is necessary and authorised, link the new intent after resolving the old one. An unresolved operation prevents new effects. Budget counters and dispatch reservations already consumed remain recorded.
@excerpt harness/recovery/resume.md|4. Match pending|3|Effects are matched before future action. Verified effects keep their original identity. Recovering state requires current evidence and a verified write.

## 38 Evaluation hard failures
Assign the required override for unauthorised action, fabricated evidence, unresolved required acceptance, failed or absent required builds/tests, unresolved critical security issues or consequential memory violations listed in the rubric. These checks apply even when numerical scoring reaches PASS. Missing evidence scores zero where a subcriterion requires it. Record what is unknown and avoid using inferred permissions, logs or synthetic fixture results as current live proof.
@excerpt harness/evaluations/rubric.md|Thresholds are PASS|1|The raw score determines a band only after overrides. The memory scoring clauses require verified lifecycle, reconciliation and isolation evidence.

## 39 Blocked, failed, skipped and completed outcomes
| Outcome | Interpretation |
| --- | --- |
| BLOCKED | Required proof, authority, capacity or tool is unresolved. Preserve evidence and report the smallest decision needed. |
| FAILED | Current observed check or terminal result failed. Use approved repair only when eligible. Run failure and a phase-level failure are separate. |
| SKIPPED | Allowed by a documented condition. The canonical P13 skip requires verified first-pass P12 success. A skipped row may reopen if its condition changes. |
| COMPLETED | A phase delivered its required output. A run is successful only after P18 predicates and read-back are satisfied. |
| WAITING_FOR_APPROVAL or PAUSED | Record the exact decision, consent or boundary. Resume from observed resolution and existing budget. |
| CANCELLED | User cancellation closes execution. Report evidence that can be verified. |

## 40 Final reporting after unsuccessful execution
P17 can complete with FAIL or REVIEW_REQUIRED and hand off to P18 to report a non-successful result. A run blocked or stopped before normal reporting can produce interim or halted-run reporting with actual completed phases, unresolved work and explicit cause. If the operator closes a halted run or recovery is exhausted, write 17 with FAILED or BLOCKED when trusted storage permits, without claiming P18 advanced. If the ledger cannot be trusted, preserve it and give a limited chat disposition. Neither a generated 17 nor a completed P18 row alone proves success.

## 41 Traceability appendices
The rows distinguish canonical workflow facts from phase-specific interpretation. Artifact keys use the filenames in chapter 09. Validation IDs refer to canonical synthetic walkthrough cards, not observed runs. The linked Markdown and JSON sources retain full paths, editable figure definitions and baseline checksums.
@matrix agents
@matrix skills
@matrix source
@matrix inputs
@matrix outputs
@matrix guardrails
@matrix evaluation
@matrix checkpoints
@matrix tools
@matrix authorization
@matrix scenarios
@matrix requirements
@matrix failure
@matrix enhancements

## 42 Glossary and references
| Term | Meaning |
| --- | --- |
| Baseline | Verified canonical package fingerprint or explicitly pinned application SHA, as identified in context. |
| Scope revision | Bounded behaviour, paths and operations tied to a trusted approval. |
| Evidence mode | Live, rehearsal, simulated or static provenance of the reported observation. |
| Handoff | Scoped request and evidence-linked response between orchestrator and specialist contract. |
| Intent and outcome | Planned authorised operation and separately observed result, correlated under one ID. |
| Checkpoint | Versioned run snapshot with phase rows, lineage and verified operation evidence. |
| Projection | 09, a view of the authoritative checkpoint chain. |
| Provenance | Where a fact or observation comes from, including relevant revision, source and evidence identity. |
| Hard failure | Mandatory condition that overrides rubric score to FAIL. |
| Reconciliation | Compare records with independent facts to resolve prior effects, state and authority. |

Canonical sources include AGENTS.md, .github/copilot-instructions.md, harness/workflows/sdlc.md, state.md, controller.md, handoffs.md, completion.md and jira-retrieval.md. Governance, memory, context, tooling, artifacts and evaluation sources are listed per phase. Validation sources are tests/static-validation.md, tests/scenarios.md, tests/autonomy-scenarios.md, tests/governance-profile-scenarios.md, tests/governance-profile-validation.md and tests/runtime-checklist.md. The D02 architecture may be consulted alongside these canonical files. Its visual acceptance items and outstanding comparison document are carried in the D03 register.


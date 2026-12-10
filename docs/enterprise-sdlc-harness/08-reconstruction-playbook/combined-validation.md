# Combined D04 and D05 acceptance and traceability

## Acceptance and baseline

The user manually reviewed the D02 architecture and D03 phase specification and approved proceeding with combined D04 and D05. That manual review remains acceptance evidence. Their delivered Word hashes remain unchanged. Automated Word layout and visual acceptance remains open.

The 112 exact canonical paths agreed with D01, D02 and D03 before D04, after the D04 gate and after D05. The normalized SHA-256 is 8ae74f34ffcbd2f4ef6e3083edd27552d9ea83dfe338ff85c7b6900edf96a8d9. No canonical paths were added, removed or modified. No root Git provenance was assigned.

| Gate | Evidence |
| --- | --- |
| D04 coverage | 150 chapters, 112 canonical files plus seven reviewed companions, 119 complete source listings, 18 phase chapters, 20 figures and 34 tables. |
| D04 exact source | All 119 Word listings reconstructed into an isolated temporary tree. Exact LF text preserving every line, normalized hashes and raw hashes after explicit BOM and line ending restoration matched. |
| D04 drift and duplicate handling | 23 divergent and five previously unindexed canonical listings replaced by verified D04 entries. The D04 index contains each source once. D04 preserves exact canonical duplicate text and does not edit former walkthroughs or source. |
| D04 dependencies | 3,988 repository-relative file and anchor references were traversed across 369 linked nodes. All targets resolved with exact path case and no heading discrepancies were identified by the local audit. The 250 linked targets outside source scope are optional navigation and evidence material, not files reconstructed by D04. |
| D05 coverage | 17 chapters, 21 foundation, 18 individual phase, 22 cross-cutting and one master prompt. All 62 complete prompts have 38 requested fields and were recovered from their Word paragraphs with exact text equality. Includes two rendered figures, 12 tables and 10 requested matrices. |
| D05 traceability | Every baseline path and reviewed companion has one creation owner. Each declared prerequisite prompt precedes its user, expected files are already assigned to earlier stages and shared patches have exact targets. RX19 includes all 73 canonical decision rows for simulated review. |
| Structural and security | Both DOCX files reopened in python-docx. Internal targets and relationship paths, figure media, TOC/PAGE fields, sizing geometry, source/prompt selectability and text checks passed. No macros, embedded source objects, comments or external package relationships. Credential patterns did not match. Two optional files with private or environment-specific details were excluded from listings and prompt content. |
| Operational evidence | The local read-only verifier passed against the approved reference files. A clean-room implementation, application build, Git or Jira workflow dispatch, and native P18 qualification were outside this documentation execution. |
| Visual inspection | D04 embeds the already reviewed D02 architecture and D03 phase graphics, and D05's two standalone diagrams were visually inspected. Both approved DOCX rendering attempts failed because soffice.exe is absent. Word-native opening, actual pagination, TOC page numbers, clipping, real table layout and unintended blank pages remain pending. |

## Cross-document traceability

| Contract | Canonical reference | D02 and D03 | D04 and D05 |
| --- | --- | --- | --- |
| Phase order, roles and skills | harness/workflows/sdlc.md and handoffs.md; .github/agents; .github/skills | D02 architecture names all 18 phases; D03 uses exact names and the verified role and skill indexes. | Full listings, phase walks and role/skill matrices agree; R04–R07 and RP01–RP18 reproduce declared contracts. |
| Prompts, artifacts and file paths | .github/prompts; harness/templates/README.md | D02 prompt and artifact catalogs; D03 exact 01–17 catalog and per-phase outputs. | Canonical listings, 01–17 matrix, R19/R20 and unique file ownership preserve names and case. |
| Progression and state | harness/workflows/controller.md and state.md; harness/memory/controller-state.md | All volumes distinguish AUTONOMOUS, STEP_BY_STEP and READ_ONLY and preserve schema 1 legacy reading and schema 2 current fields. | R07/R08/R11/R12, exact source and local checker preserve graph and read-back. |
| Governance and permission | harness/policies/governance-profiles.md, governance.md and upfront-authorization.md | D02 names both profile identifiers. D03 describes Personal in prose, including exact scope and expiry. Its wording is a terminology difference, with no change to authority. | Full listings and R18, RX05–RX08 use the canonical profile identifiers and technical enforcement distinctions. |
| Evaluation and completion | harness/evaluations/rubric.md; harness/workflows/completion.md | PASS 90–100, REVIEW_REQUIRED 75–89 and FAIL below 75 with mandatory override. Reporting completion is distinct from a successful run. | D04 source and D05 RP17/RP18 and RX13–RX15 preserve score, hard failure and read-back requirements. |
| Recovery and limits | harness/recovery/resume.md; harness/memory/checkpoints.md | Both earlier volumes describe sole writer, current evidence and no replay of a proven effect. | Checkpoint and recovery listings, R12/R13/RX12, mode and authority handling preserve those limits. No executable engine, atomicity or automatic capture is claimed. |

## Outstanding items

- The 23 old divergences and five old omissions are addressed in D04. Older walkthroughs remain unchanged. Existing duplicate installation and artifact-catalog text was retained inside exact listings and should be cleaned up only in an authorised maintenance revision.
- Package Git provenance remains unavailable. Native compatibility and separately observed technical enforcement require verification in the target organisation.
- Current authenticated Jira-to-P18 qualification remains pending. Historical root-boundary, evidence-mode and UTC findings and the stale or partial JUnit-report negative scenario remain open.
- The user's D02 and D03 review does not close their automated visual checks. D04 and D05 visual checks are also pending. If an approved organisation-managed Word installation is unavailable, the recorded proposal is approved IT-provisioned LibreOffice through a signed internal installer and local isolated rendering. No installation was initiated.
- D02B, Harness Agent versus Traditional Individual SDLC Agents, remains outstanding.
- Optional historical project status and environment-specific sandbox qualification are excluded. Obtain an authorised distribution version if the organisation needs them. D04 and D05 use portable companions and synthetic specimens.

## Proposed combined D06 and D02B plan

After explicit approval, draft D02B in Word with an evidence-based comparison of the orchestrated harness and individually operated phase agents. Cover handoffs, state and approvals, interruption and replay, review, adoption trade-offs and known enforcement limits. Then prepare the D06 deployment and beginner user Word guides using the three approved reconstruction approaches, client-specific installation and compatibility, least-privilege Jira setup, rollback, smoke tests, evidence locations and review/resume instructions. Keep live qualification separately authorised, preserve the current source baseline and use approved local rendering when available. Neither stage has started.

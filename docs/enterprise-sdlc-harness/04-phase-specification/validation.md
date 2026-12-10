# D03 Word and source validation

## Verified outputs

| Check | Result |
| --- | --- |
| Package identity | Pre-authoring and build-time checks recovered exactly 112 paths and SHA-256 8ae74f34ffcbd2f4ef6e3083edd27552d9ea83dfe338ff85c7b6900edf96a8d9. No package Git metadata is available. |
| Word file | 04-Phase-wise-Functional-and-Technical-Specification.docx, SHA-256 2d84f06d0b2daea0a779c14d951b3648c8fef3e240c16278b9d7ef0e61bea571. |
| Content | 42 numbered chapters. All 18 canonical phases have eight numbered phase sections each, covering A–H. See the coverage index for the 84 requested items. |
| Canonical contracts | Phase names, entry/exit tables and status edges match canonical workflow and state sources. Agent assignments were checked against handoffs. Activated role skill paths were checked against the agent profiles. Scenario IDs resolve to canonical fixtures. Exact filenames come from the numbered artifact catalog. |
| Source integrity | 175 canonical excerpt blocks matched their exact source line spans after line-ending normalization. All are selectable Consolas text. The audit records 72 referenced canonical source files and all excerpt locators. |
| Figures and tables | 40 embedded high-resolution diagrams, including 18 phase sequences, 18 phase activities/decisions and four cross-phase figures. 43 tables include the 15 requested traceability matrices. Figure images were inspected as standalone previews. Configured table and figure dimensions fit A4 content margins. |
| Navigation | 325 internal hyperlinks resolve. Native headings and automatic Word TOC with cached links are present. PAGE field is present. |
| Word structure | Python-docx reopened the saved genuine DOCX and parsed its paragraphs, tables, graphics and XML. ZIP integrity, media count and every package relationship validated. |
| Execution evidence | Every DEMO-101 sample is an illustrative rehearsal scenario. No Jira, Git mutation, terminal build, application editing, branch creation, commit or push was performed for D03. |
| Security | Reviewed authored samples, excerpt selection and XML for credentials, personal paths and restricted material. Focused token, key, header and internal-repository patterns did not match. No macros, embedded attachments, comments or external relationships were present. |

## Word rendering limitation and proposed method

The approved local DOCX renderer was attempted. It stopped because soffice.exe was unavailable. Microsoft Word was not detected in the local checks. Actual Word opening, page count, TOC page-number refresh, clipping, table breaks and blank pages remain unverified for D03 and D02.

Proposed approval: use an existing organisation-managed Microsoft Word installation if available, or have IT install an approved LibreOffice Windows x64 release through the organisation's software centre or an internally staged digitally signed MSI. Verify publisher and signature and the approved version or hash through IT before installation. Use standard-user headless rendering with a dedicated temporary profile and no network access or macros. Keep both DOCX files, optional QC PDFs and page previews on approved local storage. Inspect every page and confirm pagination and navigation against Word when available. No download or installation was initiated.

## D04 proposal

After explicit approval, freeze the 112-file fingerprint and agree on approved distribution scope. Generate selectable full-file listings from the verified canonical files. Record exact path, raw hash, display normalization, dependencies, I/O, usage, maintenance and regression verification. Reconcile 23 divergent existing listings and five indexing gaps. Validate byte/normalized fidelity, references, coverage, publication security and Word layout in the approved local environment. D04 has not started.

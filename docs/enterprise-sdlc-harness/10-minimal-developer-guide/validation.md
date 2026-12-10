# D10 documentation coverage and validation

10 December 2026 · Version 1.0

- [Developer guide](D10-Minimal-Developer-Architecture-and-Reconstruction-Guide.docx)
- [Reconstruction prompts and instructions](reconstruction/README.md)
- [Portable companion archive](D10-Portable-Reconstruction-Companion.zip)
- [Reference manifest](reconstruction/reference/manifest.json)
- [Detailed Word audit](word-audit.json) and [bundle audit](bundle-audit.json)

## Coverage

| Chapters | Content and implementation evidence |
| --- | --- |
| 1–2 | Audience, prerequisites, architecture comparisons and declarative runtime limits. |
| 3–5 | Context, components, runtime, workflows, repository/native loading and operator sequence. Authority comes from the orchestrator profile and actual workflow files. |
| 6–7 | P01–P18 descriptions from the canonical phase table, specialist owners, relevant skills, outputs, entry/exit, failures and transitions. Covers controller modes, run state, three-repair ceiling and checkpoint reconciliation. |
| 8–10 | Context selection, lifecycle, approval register, schema, roles, tool boundaries, both Jira profiles, database approvals, evaluation and observability. |
| 11–12 | Twelve portable development prompts and complete pinned inputs, followed by repository-local overlay, host discovery, Java and Maven setup, PostgreSQL boundaries and read-only preflight. |
| 13–14 | Synthetic story, illustrative autonomous start prompt, evidence validation and ten maintenance changes with exact source pointers. |

## Verification evidence

| Check | Result |
| --- | --- |
| Prior documentation | Reopened all nine verified Word volumes and verified filenames against the release manifest and read titles from the Word metadata. Recomputed all 27 existing release file hashes, including the manifests. Existing release bytes were preserved. |
| Baseline | Verified 112 canonical paths, seven reviewed companion documents and fingerprint 8ae74f34ffcbd2f4ef6e3083edd27552d9ea83dfe338ff85c7b6900edf96a8d9. All 119 bundled files match their approved raw SHA-256 and lengths. The original implementation baseline matched before and after. |
| Scope and dependencies | Twelve prompts cover all 61 component contracts in dependency order, with one exact source owner per path. The prior playbook’s RM00 role is covered by the companion index and stage sequence. |
| Offline reconstruction | Ran every materialization stage and cumulative audit in a disposable staging directory. Final audit matched 119 files. Verified refusal of a missing prerequisite and mismatched preexisting content. This check materialized source files through the supplied utility. It did not execute a Codex session or prove behavioral reimplementation. |
| Package and links | The ZIP has 135 verified entries. Extracted copy reported “Verified 112 canonical and 7 reviewed companion files.” Checked 389 relative source references, including applicable anchors, and all authored companion/report links. |
| Scope of inherited links | 90 unique navigation edges from three preserved README/help files point to existing assets outside the bundle. These are enumerated in the [navigation exclusions](reconstruction/reference/out-of-scope-navigation.tsv). All in-scope runtime paths resolve. |
| Contracts | Checked 18 canonical phase rows, 10 agent profiles, 22 skill metadata headers, seven runtime prompts, 17 numbered artifact identities and seven rubric categories totalling 100. |
| Word document | Reopened OOXML, checked structure, relationships and bookmarks. Includes 14 numbered chapters, 9 diagrams, 35 tables and a native TOC. All 6 Word excerpts and all 12 prompt excerpts match their cited ranges. |
| Visual layout | Nine standalone diagrams were inspected. The final Word file could not render because LibreOffice soffice.exe is unavailable. Page layout and the 35–50-page target remain unverified. |
| Security and operations | Scanned portable sources and generated prompts with the existing documentation secret checks. Reused only approved baseline or companion files. No live Jira, application edits or builds, database migrations, deployment or external transfer were performed. |

Word SHA-256 `2a03dc6105020e019d6b49b949351da25ed525afc3bdb9dbf2bf08ff55a3871a`

Archive SHA-256 `b0dba26673da3a7322e6f0d9c1a2cea0533a578dcc7f7e1bc12271d197ca316a`

## Reading sequence

Start with D10 chapters 1–5, then chapter 11 and the portable prompts. Use chapters 6–10 to review the reconstructed contracts before attempting an authorized overlay. Use chapters 12–13 to plan target qualification and chapter 14 before changing the harness. For deeper review, read volumes 02, 04 and 09 for architecture, phase behavior and operations, then volumes 07–08 for source and detailed reconstruction contracts.

GitHub and Atlassian documentation were consulted for client-dependent discovery and official Jira setup. Verify actual permissions and version-dependent behavior on the authorized target. [GitHub Copilot customization reference](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) · [Atlassian MCP setup](https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/).

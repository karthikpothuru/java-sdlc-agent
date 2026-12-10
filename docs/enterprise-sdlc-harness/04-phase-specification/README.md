# D03 Phase-wise Functional and Technical Specification

[Word deliverable](04-Phase-wise-Functional-and-Technical-Specification.docx)

The phase names, entry predicates, actions and exit requirements come from canonical source. The single Java and Spring Boot walkthrough is wholly synthetic. The baseline is the approved D01 set of 112 files.

## Markdown sources

1. [Scope, shared lifecycle and synthetic story](scope-and-lifecycle.md)
2. [P01–P06](phases-01-06.md)
3. [P07–P12](phases-07-12.md)
4. [P13–P18](phases-13-18.md)
5. [Cross-phase recovery, matrices and glossary](recovery-and-appendices.md)
6. [Synthetic checkpoint and projection](synthetic-ledger.md)

The builder inserts implementation specification D from the canonical files identified by [the phase map](phase-map.json). The map also drives the traceability matrices. [Phase diagram source](phase-diagrams.json) is editable. Four cross-phase figures reuse the approved D02 figure definitions and local drawing helpers.

## Verification

- [Validation report](validation.md)
- [Phase specification coverage index](coverage-index.md)
- [Outstanding D01/D02 acceptance items](outstanding-findings.md)
- [Structured audit with all source paths and excerpt locations](structural-audit.json)
- [Raw baseline file SHA-256 manifest](baseline-manifest.tsv)

Use the approved bundled Python with python-docx, Pillow and lxml to run build.py locally. The generator uses the adjacent D02 document and diagram formatting helpers. It reverifies the canonical baseline before reading excerpts. It neither runs application commands nor calls external integrations.

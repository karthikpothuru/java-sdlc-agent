# D04 Implementation and Source Code Reference

[Word deliverable](07-Implementation-and-Source-Code-Reference.docx)

- [Shared implementation chapters](design-and-operation.md)
- [Enhancement scenarios](enhancement-cases.tsv)
- [Full source manifest with encoding and all source paths](source-manifest.json)
- [Listing extraction proof](source-extraction-validation.tsv)
- [Prior walkthrough reconciliation](source-drift.tsv)
- [D04 gate and security scope](D04-gate.json)
- [Acceptance notes](validation.md)

Build locally using the approved bundled Python with python-docx, lxml and Pillow. From the package root invoke build_reference.py. It reads canonical source and reviewed companions into selectable Word paragraphs, reopens the result, reconstructs exact paths into a newly allocated temporary directory, checks both source normalizations and raw checksums and removes the temporary copy. It performs no harness execution or external calls.

When copying manually, select the shaded source paragraph only, excluding its Word paragraph mark and surrounding label. Save as UTF-8. Restore the recorded BOM and line-ending information. On mixed line-ending files use the listed per-line L (LF), R (CRLF) and C (CR) map. Compare the raw checksum with the manifest. If using uniform newlines instead, report normalized equivalence separately.

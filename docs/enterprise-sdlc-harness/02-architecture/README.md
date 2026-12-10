# D02 Enterprise Architecture and Design

The approved source baseline is the D01 112-file package with normalized SHA-256 8ae74f34ffcbd2f4ef6e3083edd27552d9ea83dfe338ff85c7b6900edf96a8d9.

- [Word deliverable](02-Enterprise-Architecture-and-Design.docx)
- [Architecture chapters 01–24](architecture.md)
- [Architecture chapters 25–48](state-governance-and-operations.md)
- [Traceability](traceability.md) and [D01 remediation register](remediation-register.md)
- [Editable diagram inputs](diagrams.json)
- [Exact baseline paths and raw source hashes](baseline-manifest.tsv)
- [Validation results](validation.md)

Run build.py from the package root with the approved bundled Python and its python-docx and Pillow packages. The builder verifies the approved baseline before it reads excerpts, creates embedded diagram images and compiles Word. diagram_layout.py handles figure layout. The @figure, @excerpt, @catalog and @source lines in the Markdown specify derived content inserted at build time. An @excerpt locates an exact canonical text line and copies the indicated number of lines. No network access or package installation is required for authoring.

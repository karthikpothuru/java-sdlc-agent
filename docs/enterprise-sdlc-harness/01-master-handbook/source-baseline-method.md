# Source baseline manifest

The [canonical inventory](source-baseline.tsv) records the approved 112 file paths, byte sizes and individual SHA-256 digests. The combined approved SHA-256 fingerprint is 8ae74f34ffcbd2f4ef6e3083edd27552d9ea83dfe338ff85c7b6900edf96a8d9. The aggregate fingerprint hashes records in exact path order. Each record is the UTF-8 repository-relative path, a NUL delimiter and normalized UTF-8 file content. NUL delimiters also join the records. Per-file hashes in the TSV are separate raw-byte checks. No package Git revision was supplied.

D04 adds seven reviewed companion documents to the 112 canonical files. The [coverage index](../indexes/canonical-coverage.tsv) maps the 119 records to listing and creation prompt identifiers. [Extraction verification](../verification/source-extraction-validation.tsv) records the per-file results. Volume 07 preserves selectable UTF-8 text, BOM status and exact line-ending metadata. Verification compares LF text with the canonical source, verifies the UTF-8 SHA-256 after collapsing trailing line feeds to a single line feed, and restores original line endings and BOM before hashing the resulting bytes.

The previous incomplete walkthrough set is historical. Use the [drift reconciliation](../verification/source-drift-reconciliation.tsv) to identify the 84 matched, 23 divergent and five missing listings.

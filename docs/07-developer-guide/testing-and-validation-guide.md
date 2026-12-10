# Testing and validation guide

1. Compare related source files and baseline. Verify content, Markdown fences, case-sensitive paths and anchors, profile/skill metadata, role handoffs, scope, phase/state diagram and artifact numbers.
2. Check scoring total and hard failures. Compare success, denial, failure/repair, evidence invalidation and checkpoint reconciliation to [the scenarios](../../tests/scenarios.md).
3. Run a documented synthetic walkthrough and label it simulated. A live test requires authorized IntelliJ, tools, project, fixture and captured results. Follow [runtime smoke test](../../tests/runtime-checklist.md).
4. Record exact version, mode, execution IDs, material deviations and reproducible evidence. Verify read-only checks didn't write to application/active runs. Preserve scope and existing work.

Required checks are in [the checklist](../../tests/static-validation.md). When Mermaid is available use parser/render smoke tests. Otherwise check the chart type, participants, edges and delimiters and disclose the verification boundary. See [documentation check results](../DOCUMENTATION-STATUS.md).

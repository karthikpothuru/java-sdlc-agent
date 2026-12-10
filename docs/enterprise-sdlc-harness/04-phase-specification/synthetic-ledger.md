# Synthetic selected checkpoint and 09 projection

The two blocks are abbreviated teaching extracts from the fictional DEMO-101-r1 rehearsal. They are not complete checkpoint generations and cannot be used as restore inputs. Generation, event and invocation identifiers are illustrative.

## Checkpoint selection after fictional P12 rerun

Schema version: 2
Story key: DEMO-101
Execution ID: DEMO-101-r1
Generation: 000057
Predecessor: 000056
Checkpoint kind: PHASE_EXIT
Phase: P12
Execution mode: AUTONOMOUS
Evidence mode: rehearsal
Run state: RUNNING
Selected requirements: R1
Scope revision: S1
Jira governance profile: ENTERPRISE_STRICT
Source: approved sanitized export
Jira credential class: NOT_APPLICABLE
Technical enforcement for this nonlive source: NOT_APPLICABLE
Expected branch: feature/DEMO-101-ascii-trim
Approved base: BASE_A (synthetic placeholder)
Current input fingerprint: F1 (synthetic placeholder)
Corrective attempts: JUnit 1, total 1
Unresolved operation: NONE
Phase status: P12 PASSED
Evidence: hypothetical RUN-F1-FOCUSED, RUN-F1-VERIFY
Next eligible phase: P14 after P13 repair evidence reconciles
END CHECKPOINT 000057

## Corresponding fictional 09 projection

Selected checkpoint: checkpoints/000057.md
Phase evidence: P12 PASSED (F1), P13 COMPLETED (REPAIR-1)
Approved scope: APR-1 / S1
Mode and provenance: AUTONOMOUS / rehearsal
Current branch: feature/DEMO-101-ascii-trim
Open effect: NONE
Verified next phase in example: P14

A real checkpoint carries all 18 rows and the other required schema, lineage, time, workspace and budget fields. A real 09 uses exactly one row per phase. The marker and selected generation require full verified read-back before action. These abbreviations illustrate the projection relationship only.

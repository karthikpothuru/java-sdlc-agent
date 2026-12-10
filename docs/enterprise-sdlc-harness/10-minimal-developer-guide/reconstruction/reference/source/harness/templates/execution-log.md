# Phase events and observed outcomes

## Identity

Record story key, execution ID, phase, authoring role, evidence mode and UTC timestamp. Mark unknown values explicitly.

## Record

Record run/session identity and link detailed tool, role and error records. Append unique per-run event IDs. Use one stable operation ID per side effect and link intent, outcome or recovery, and checkpoint generation. Record exact authorized target or command ID, pre-state and expected postcondition on intent. On outcome, record the actual result and evidence or unresolved status. Record repairs, invalidations and material decisions. Corrections cite the superseded event.

| Event ID / operation ID | Phase and role | UTC | Type / status | Target, intent or outcome | Approval / generation / evidence |
|---|---|---|---|---|---|

## Disposition

Summarize observed outcome, unresolved items and the next permitted action. Link supporting evidence.

# Troubleshooting guide

| Symptom | What to verify | Next |
|---|---|---|
| Missing agent or slash prompt | Open root, entitlements, installed customization view | Use stock Agent mode and read explicit prompt/profile paths |
| File tool resolves wrong workspace | Actual Git root and absolute resolved path | Stop. Do not fall back to a parent/sibling. Rebind tools. |
| Jira unavailable or wrong project | Approved tenant, read scope, provider status | Use authorized complete export or hold P02 |
| Wrong branch or dirty initial checkout | HEAD, index and untracked paths | Preserve work and request owner resolution |
| Green build with no tests | Selector, report freshness, suite counts and tested revision | Treat required verification as missing until observed |
| State view and chain disagree | Validate current chain and actual operations | Repair projection only after reconciliation |
| Interrupted build or stale test XML | Original operation ID, process state, command, exit and report/revision match | Adopt an independently verified outcome. If evidence is missing, do not run a competing build. A safe authorized rerun requires a fresh linked intent. |
| Context exhaustion | Required controls and evidence remain available | Summarize scoped context and resume with same IDs |
| Stale or denied approval | Actual decision and current scope | Block affected action and renew via P08 |
| Native subagents absent | Client and settings | Use sequential specialist roles |

Consult [existing troubleshoot notes](../troubleshooting.md), [runbook](../05-quality-and-operations/operational-runbook.md) and [known implementation issues](../08-maintenance/known-issues.md).

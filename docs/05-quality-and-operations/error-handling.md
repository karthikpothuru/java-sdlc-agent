# Error handling

Classify problems before proposing edits. Preserve the first actionable diagnostic, current revision and observed effect. Record a failure or uncertainty in the run ledger and use the smallest relevant decision.

| Problem | First action | Outcome |
|---|---|---|
| Jira denied or incomplete | Check approved source and mandatory criteria | Use authorized complete export or block P02 |
| Dirty initial checkout or missing base | Preserve work. Verify root, baseline and actual branch | Pause P09 without forcing Git state |
| Source or test assertion failure | Verify diagnostic and approved scope | P13 bounded repair if eligible, then fresh P12 |
| Tool denied or result unknown | Record what was observed, check trusted equivalent | Pause or reconcile unresolved intent |
| Defective checkpoint or tampering | Do not rely on or rewrite suspect state | Preserve, use approved recovery or trusted restoration |
| Security, review or acceptance blocker | Record exact evidence and affected dependencies | Reopen only after permitted repair or report unresolved |

See [failure analysis](../../.github/skills/failure-analysis/SKILL.md), [error register](../../harness/templates/error-register.md) and [recovery choices](failure-recovery.md).

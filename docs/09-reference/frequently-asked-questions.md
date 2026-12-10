# Frequently asked questions

| Question | Answer |
|---|---|
| Do I run a Java agent service? | Use GitHub Copilot Agent mode in IntelliJ. Java is the target application. |
| Does my Copilot account authorize code edits? | It enables the host. P08 and operation-specific scope, plus client tool consent where applicable, govern effects. |
| Where is my Jira key and execution ID? | In the run folder and checkpoint identity. Retain both for resume. |
| Can another chat pick up where I left off? | Use the same IDs, rebind root, verify actual state and approvals, and reconcile effects before continuing. |
| Can I skip the Jira connector? | Use an authorized complete sanitized export with provenance, otherwise block P02. |
| Why is 09 different from the newest file? | It can lag. Validate chain, lineage and actual operations first, then repair the view. |
| Does a green build alone pass acceptance? | Required suites must be fresh and current, and mandatory criteria must be resolved with evidence. |
| Which roles run in parallel? | The baseline is sequential role contracts. Bounded read-only native delegation is conditional and unverified in the cited runs. |
| Can I publish at P18? | P18 writes local disposition. Push, merge, deploy and Jira updates need separate authorization. |

See [user guide](../06-user-guide/complete-user-guide.md), [known issues](../08-maintenance/known-issues.md) and [governance](../../harness/policies/governance.md).

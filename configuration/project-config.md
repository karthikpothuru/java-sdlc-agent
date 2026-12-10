# Project configuration

These are operator inputs. Resolve them from approved chat instructions or a reviewed, nonsecret `project-config.local.md` file in this directory. Treat conflicts as blockers.

| Setting | Required decision |
|---|---|
| Repository | Approved IntelliJ project root and repository identity |
| Base | Explicit approved fully qualified Git ref, such as `refs/heads/main` |
| Branch | Approved naming policy and exact run branch at the gate |
| Modules | Allowed source/test paths and owning teams |
| Build | JDK range, module selection, commands and required suites |
| Jira | Approved project and source, or operator-supplied export |
| Data | Authorized ignored local artifact root, classification, access, retention owner and policy or expiry, and any authorized archive or disposal rules |
| Repair | Up to three automatic corrective attempts per category and three total by default. Lower limits are allowed. |
| Controller | AUTONOMOUS, STEP_BY_STEP or READ_ONLY, absolute UTC deadline and maximum monitored dispatches |
| Alignment | Expected product/modules and behavior, root/base identity and approved branch or isolation strategy |
| Jira live | Exact Jira Cloud HTTPS site and allowed scope, official MCP server and access evidence for the [resolved governance profile](../harness/policies/governance-profiles.md) |

An approved local configuration may describe candidate scope. Profile selection and personal risk acceptance require a trusted operator decision.

Validate the inputs through [tool discovery](../harness/tools/capabilities.md). Example values are illustrative and do not authorize a repository or operation.

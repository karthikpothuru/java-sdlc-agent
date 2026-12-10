# Implementation configuration reference

| Source / property | Who provides it | Interpretation and check |
|---|---|---|
| Project: Repository | Operator or approved local Markdown | Exact canonical identity. Git verifies the root when the capability is approved. |
| Project: Base and Branch | Project policy plus trusted operator | Fully qualified base ref and observed SHA, exact branch at the gate. |
| Project: Modules | Owner/approver | Approved source/test layout and bounded paths; compare intended and actual diff. |
| Project: Build | Approved project runner | JDK, build/test commands, suite and revision. Verify wrapper security and actual reports. |
| Project: Jira | Owner/provider | Approved tenant/project and read-only scope or sanitized export. |
| Project: Data | Data owner | Local ignored root, access, classification, retention/expiry and review. |
| Project: Repair | Owner under governance ceiling | May lower maximum three; no resets or unapproved increases across resume. |
| Environment | Operator and observed IDE | Versions, tool inventory, selected entitled model and wrapper evidence. |
| Tools | Client/admin and reviewed guidance | Native aliases and permissions plus approved PowerShell and Jira read interface. |
| Frontmatter `name`, `description` | Package profiles/skills | Host discovery and presentation/matching on compatible surfaces. The body is prose, not execution configuration. |
| `applyTo` | Scoped instruction | Pattern evaluated where supported. Verify explicit loading where necessary. |
| JSON `servers`, alias and `url` | IDE installation example only | Actual connection requires approved endpoint and secure provider auth; no active MCP JSON shipped. |

Local override filenames mentioned by the guidance are optional examples and ignored. This snapshot contains no package-wide executable validator script or active JSON/YAML configuration file. YAML exists as frontmatter. Actual Copilot environment, Git and build verification remain outside the Markdown fields.

[Project source](../12-source-walkthrough/configuration/project-config.md) · [Environment source](../12-source-walkthrough/configuration/environment-config.md) · [Tool setup source](../12-source-walkthrough/configuration/tool-config.md) · [Ignore rules source](../12-source-walkthrough/configuration/.gitignore.md) · [Static validation source](../12-source-walkthrough/workflows/static-validation.md).

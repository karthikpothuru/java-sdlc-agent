# Observability implementation and sample entries

````markdown
# File-based observability

Write an execution event at start, phase transitions, approval decisions, observed errors, tool intents/outcomes and completion. Include execution and Jira IDs, session ID when visible, UTC start/end, role, phase, status and relevant artifact references. Record tools and redacted commands, approved scope, access/modification paths, exit code or tool result, report data and current-revision identity. Use actual records only. Mark unavailable fields explicitly.

Keep append-only event history with per-run event IDs and stable operation IDs. Link current [checkpoint generations](../memory/checkpoints.md) to intent and outcome evidence and preserve historical revisions needed for reconciliation. Distinguish tool intent from outcome so resume can identify uncertain side effects. Write concise decisions and citations. Exclude credentials, sensitive payloads, unrelated filenames and hidden model reasoning. Redact before writing. Use [templates](../templates/README.md) and project retention policy. Logs are local, manually produced by the agent, and can be incomplete after interruption. Markdown cannot guarantee event capture or tamper resistance. Enterprise audit and enforcement need independently configured controls.
````

| Record | When | Important field contract |
|---|---|---|
| [11 execution log](../12-source-walkthrough/observability/templates/execution-log.md) | Action boundary | Event ID identifies an event; operation ID links intent/outcome/recovery. Phase/role and UTC establish lifecycle position. Type/status, target, approval, generation and evidence distinguish proposed from observed. |
| [Agent activity](../12-source-walkthrough/observability/templates/agent-activity-log.md) | Role selection and handoff | Role and mode record native or sequential work as observed. Input identifies the delegated scope; output and timestamps support the caller's verification. |
| [Tool log](../12-source-walkthrough/observability/templates/tool-execution-log.md) | At authorized tool invocation/outcome | Capability and command/operation identify the tool. Capture sanitized parameters, pre/post observation, exit and reference. Timings require actual observation. |
| [10 approval](../12-source-walkthrough/policies/templates/approval-register.md) | Trusted decision or invalidation | Approval ID, scope revision, operation, target, branch/base SHA, paths/commands, actor/UTC/expiry and evidence bind the decision. |
| [Error register](../12-source-walkthrough/observability/templates/error-register.md) | Observed error or blocker | Category and diagnostic identify first actionable failure; phase, status and impact keep uncertainty visible. |
| [16 evaluation](../12-source-walkthrough/evaluations/templates/agent-evaluation-report.md) | P17 or separately labeled interim review | Mode/revision, hard-failure decisions, awarded scores and rationale connect disposition to current 08/12/review evidence. |
| [17 final report](../12-source-walkthrough/observability/templates/final-execution-report.md) | P18 or authorized halted reporting | Overall disposition, branch, changed paths, tests, evidence links and unresolved work connect the operator outcome to the ledger. |

The orchestrator owns shared persistence; roles or actual tools contribute observations. Story key and execution ID select the folder; phase locates a lifecycle step; operation ID links intention, effect and recovery; event ID joins the checkpoint to 11. Report paths and input revision support independent verification. Tool results are observations. Narrated summaries, judgments and unobserved times are model-authored data.

**Simulated record excerpts.** SDLC-402, execution `20260115T090000Z-illustrative`, P12.

````markdown
# Excerpt from 11-execution-log.md
| Event ID / operation ID | Phase and role | UTC | Type / status | Target, intent or outcome | Approval / generation / evidence |
|---|---|---|---|---|---|
| E-032 / TEST-01 | P12 Test Engineer | 2026-01-15T09:22:00Z | INTENT | Approved focused suite at R1 | APR-04 / 000032 / planned test evidence |
| E-033 / TEST-01 | P12 Test Engineer | 2026-01-15T09:24:00Z | OUTCOME / FAILED | Exit 1; expected 504 but observed 500 | APR-04 / 000033 / fresh R1 report |
| E-038 / TEST-02 | P12 Test Engineer | 2026-01-15T09:29:00Z | INTENT | Focused check after one scoped repair at R2 | APR-04 / 000038 / pre-run fingerprints |
| E-039 / TEST-02 | P12 SDLC Orchestrator | 2026-01-15T09:30:00Z | RECOVERY | Same invocation exited 0 with fresh scoped report | APR-04 / 000039 / 12 focused result |
| E-054 / NONE | P18 Reporting Specialist | 2026-01-15T09:36:00Z | PHASE_EXIT / COMPLETED | Simulated PASS after wider verification and acceptance | 000054 / 16 and 17 |
````

A failed tool record retains the diagnostic and matching revision. A success record retains current observation, not only a favorable prose summary. Parent or unrelated run records cannot supply missing outcomes. The package supplies no automatic telemetry, independent timestamps or tamper-resistant capture. [Evidence policy source](../12-source-walkthrough/observability/evidence.md) · [add an event](../13-hands-on-learning/extend-observability.md).

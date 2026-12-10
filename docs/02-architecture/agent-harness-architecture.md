# Agent harness architecture

A harness hosts model calls, interaction state, a tool bridge and the environment for executing actions. Harness engineering defines how a model receives bounded context, obtains tool access, produces verifiable outputs and recovers safely. A model produces judgments and tool requests. An agent combines those requests with a goal and role. A framework can supply reusable building blocks, while the platform hosts identity, models and runtime facilities. In this project GitHub Copilot provides the native harness, and the repository adds a declarative SDLC control layer.

```mermaid
flowchart LR
  subgraph IDE[IntelliJ IDEA]
    subgraph CP[GitHub Copilot native harness]
      Loop[Chat, model invocation and tool bridge]
    end
  end
  subgraph Workspace[Authorized workspace]
    O[Orchestrator profile and procedure files]
    Storage[Persistent file-based memory]
    Artifacts[Generated run artifacts]
  end
  Loop -->|Supply selected instructions and facts| Model[LLM provider]
  Model -->|Return judgments and tool requests| Loop
  O -->|Explicit reads or supported discovery| Loop
  Loop <-->|Authorized native file tools| Storage
  Loop -->|Authorized native file tools| Artifacts
  Loop <-->|Approved commands| External[Git, Maven or Gradle and JUnit]
  Loop <-.->|Optional authorized read integration| Jira[Jira MCP]
```

Copilot operates the interactive loop and tool bridge. The model applies the orchestrator profile and procedure files within that loop. Git and test tools supply independent observations. Jira MCP is optional and its live integration remains unverified for this package.

| Capability | Purpose | Mechanism | Responsible file | Provider | Input | Output | Enforcement | Validation | Limitation |
|---|---|---|---|---|---|---|---|---|---|
| Execution loop | Bounded interactive agent turns | Copilot handles turn and tool iteration | [sdlc.md](../../harness/workflows/sdlc.md) | Copilot | User request | Tool actions and reply | Client tools; phase order is instructed | Historical flow observed | No package scheduler |
| LLM invocation | Reason about task and evidence | Selected entitled model through host | [environment-config.md](../../configuration/environment-config.md) | Copilot/model | Prompt and visible context | Plans, calls, summaries | Host entitlement | Copilot UI observed | Model/provider options vary |
| Tool discovery | Inventory actual tools | P01 capability probe | [capabilities.md](../../harness/tools/capabilities.md) | Copilot and operator | Authorized root | Availability record | Host exposure plus instructions | Documented and bounded live tools observed | Availability grants no authority |
| Tool execution | Read or mutate scoped resources | Native tools or approved terminal/MCP | [tool-config.md](../../configuration/tool-config.md) | Copilot, terminal, MCP | Approved invocation | Observed result | Client, OS and service permissions | Git, file and Maven evidence | Jira MCP unverified |
| Context engineering | Choose evidence per phase | Manifest, priorities, summary | [selection.md](../../harness/context/selection.md) | Copilot context plus orchestrator | State and references | Scoped manifest | Instruction-driven selection | Implemented | No deterministic context budget |
| Memory management | Keep continuity and isolate runs | Markdown snapshots, journals, reviewed references | [model.md](../../harness/memory/model.md) | Native file tools | Run IDs and evidence | Working and episodic memory | File access plus writer instructions | Bounded recovery observed | No atomic persistence or lock |
| Skills management | Apply modular procedures | Skill folders or explicit reference | [skills.md](../../harness/architecture/skills.md) | Copilot and orchestrator | Phase/role | Procedure inputs and outputs | Discovery by client; semantics by instruction | Contracts checked | Native activation varies |
| Workflow orchestration | Order work and gates | P01–P18 phase table | [sdlc.md](../../harness/workflows/sdlc.md) | Orchestrator in Copilot | Dependencies and goals | Phase next action | Instruction-driven | Older end-to-end run | No deterministic transition engine |
| State management | Track current disposition | Checkpoint rows and 09 projection | [state.md](../../harness/workflows/state.md) | Orchestrator | Evidence and current phase | Eight status vocabulary | Instruction-driven | Bounded live cases | Metadata drift observed |
| Checkpoint management | Persist intents and outcomes | Create-only generations, read-back | [checkpoints.md](../../harness/memory/checkpoints.md) | Native file tools | Current state and IDs | Validated generation | Instruction and file permission | Live non-replay cases | No authentication |
| Human in the loop | Authorize actions | P08 and operation-specific decisions | [governance.md](../../harness/policies/governance.md) | Operator plus client | Scope, commands, branch | Recorded approval and tool consent | Business decision plus runtime prompts | Upfront match or separate approval | Stale approval must be rechecked |
| Guardrails | Limit access and writes | Root checks and governance | [workspace-boundary.md](../../harness/tools/workspace-boundary.md) | Copilot and enterprise controls | Paths and permissions | Allowed action or blocker | Behavioral plus configured controls | Boundary defect reported | A model can disregard instructions |
| Evaluation | Assess run from evidence | 100-point rubric with overrides | [rubric.md](../../harness/evaluations/rubric.md) | Evaluation Specialist | Traceability and outcomes | Evidence-linked verdict | Instruction-driven scoring | Historical report; revised rubric static | Judgment can vary |
| Verification | Observe application behavior | Approved tests/build with fresh result | [SKILL.md](../../.github/skills/test-execution/SKILL.md) | Maven or Gradle and JUnit | Current input revision | Exit, suite counts, reports | Build and runner execute checks | Maven/JUnit observed | Gradle path unverified |
| Observability | Document actions and errors | Local append-only reporting convention | [evidence.md](../../harness/observability/evidence.md) | Orchestrator and tools | Events and observations | Markdown audit records | Instruction-driven capture | Logs observed | No automatic telemetry |
| Failure recovery | Reconcile before resuming | Fresh chat and independent postconditions | [resume.md](../../harness/recovery/resume.md) | Orchestrator and operator | Run IDs, current evidence | Recovery checkpoint or blocker | Instructions and actual tool checks | Development and JUnit adoption observed | Partial/stale JUnit variant open |
| Execution environment | Anchor identity and versions | Trust workspace and pin root | [environment-config.md](../../configuration/environment-config.md) | IntelliJ, OS, Git, JDK | Project and installed tools | Pinned environment evidence | Native controls and operator checks | IntelliJ Windows baseline observed | Other IDEs unqualified |
| Artifact management | Produce consistent handoffs | Numbered and supplemental Markdown | [README.md](../../harness/templates/README.md) | Orchestrator and local storage | Phase output | Artifacts 01–17 and supplements | Schema by convention and access rules | Historical and bounded artifacts | No guaranteed completeness |

Autonomy is bounded by phase dependencies, scoped approvals, tool permissions and one state writer. The model chooses and sequences allowed actions inside the chat. It can pause or ask for a decision. Durable job scheduling, transaction guarantees and deterministic policy enforcement would require additional mechanisms. See [validation and limits](../01-overview/capabilities-and-limitations.md).

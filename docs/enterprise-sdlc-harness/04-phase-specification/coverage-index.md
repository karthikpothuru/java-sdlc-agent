# D03 specification coverage index

Every P01–P18 chapter uses sections A–H. Canonical predicates also appear in chapter 10 and the cross-phase treatment in chapters 30–40. The source map links each phase to the applicable skills, agent role, artifact template and validation cards.

| Requested items | Locations and coverage |
| --- | --- |
| 1–11 Functional specification | Phase title and A identify the exact phase, business and technical responsibilities, rationale, prohibitions, owner, role and skills. B and the dependency matrix identify prerequisites. A and the dependency matrix identify downstream work. |
| 12–21 Entry contract | B lists triggers, current prerequisites, input artifacts, scope/configuration, required state, host tools, approvals and blockers. Chapters 05–08 define shared state, settings and capability checks. The mode table in B states phase eligibility and operation restrictions. |
| 22–37 Processing | C records phase decisions and ordered operations, evidence and memory. The phase sequence and activity diagrams cover the applicable actors, tools and results. Chapters 05–08 supply the mandatory shared lifecycle, decision authority, state, context and observation rules. |
| 38–49 Implementation | D lists canonical paths and includes exact source excerpts from phase, agent, skills, decision/workflow, state, checkpoint, guardrail, artifact and scoring contracts. The explanatory text connects each excerpt to its place in execution. Chapter 03 distinguishes declarations and host enforcement. |
| 50–60 Output and exit | E lists exact emitted artifact names and phase-specific exit evidence, record updates, guardrails and rubric relevance. G provides sanitized synthetic records. Chapter 10 provides dispositions and conditional transitions. |
| 61–70 Failure and recovery | F records phase-specific failure, conditional retry or recovery, invalidation and relevant decision cards. Chapters 30–40 document the shared recovery, retries, budget, escalation, reopening and final-report behaviors. |
| 71–79 Developer operation | G explains where to inspect evidence, what failure or progress looks like, and the consistent DEMO-101 example. P08 includes a synthetic approval prompt. F and G identify the expected action when evidence or authority is missing. |
| 80–84 Maintenance and enhancements | H identifies the affected canonical contracts, downstream impact and regression cases and marks possible future automation. Chapter 41 maps proposed enhancements to downstream checks. |

For phases that produce only analysis, review, acceptance or reporting, no source or test mutation is inferred. A monitored approved read can still require a reservation. For P01/P08/P09 the orchestrator is the direct owner. Other roles remain profiles rather than separately required runtime processes. Reapproval and repair budgets apply when an affected decision or corrective edit requires them. S01/J01/A01 and related records are scenario cards; this document provides no runtime qualification.

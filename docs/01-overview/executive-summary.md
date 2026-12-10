# Executive summary

The Declarative SDLC AI Agent is a repository-installed workflow for delivering a Jira-backed Java change in IntelliJ IDEA. It connects requirements, design, implementation, verification and reporting through explicit approvals and a traceable local evidence trail. Architects review scope and design, developers carry out approved changes, and support engineers reconcile interruptions from repository evidence.

The package has 18 workflow phases, 10 agent profiles, 22 skill contracts and 17 numbered artifact types. GitHub Copilot provides the model session, editor tools and interactive execution. This repository provides the workflow and guardrail instructions. Git, the build system, JUnit and the Jira provider supply external evidence and their own enforcement.

A historical SDLC-101 run reached P18 using a synthetic export and the previous state format. Separate live trials exercised Phase 4 non-replay for development and focused JUnit, with open boundary and metadata findings. Live Jira MCP, production reliability and independent specialist delegation lack comparable evidence. See [project status](../../PROJECT-STATUS.md), [capabilities and limitations](capabilities-and-limitations.md) and [quick start](../06-user-guide/quick-start-guide.md).

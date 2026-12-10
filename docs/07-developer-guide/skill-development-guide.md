# Skill development guide

A skill belongs under `.github/skills/<name>/SKILL.md` with matching lowercase name and descriptive frontmatter. Keep the eleven headings in [skill engineering](../../harness/architecture/skills.md). Read the nearest role contract and establish triggers, inputs, allowed tools, expected output, verification, blocker path and completion. Link to shared governance rather than copying it.

## Worked example — API contract testing

This is a proposed extension. Start with [test execution](../../.github/skills/test-execution/SKILL.md), [Test Engineer](../../.github/agents/testing.agent.md), [handoffs](../../harness/workflows/handoffs.md), [project inputs](../../configuration/project-config.md), and templates [07](../../harness/templates/test-plan.md), [08](../../harness/templates/requirements-traceability.md) and [12](../../harness/templates/test-execution-report.md). Add a new skill only after a project supplies a real authorized contract runner, stable fixture/spec, compatible report and network policy.

~~~markdown
---
name: api-contract-testing
description: Verify approved API compatibility cases and capture revision-bound results.
---

# API contract testing

## Purpose
Verify compatibility for changed approved endpoints.

## Trigger conditions
P07 identifies an API criterion and P12 has an approved contract runner.

## Required inputs
Criterion, reviewed baseline contract, tested revision, command and report path.

## Preconditions
Scope and command authorization are current. Fixture and trusted runner are available.

## Required tools
Native file reads and authorized project contract-test command.

## Execution instructions
Bind each selected case to a criterion. Persist and verify operation intent,
run the approved command, then inspect exit and fresh per-case evidence.

## Expected outputs
Planned cases in 07, criterion mapping in 08 and observed result in 12.

## Verification criteria
Required contract cases were discovered and match the current input revision.

## Guardrails
Use an approved test target. Preserve existing assertions and redact outputs.

## Failure handling
Treat absent or stale results as missing. Route observed failures through P13.

## Completion conditions
Every required case has current observed evidence or a recorded blocker.
~~~

Before, P12 consumes only the configured JUnit/build plan. After, P07 adds required contract case IDs and P12 checks contract evidence under a new approved command. Add a missing-report fixture and a failing compatibility case. Validate discovery, current evidence and rubric effects. To roll back, restore the skill reference, plan/report contracts and gating together. Do not claim a runner by adding Markdown alone. See [integration walkthrough](../10-walkthrough/adding-a-new-agent-capability.md).

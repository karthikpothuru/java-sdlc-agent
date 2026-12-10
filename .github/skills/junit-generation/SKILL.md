---
name: junit-generation
description: Create or update JUnit tests that verify approved behavior.
---

# Junit Generation

## Purpose

Create or update JUnit tests that verify approved behavior.

## Trigger conditions

Test design is needed or P11 is authorized.

## Required inputs

For P07, use 01 and 05–06, criteria and existing test conventions to create 07. For P11, also use approved 07, edit scope and current branch.

## Preconditions

Read-only suggestions can precede P08. File edits require P08 and the feature branch.

## Required tools

Native read/search and scoped edit after approval.

## Execution instructions

Match JUnit version and fixtures. Add positive, boundary, invalid-input and regression cases as appropriate. Use meaningful assertions and link test symbols to criteria.

## Expected outputs

Planned cases or approved tests with 08 mapping.

## Verification criteria

At P07 verify planned cases cover the criteria and name the expected runner and evidence. At P11 verify assertions, mapping and test structure. Observed discovery and results belong to P12.

## Guardrails

Do not delete or weaken tests, add dependencies without approval, or change production code here.

## Failure handling

Record missing harness or fixtures and request a design/config decision.

## Completion conditions

P07 exits with planned IDs and fixture/runner references or explicit gaps. P11 exits with implemented test references or a blocker.

Follow the [shared governance policy](../../../harness/policies/governance.md) and [workflow](../../../harness/workflows/sdlc.md).

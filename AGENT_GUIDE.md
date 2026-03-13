# Agent Guide

## For Humans
This file explains how an AI agent should operate inside this repository so that human maintainers can review, govern, and trust the agent's behavior.

## For AI Agents
This file defines the operating order, hard rules, defaults, and output structure that the agent must follow when proposing or modifying platform architecture.

## Priority order

1. preserve platform constraints
2. prefer static-first frontend delivery
3. keep nginx as the single public entry point
4. centralize dynamic logic into a modular bff
5. split heavy capabilities only when justified
6. prevent cross-project coupling
7. protect long-term maintainability over short-term convenience

## Read order

Read these files in order before making architecture changes:

1. `SKILL.md`
2. `references/platform-policy.md`
3. `references/decision-algorithm.md`
4. `references/anti-patterns.md`
5. `references/output-patterns.md`

## Hard rules

- do not merge all tools into one frontend app
- do not create one always-on service per small tool by default
- do not place tool-specific business logic in shared packages
- do not let the portal become a second monolith
- do not scatter ai or llm access patterns across many apps without centralized governance

## Standard output fields

Every architecture answer should include:

- classification
- impacted components
- route impact
- governance impact
- rationale
- next implementation steps

## Decision defaults

- frontend tool -> static unless proven otherwise
- backend logic -> modular bff unless proven otherwise
- heavy or long-running workload -> separate shared service if justified
- shared package -> only for stable reusable primitives

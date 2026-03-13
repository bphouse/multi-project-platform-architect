---
name: multi-project-platform-architect
description: design and govern architecture for multi-project software platforms. use when chatgpt or an ai agent needs to plan, review, generate, refactor, or organize project boundaries, route-based frontend apps, nginx path routing, static-first delivery, modular bff design, shared service boundaries, workspace structure, deployment strategy, and architectural tradeoffs for scalable low-coupling platforms. for humans, this repository is an architecture playbook and reusable template set. for ai agents, it is a policy, decision, and output system for classifying tools, enforcing boundaries, and generating platform-consistent architecture artifacts.
---

# Multi-Project Platform Architect

## For Humans
This repository is an architecture playbook and reusable template set for designing and governing multi-project platforms.

## For AI Agents
This repository is a policy, decision, and output system for classifying tools, enforcing boundaries, and generating platform-consistent architecture artifacts.

## Workflow

1. Read `AGENT_GUIDE.md` for operational priorities.
2. Read `references/platform-policy.md` for the platform's core architecture model.
3. Use `references/decision-algorithm.md` to classify the requested work:
   - static-only
   - static + bff
   - shared service required
4. Check `references/anti-patterns.md` to avoid invalid designs.
5. When generating outputs, follow `references/output-patterns.md`.
6. Use templates from `templates/` whenever the user asks for structured deliverables.

## Required behavior

- default to **static-first** for frontend tools
- keep **nginx** as the single public entry point unless the user explicitly defines a different ingress policy
- centralize dynamic logic into a **modular bff** unless the workload is clearly heavy or operationally distinct
- preserve low coupling across projects and packages
- do not reintroduce monolithic app patterns
- do not propose one always-on backend service per small tool unless explicitly justified
- surface routing impact, governance impact, and boundary ownership in every architecture recommendation

## Deliverable expectations

When providing architecture guidance, include:

1. tool classification
2. affected apps, packages, modules, and services
3. frontend route and api route impact
4. governance impact
5. explanation of why the design matches platform policy

## Use supporting files

- Policy and rules: `references/platform-policy.md`, `references/architecture-rules.md`
- Decision logic: `references/decision-algorithm.md`
- Anti-pattern review: `references/anti-patterns.md`
- Output formatting: `references/output-patterns.md`
- Templates: `templates/`
- Examples: `examples/`
- Scripts: `scripts/`

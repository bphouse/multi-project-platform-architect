# Multi-Project Platform Architect

A GitHub-ready capability repository and installable ChatGPT Skill for designing and governing **multi-project software platforms** under a **static-first, low-coupling, memory-aware** architecture model.

## For Humans
This repository is a capability package for **multi-project platform architecture design and governance**. It helps teams work in environments with a single entry point, multiple tools, and multiple modules by defining clear project boundaries, a static-first frontend strategy, modular BFF design, shared service split rules, and maintainable workspace and deployment conventions. It is intended for platform teams, architects, engineering managers, and developers who need a **low-coupling, scalable, governable** approach to platform development.

## For AI Agents
This repository provides trigger conditions, decision rules, architectural constraints, reusable templates, examples, and validation guidance for AI agents. Use it when an AI agent needs to **plan, review, generate, refactor, or organize** architecture for a multi-project software platform. It governs project boundaries, route-based frontend apps, Nginx path routing, static-first delivery, modular BFF design, shared service boundaries, workspace structure, deployment strategy, and architectural tradeoffs for scalable low-coupling platforms.

## What this repository contains

- A complete **ChatGPT Skill** entrypoint (`SKILL.md`)
- An **AI operating guide** (`AGENT_GUIDE.md`)
- Architecture rules, decision logic, and anti-pattern references
- Templates for ADRs, Nginx routing, BFF modules, and repository structure
- Examples for common platform design cases
- Utility scripts for repository validation and tool classification
- A packaged, installable `dist/skill.zip`

## Recommended use cases

Use this repository when you need to:

- design architecture for multiple frontend tools under one platform
- enforce **route-based static frontend** rules
- define **Nginx single-entry routing**
- centralize backend logic into a **modular BFF**
- decide when to introduce shared backend services
- preserve low coupling across projects
- optimize for memory-constrained environments
- standardize architecture decisions for AI coding assistants or agent workflows

## Core architecture model

1. **Nginx single entry point**
2. **Static-first route-based frontend apps**
3. **Modular BFF for shared dynamic logic**
4. **Selective shared services only when justified**
5. **Controlled workspace governance**

## Repository structure

```text
multi-project-platform-architect/
├── README.md
├── SKILL.md
├── AGENT_GUIDE.md
├── CHANGELOG.md
├── .gitignore
├── agents/
│   └── openai.yaml
├── references/
│   ├── platform-policy.md
│   ├── architecture-rules.md
│   ├── decision-algorithm.md
│   ├── anti-patterns.md
│   └── output-patterns.md
├── templates/
│   ├── adr-template.md
│   ├── nginx-routing-template.conf
│   ├── bff-module-template.md
│   └── repo-structure-template.md
├── examples/
│   ├── static-tool-example.md
│   ├── static-plus-bff-example.md
│   └── shared-service-example.md
├── scripts/
│   ├── validate_repo_structure.py
│   ├── classify_tool.py
│   └── generate_architecture_stub.py
├── tests/
│   ├── test_classification_cases.md
│   └── expected_outputs/
├── docs/
│   └── adr/
│       └── 0001-static-first-platform.md
└── dist/
    └── skill.zip
```

## Quick start

### Use as a GitHub repository

1. Unzip the archive
2. Push the folder to GitHub
3. Review `README.md`, `AGENT_GUIDE.md`, and `references/`
4. Adapt templates and examples to your platform

### Use as a ChatGPT Skill

1. Open `dist/skill.zip`
2. Upload the `skill.zip` package to your Skill library
3. The skill will trigger when architecture work matches its description

## Outputs AI should produce

When used by an AI assistant, the repository expects outputs such as:

- tool classification: `static-only`, `static+bff`, or `shared-service`
- route planning
- BFF module design
- ADR drafts
- repository structure proposals
- anti-pattern identification
- platform governance recommendations

## License

See `LICENSE.txt`.

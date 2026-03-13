# Platform Policy

## Objective

Provide architecture rules for multi-project platforms that must remain scalable, low-coupling, and memory-aware.

## Core model

- nginx is the single public entry point
- frontend tools are static by default
- dynamic logic is centralized in a modular bff
- only a small number of shared services may exist when clearly justified
- repository governance must prevent monolithic drift

## Non-negotiable constraints

1. preserve a single public ingress model
2. prioritize memory efficiency
3. assume the number of tools will grow
4. keep tool boundaries clear
5. enforce backend ownership boundaries
6. preserve maintainability over convenience

## Default target structure

- `apps/` for independent frontend tools
- `packages/` for stable reusable primitives only
- `services/` for bff and a few justified shared services

## Classification summary

- `static-only`: no protected backend need
- `static+bff`: needs protected or tracked server logic
- `shared-service`: heavy, long-running, isolated, or distinct workload

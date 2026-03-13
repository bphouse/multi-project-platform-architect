# ADR 0001: Static-first platform model

- Status: Accepted

## Context
The platform hosts many small tools with differing release cycles and must preserve memory for higher-priority workloads.

## Decision
Adopt a static-first platform model with nginx as the single public entry, modular bff for shared dynamic logic, and selective shared services only when justified.

## Consequences
### Positive
- lower runtime overhead
- clearer project boundaries
- better long-term maintainability

### Negative
- requires strict workspace governance
- bff must remain modular to avoid monolithic drift

# Architecture Rules

## Frontend rules

- build each tool as an independent app
- prefer route-based deployment
- use static delivery whenever possible
- do not default to ssr
- do not centralize all page logic into a portal shell

## Backend rules

- use one modular bff entry by default
- split modules by domain or capability
- isolate heavy or specialized workloads only when necessary
- keep auth, audit, and integration concerns centralized

## Shared package rules

Allowed examples:
- ui components
- design tokens
- auth client
- logging client
- formula library
- validation schemas

Forbidden examples:
- tool-specific workflows
- page orchestration
- route ownership logic
- cross-tool business rules

## Routing rules

- nginx serves static assets directly
- nginx reverse proxies dynamic requests
- keep route naming explicit and consistent
- avoid overlapping path ownership

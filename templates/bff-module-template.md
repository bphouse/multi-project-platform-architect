# BFF Module Template

## Module name
`modules/<module-name>`

## Responsibilities
- define backend ownership for one domain or capability
- expose routes only for its owned api surface
- perform validation, orchestration, and policy checks

## Required contents
- route handlers
- service layer
- validation schemas
- error mapping
- audit hooks if applicable

## Forbidden contents
- unrelated domain logic
- direct ownership of another module's routes
- business logic with no clear module boundary

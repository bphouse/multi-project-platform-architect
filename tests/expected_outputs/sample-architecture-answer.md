# Sample Architecture Answer

## Classification
static+bff

## Impacted components
- app: apps/kfre
- bff module: modules/kfre

## Routing impact
- frontend: /tools/kfre/
- api: /api/kfre/*

## Governance impact
- auth required
- audit required
- sensitive data involved

## Rationale
This design keeps the frontend static while centralizing protected logic in the bff.

## Next steps
1. create app boundary
2. add bff module
3. define nginx route

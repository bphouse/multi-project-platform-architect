# Example: Static + BFF

## Input
A kidney risk tool that stores patient-specific results and requires audit logging.

## Classification
static+bff

## Output
- app: `apps/kfre`
- route: `/tools/kfre/`
- api: `/api/kfre/*`
- bff module: `modules/kfre`
- no separate service unless workload becomes operationally distinct

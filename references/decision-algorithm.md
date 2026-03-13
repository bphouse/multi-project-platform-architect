# Decision Algorithm

## Step 1: classify the tool

### Static-only
Choose `static-only` when all are true:
- no protected data access
- no login-gated server action
- no database write
- no audit-grade record creation
- no secret or protected server logic
- no protected system integration

### Static + BFF
Choose `static+bff` when any are true:
- protected data access
- auth or permission checks
- audit logging required
- tracked output generation required
- server validation required
- report generation or orchestration required
- internal integration required

### Shared service required
Choose `shared-service` when one or more are true:
- cpu or memory heavy workload
- long-running request
- async queue semantics required
- lifecycle differs from bff
- scaling profile differs from bff
- strict isolation or security boundary needed

## Step 2: define boundaries

Identify:
- app name
- route ownership
- api ownership
- module ownership
- service ownership if any

## Step 3: check constraints

Reject or refactor any design that:
- increases cross-tool coupling
- creates unnecessary always-on runtimes
- bypasses centralized governance
- turns the portal into a monolith

## Step 4: produce output

Always output:
- classification
- impacted components
- routing impact
- governance impact
- rationale
- implementation steps

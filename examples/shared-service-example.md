# Example: Shared Service Required

## Input
An ai-assisted report generator that produces long-running personalized summaries and requires policy controls.

## Classification
shared-service

## Output
- app remains static
- bff orchestrates request submission
- shared service: `services/llm-gateway` or `services/report-worker`
- api routes exposed through bff or dedicated internal service boundary

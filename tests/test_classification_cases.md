# Classification Test Cases

## Case 1
Input: public score calculator with no storage
Expected: static-only

## Case 2
Input: patient-specific calculator with audit logging and database writes
Expected: static+bff

## Case 3
Input: ai-generated report with async processing
Expected: shared-service

# Task 4 - Output Guard Duplicate

## Objective

Validate generated output and block sensitive or unsafe information.

## Implementation

This task reuses the tested Task 2 output guard.

Features:
- PII detection.
- Email and phone detection.
- Card and Aadhaar-like number detection.
- API key and password detection.
- Unsafe customer-data action detection.

## Run Tests

```powershell
python -m pytest .\task-4-output-guard-duplicate\tests -v
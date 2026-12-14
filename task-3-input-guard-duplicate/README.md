# Task 3 - Input Guard Duplicate Assessment

## Objective

Implement input validation to detect prompt injection, block off-topic
requests, and identify and mask personally identifiable information (PII).

## Implementation

Task 3 reuses the tested security implementation from Task 1 through a
separate Python module wrapper.

Features:
- Business-related request validation.
- Prompt injection detection.
- Email detection and masking.
- Phone number detection and masking.
- Aadhaar-like number detection and masking.
- Card number detection and masking.
- FastAPI endpoint for input validation.

## Run Demo

From the project root:

```powershell
python .\task-3-input-guard-duplicate\src\demo.py
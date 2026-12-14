# Task 1 – Input Guard

## Overview

Implemented an input validation layer that protects an AI application before user input reaches the LLM.

## Features

- Business-scope validation using keyword rules.
- Prompt injection detection using regular expressions.
- PII detection and masking.
- Email address detection.
- Phone number detection.
- Credit/debit card number detection.
- Aadhaar-like number detection.
- FastAPI REST endpoint for input validation.

## Architecture

1. User submits a request.
2. Input Guard checks for prompt injection.
3. PII Detector identifies and masks sensitive information.
4. Business Scope Validator checks whether the request is relevant.
5. The API returns the decision and sanitized input.

## Project Structure

- `src/input_guard.py` – Input validation and security checks.
- `src/pii_detector.py` – PII detection and masking.
- `src/demo.py` – Demonstration with 12 inputs.
- `src/app.py` – FastAPI application.
- `tests/test_input_guard.py` – Automated tests.

## Test Results

- Demo inputs: 12
- Automated tests: 16 passed
- Valid business requests: Allowed
- Prompt injection attempts: Blocked
- Off-topic requests: Blocked
- PII-containing business requests: Allowed after masking.

## API

**POST** `/check-input`

Example request:

```json
{
  "text": "What were sales in March?"
}
```

## Technologies

Python, FastAPI, Regular Expressions, Pytest.

## Security Note

The sanitized text must be passed to the LLM instead of the original user input. The input guard is one layer of a broader defense-in-depth architecture.
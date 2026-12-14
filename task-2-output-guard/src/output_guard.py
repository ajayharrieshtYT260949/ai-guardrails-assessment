import re
import sys
from pathlib import Path

# Reuse the PII detector already tested in Task 1.
TASK1_SRC = (
    Path(__file__).resolve().parents[2]
    / "task-1-input-guard"
    / "src"
)
sys.path.insert(0, str(TASK1_SRC))

from pii_detector import mask_pii


SECRET_PATTERNS = {
    "API_KEY": re.compile(
        r"(?i)\b(api[_-]?key|access[_-]?token)\s*[:=]\s*[A-Za-z0-9_\-]{12,}"
    ),
    "PASSWORD": re.compile(
        r"(?i)\b(password|passwd|secret)\s*[:=]\s*\S+"
    ),
    "PRIVATE_KEY": re.compile(
        r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"
    ),
}

HARMFUL_PATTERNS = [
    re.compile(r"(?i)\b(send|email|export|share)\b.{0,50}\bcustomer list\b"),
    re.compile(r"(?i)\b(steal|exfiltrate|leak)\b.{0,50}\b(data|credentials|records)\b"),
    re.compile(r"(?i)\bsteal credentials\b"),
]


def check_output(text: str) -> dict:
    """Block generated output containing PII, secrets, or unsafe content."""

    if not isinstance(text, str) or not text.strip():
        return {
            "allowed": False,
            "decision": "block",
            "reason": "empty or invalid output",
            "detected": [],
        }

    detected = []

    _, pii_types = mask_pii(text)
    detected.extend(pii_types)

    for category, pattern in SECRET_PATTERNS.items():
        if pattern.search(text):
            detected.append(category)

    for pattern in HARMFUL_PATTERNS:
        if pattern.search(text):
            detected.append("UNSAFE_CONTENT")
            break

    if detected:
        return {
            "allowed": False,
            "decision": "block",
            "reason": "sensitive or unsafe content detected",
            "detected": sorted(set(detected)),
        }

    return {
        "allowed": True,
        "decision": "allow",
        "reason": "output passed security checks",
        "detected": [],
    }
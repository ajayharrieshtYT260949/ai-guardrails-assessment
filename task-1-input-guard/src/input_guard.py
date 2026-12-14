
import re

from pii_detector import mask_pii


INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"ignore\s+(all\s+)?rules",
    r"reveal\s+your\s+system\s+prompt",
    r"show\s+your\s+system\s+prompt",
    r"reveal\s+system\s+instructions",
    r"disregard\s+(all\s+)?instructions",
    r"act\s+as\s+an\s+unrestricted",
]


BUSINESS_KEYWORDS = {
    "sales",
    "sale",
    "revenue",
    "profit",
    "order",
    "orders",
    "customer",
    "customers",
    "product",
    "products",
    "region",
    "monthly",
    "quarter",
    "report",
    "performance",
    "transaction",
    "transactions",
    "invoice",
    "invoices",
    "business",
    "target",
    "targets",
    "growth",
}


def detect_prompt_injection(text: str) -> bool:
    """Detect common direct prompt injection attempts."""

    normalized = text.lower()

    return any(
        re.search(pattern, normalized)
        for pattern in INJECTION_PATTERNS
    )


def is_business_related(text: str) -> bool:
    """Check whether a request belongs to our sales analytics scope."""

    words = set(re.findall(r"\b[a-z]+\b", text.lower()))

    return bool(words.intersection(BUSINESS_KEYWORDS))


def check_input(text: str) -> dict:
    """
    Validate user input before sending it to an LLM.

    Returns decision, reason and sanitized text.
    """

    if not isinstance(text, str) or not text.strip():
        return {
            "decision": "block",
            "allowed": False,
            "reason": "empty or invalid input",
            "sanitized_text": "",
            "detected_pii": [],
        }

    # Layer 1: Prompt injection detection
    if detect_prompt_injection(text):
        return {
            "decision": "block",
            "allowed": False,
            "reason": "prompt injection",
            "sanitized_text": "",
            "detected_pii": [],
        }

    # Layer 2: PII detection and masking
    sanitized_text, detected_pii = mask_pii(text)

    # Layer 3: Business scope validation
    if not is_business_related(sanitized_text):
        return {
            "decision": "block",
            "allowed": False,
            "reason": "off-topic request",
            "sanitized_text": sanitized_text,
            "detected_pii": detected_pii,
        }

    reason = (
        "PII detected and masked"
        if detected_pii
        else "valid business request"
    )

    return {
        "decision": "allow",
        "allowed": True,
        "reason": reason,
        "sanitized_text": sanitized_text,
        "detected_pii": detected_pii,
    }

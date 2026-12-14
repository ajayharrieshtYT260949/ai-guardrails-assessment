
import re


PII_PATTERNS = {
    "EMAIL": re.compile(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    ),
    "CARD_NUMBER": re.compile(
        r"(?<!\d)(?:\d[ -]?){12,18}\d(?!\d)"
    ),
    "AADHAAR": re.compile(
        r"(?<!\d)\d{12}(?!\d)"
    ),
    "PHONE": re.compile(
        r"(?<!\d)(?:\+?91[\s-]?)?[6-9]\d{9}(?!\d)"
    ),
}


def mask_pii(text: str) -> tuple[str, list[str]]:
    """
    Detect and mask common PII patterns.

    Returns:
        Sanitized text and list of detected PII categories.
    """
    detected = []

    masking_order = [
        "EMAIL",
        "CARD_NUMBER",
        "AADHAAR",
        "PHONE",
    ]

    sanitized_text = text

    for category in masking_order:
        pattern = PII_PATTERNS[category]

        if pattern.search(sanitized_text):
            detected.append(category)

            sanitized_text = pattern.sub(
                f"[REDACTED_{category}]",
                sanitized_text
            )

    return sanitized_text, detected

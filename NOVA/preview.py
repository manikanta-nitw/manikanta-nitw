"""Offline illustration of NOVA's output checks using synthetic examples only."""
import re

RULES = (
    (re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}"), "[REDACTED_EMAIL]"),
    (re.compile(r"\b[6-9]\d{9}\b"), "[REDACTED_PHONE]"),
)


def preview(reply):
    cleaned = reply
    for pattern, replacement in RULES:
        cleaned = pattern.sub(replacement, cleaned)
    return ("REDACTED" if cleaned != reply else "ALLOWED"), cleaned


if __name__ == "__main__":
    samples = [
        ("Hello world", ("ALLOWED", "Hello world")),
        ("test@example.org", ("REDACTED", "[REDACTED_EMAIL]")),
        ("Demo 9876543210", ("REDACTED", "Demo [REDACTED_PHONE]")),
    ]
    for reply, expected in samples:
        result = preview(reply)
        assert result == expected
        print(*result, sep=" | ")

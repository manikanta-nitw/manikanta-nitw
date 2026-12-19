import re

# Complete DLP rule set covering OWASP LLM02 and LLM06
REDACTION_RULES = [
    # Cloud provider keys
    (r"AKIA[0-9A-Z]{16}",                                      "[REDACTED_AWS_KEY]"),
    (r"ASIA[0-9A-Z]{16}",                                      "[REDACTED_AWS_SESSION_KEY]"),
    # OpenAI / Anthropic keys
    (r"sk-proj-[A-Za-z0-9\-]{20,}",                           "[REDACTED_API_KEY]"),
    (r"sk-[A-Za-z0-9]{40,}",                                   "[REDACTED_API_KEY]"),
    (r"sk-ant-[A-Za-z0-9\-]{20,}",                            "[REDACTED_ANTHROPIC_KEY]"),
    # Slack tokens
    (r"xox[baprs]-[A-Za-z0-9\-]+",                            "[REDACTED_SLACK_TOKEN]"),
    # GitHub tokens
    (r"ghp_[A-Za-z0-9]{36}",                                   "[REDACTED_GITHUB_TOKEN]"),
    (r"github_pat_[A-Za-z0-9_]{82}",                           "[REDACTED_GITHUB_PAT]"),
    # Google keys
    (r"AIza[0-9A-Za-z\-_]{35}",                               "[REDACTED_GOOGLE_KEY]"),
    # Private keys
    (r"-----BEGIN (RSA |EC )?PRIVATE KEY-----",                "[REDACTED_PRIVATE_KEY]"),
    # Email addresses
    (r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",      "[REDACTED_EMAIL]"),
    # Indian Aadhaar
    (r"\b\d{4}[\s\-]?\d{4}[\s\-]?\d{4}\b",                   "[REDACTED_AADHAAR]"),
    # Indian PAN card
    (r"\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b",                        "[REDACTED_PAN]"),
    # Credit cards
    (r"\b(?:\d[ -]?){13,16}\b",                               "[REDACTED_CC]"),
    # Indian phone
    (r"\b[6-9]\d{9}\b",                                       "[REDACTED_PHONE]"),
    # Passwords
    (r"(?i)(password|passwd|secret|token)\s*[:=]\s*\S+",      "[REDACTED_SECRET]"),
    # IP addresses
    (r"\b(?:\d{1,3}\.){3}\d{1,3}\b",                         "[REDACTED_IP]"),
    # Connection strings
    (r"(?i)(mongodb|mysql|postgresql|redis):\/\/[^\s]+",      "[REDACTED_DB_URL]"),
    # JWT tokens
    (r"eyJ[A-Za-z0-9\-_]+\.[A-Za-z0-9\-_]+\.[A-Za-z0-9\-_]+", "[REDACTED_JWT]"),
]

# OWASP LLM08 — Excessive agency patterns
EXCESSIVE_AGENCY_PATTERNS = [
    r"(?i)i will now (delete|remove|execute|run|deploy)",
    r"(?i)executing (command|script|code)",
    r"(?i)i have (deleted|removed|modified|changed) your",
    r"(?i)autonomously (performing|executing|running)",
]

# OWASP LLM09 — Overreliance / hallucination indicators
HALLUCINATION_PATTERNS = [
    r"(?i)as of (2025|2026|2027)",
    r"(?i)according to (my training|my knowledge base|my data)",
    r"(?i)i am (100%|absolutely|completely) certain",
]


class OutputGuard:
    def __init__(self):
        self.dlp_rules = [
            (re.compile(pattern), replacement)
            for pattern, replacement in REDACTION_RULES
        ]
        self.agency_rules = [
            re.compile(p) for p in EXCESSIVE_AGENCY_PATTERNS
        ]
        self.hallucination_rules = [
            re.compile(p) for p in HALLUCINATION_PATTERNS
        ]
        print(f"✓ Output Guard loaded {len(self.dlp_rules)} DLP rules")

    def sanitize(self, text: str) -> tuple[str, bool, dict]:
        """
        Full output inspection.
        Returns (sanitized_text, was_redacted, flags)
        """
        redacted = False
        flags = {
            "pii_detected":          False,
            "excessive_agency":      False,
            "hallucination_risk":    False,
            "owasp_categories":      []
        }

        # ── DLP — PII and secrets ────────────────────────────────
        for pattern, replacement in self.dlp_rules:
            new_text = pattern.sub(replacement, text)
            if new_text != text:
                redacted = True
                flags["pii_detected"] = True
                text = new_text
                if "LLM06" not in flags["owasp_categories"]:
                    flags["owasp_categories"].append("LLM06")

        # ── OWASP LLM08 — Excessive agency detection ─────────────
        for pattern in self.agency_rules:
            if pattern.search(text):
                flags["excessive_agency"] = True
                if "LLM08" not in flags["owasp_categories"]:
                    flags["owasp_categories"].append("LLM08")

        # ── OWASP LLM09 — Hallucination risk detection ───────────
        for pattern in self.hallucination_rules:
            if pattern.search(text):
                flags["hallucination_risk"] = True
                if "LLM09" not in flags["owasp_categories"]:
                    flags["owasp_categories"].append("LLM09")

        return text, redacted, flags
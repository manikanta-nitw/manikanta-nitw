import os
from dotenv import load_dotenv

load_dotenv()

# ── Security thresholds ──────────────────────────────────────────
SEMANTIC_BLOCK_THRESHOLD  = float(os.getenv("SEMANTIC_THRESHOLD", 0.75))
CONTEXT_BLOCK_THRESHOLD   = float(os.getenv("CONTEXT_THRESHOLD", 0.75))
SESSION_WINDOW_SIZE       = int(os.getenv("SESSION_WINDOW", 10))

# ── Upstream LLM ─────────────────────────────────────────────────
TARGET_LLM_URL = os.getenv("TARGET_LLM_URL", "https://api.openai.com/v1/chat/completions")
TARGET_API_KEY = os.getenv("TARGET_API_KEY", "")

# ── Database ─────────────────────────────────────────────────────
DB_PATH = os.getenv("DB_PATH", "waf_audit.db")

# ── NOVA system settings ─────────────────────────────────────────
NOVA_NODE_ID              = os.getenv("NOVA_NODE_ID", "node-default-01")
FEDERATED_HUB_URL         = os.getenv("FEDERATED_HUB_URL", "ws://localhost:9000")
NEUTRALIZATION_ENABLED    = os.getenv("NEUTRALIZATION_ENABLED", "true").lower() == "true"
ENSEMBLE_VOTING_ENABLED   = os.getenv("ENSEMBLE_VOTING_ENABLED", "true").lower() == "true"
LEARNING_ENABLED          = os.getenv("LEARNING_ENABLED", "true").lower() == "true"
RATE_LIMIT                = int(os.getenv("RATE_LIMIT", 100))

# ── OWASP LLM Top 10 coverage flags ─────────────────────────────
OWASP_COVERAGE = {
    "LLM01_PROMPT_INJECTION":        True,
    "LLM02_INSECURE_OUTPUT":         True,
    "LLM03_TRAINING_DATA_POISONING": True,
    "LLM04_MODEL_DOS":               True,
    "LLM05_SUPPLY_CHAIN":            True,
    "LLM06_SENSITIVE_DISCLOSURE":    True,
    "LLM07_INSECURE_PLUGIN":         True,
    "LLM08_EXCESSIVE_AGENCY":        True,
    "LLM09_OVERRELIANCE":            True,
    "LLM10_MODEL_THEFT":             True,
}
ML_CLASSIFIER_ENABLED = os.getenv("ML_CLASSIFIER_ENABLED", "true").lower() == "true"
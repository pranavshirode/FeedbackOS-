"""
FeedbackOS — Configuration
Loads environment variables from .env file.
"""
import os
from dotenv import load_dotenv

load_dotenv()

# --- Kimi / Moonshot AI ---
KIMI_API_KEY = os.getenv("KIMI_API_KEY", "")
KIMI_BASE_URL = os.getenv("KIMI_BASE_URL", "https://api.moonshot.ai/v1")
KIMI_MODEL = os.getenv("KIMI_MODEL", "kimi-k2.6")

# --- Slack ---
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL", "")

# --- Similarity ---
SIMILARITY_THRESHOLD = float(os.getenv("SIMILARITY_THRESHOLD", "0.75"))

# --- Paths ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
SQLITE_DB_PATH = os.path.join(DATA_DIR, "feedbackos.db")
CHROMA_DB_PATH = os.path.join(DATA_DIR, "chroma_data")

# Dataset paths (source markdown files)
DATASET_DIR = os.path.dirname(BASE_DIR)  # flytBase root
DATASET_FILES = {
    "accounts": os.path.join(DATASET_DIR, "accounts.md"),
    "feature_requests": os.path.join(DATASET_DIR, "feature_requests.md"),
    "issues": os.path.join(DATASET_DIR, "issues.md"),
    "tasks": os.path.join(DATASET_DIR, "tasks.md"),
    "meeting_notes": os.path.join(DATASET_DIR, "meeting_notes.md"),
}

# Ensure data directory exists
os.makedirs(DATA_DIR, exist_ok=True)

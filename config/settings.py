
# config/settings.py
# Central configuration file for the Maths & Data Search Assistant

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ─────────────────────────────────────────────
# API KEYS
# ─────────────────────────────────────────────
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

# ─────────────────────────────────────────────
# LLM SETTINGS
# ─────────────────────────────────────────────
DEFAULT_MODEL = "llama3-70b-8192"
AVAILABLE_MODELS = [
    "openai/gpt-oss-120b",
]
DEFAULT_TEMPERATURE = 0.5
DEFAULT_MAX_TOKENS = 1024

# ─────────────────────────────────────────────
# EMBEDDING SETTINGS
# ─────────────────────────────────────────────
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# ─────────────────────────────────────────────
# VECTOR DATABASE SETTINGS
# ─────────────────────────────────────────────
VECTORDB_PATH = "./vectordb"
COLLECTION_NAME = "maths_assistant_docs"

# ─────────────────────────────────────────────
# RAG SETTINGS
# ─────────────────────────────────────────────
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
TOP_K_RESULTS = 5

# ─────────────────────────────────────────────
# FILE UPLOAD SETTINGS
# ─────────────────────────────────────────────
UPLOAD_DIR = "./uploads"
EXPORT_DIR = "./exports"
ALLOWED_EXTENSIONS = [".pdf", ".csv", ".xlsx", ".xls", ".docx", ".txt", ".json"]
MAX_FILE_SIZE_MB = 50

# ─────────────────────────────────────────────
# APP SETTINGS
# ─────────────────────────────────────────────
APP_TITLE = "Innovative Maths & Data Search Assistant"
APP_ICON = "🧮"
APP_VERSION = "1.0.0"

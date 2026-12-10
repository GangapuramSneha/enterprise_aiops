
import os
from pathlib import Path


# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Application configuration
APP_NAME = "Agentic AIOps"
APP_VERSION = "1.0.0"

# LLM provider configuration
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434"
).rstrip("/")

LLM_MODEL = os.getenv(
    "LLM_MODEL",
    "llama-3.2-3b-it:latest"
)

FALLBACK_MODEL = "gemma-3-4b-it:latest"

EMBEDDING_MODEL = "gte-large:latest"

EMBEDDING_DIMENSION = 1024

# LLM performance settings
LLM_TIMEOUT = 120
LLM_TEMPERATURE = 0
LLM_MAX_TOKENS = 300
LLM_CONTEXT_SIZE = 4096
LLM_KEEP_ALIVE = "10m"

# Agent safety limits
MAX_AGENT_ITERATIONS = 3

# Database configuration
DATABASE_PATH = BASE_DIR / "aiops.db"

# AWS configuration for future integration
AWS_REGION = os.getenv(
    "AWS_REGION",
    "ap-south-1"
)

# Safety configuration
SIMULATED_REMEDIATION = True
REQUIRE_HUMAN_APPROVAL = True

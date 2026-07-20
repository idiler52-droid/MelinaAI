"""
MelinaAI v4 Settings
"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]
ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE)


class Settings:
    """Global application settings."""

    APP_NAME: str = os.getenv("APP_NAME", "MelinaAI")
    VERSION: str = os.getenv("VERSION", "4.0.0-alpha1")
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"

    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

    OLLAMA_URL: str = os.getenv(
        "OLLAMA_URL",
        "http://localhost:11434"
    )

    CHAT_MODEL: str = os.getenv(
        "CHAT_MODEL",
        "kartal:latest"
    )

    INTENT_MODEL: str = os.getenv(
        "INTENT_MODEL",
        "hermes3:3b"
    )

    LOG_DIR = BASE_DIR / "logs"
    MEMORY_DIR = BASE_DIR / "memory"

    def initialize(self) -> None:
        self.LOG_DIR.mkdir(parents=True, exist_ok=True)
        self.MEMORY_DIR.mkdir(parents=True, exist_ok=True)


settings = Settings()
settings.initialize()
"""
Configuration management for ScamSnare.

Loads settings from environment variables with sensible defaults.
"""

import os
from dotenv import load_dotenv

# Load .env file if it exists
load_dotenv()


class Config:
    """Application configuration loaded from environment variables."""

    # Flask
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"

    # Admin
    ADMIN_TOKEN = os.getenv("ADMIN_TOKEN", "admin")

    # Ngrok
    NGROK_AUTH_TOKEN = os.getenv("NGROK_AUTH_TOKEN", "")

    # Server
    PORT = int(os.getenv("PORT", 8000))

    # Capture settings
    CAPTURE_INTERVAL_MS = int(os.getenv("CAPTURE_INTERVAL_MS", 400))
    GAME_DURATION_SECONDS = int(os.getenv("GAME_DURATION_SECONDS", 15))

    # Directories
    BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    CAPTURE_DIR = os.path.join(BASE_DIR, "captures")
    LOG_DIR = os.path.join(BASE_DIR, "logs")


class TestConfig(Config):
    """Configuration for testing."""

    TESTING = True
    DEBUG = True
    CAPTURE_DIR = os.path.join(Config.BASE_DIR, "test_captures")
    LOG_DIR = os.path.join(Config.BASE_DIR, "test_logs")

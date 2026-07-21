from pathlib import Path
from dotenv import load_dotenv
import os
from core.exceptions import ConfigurationError

ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")

APP_NAME = os.getenv("APP_NAME")
APP_VERSION = os.getenv("APP_VERSION")
DEBUG = os.getenv("DEBUG", "True").lower() == "true"
AI_PROVIDER = os.getenv("AI_PROVIDER")
MODEL = os.getenv("MODEL")

class Settings:
    def __init__(self):
        # ==========================
        # Application
        # ==========================
        self.APP_NAME = APP_NAME
        self.APP_VERSION = APP_VERSION
        self.DEBUG = DEBUG
        self.AI_PROVIDER = AI_PROVIDER
        self.MODEL = MODEL
        self.OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
        self.OPENROUTER_BASE_URL = os.getenv("OPENROUTER_BASE_URL")

    def validate(self):
        required = {
            "AI_PROVIDER": self.AI_PROVIDER,
            "MODEL": self.MODEL
        }
        if self.AI_PROVIDER == "openrouter":
            required["OPENROUTER_API_KEY"] = self.OPENROUTER_API_KEY
            required["OPENROUTER_BASE_URL"] = self.OPENROUTER_BASE_URL
        if self.AI_PROVIDER == "gemini":
            required["GEMINI_API_KEY"] = self.GEMINI_API_KEY
        missing = []
        for key, value in required.items():
            if value is None or value == "":
                missing.append(key)
        if missing:
            raise ConfigurationError(
                "Missing configuration values:\n\n"
                + "\n".join(missing)
            )        
        
settings= Settings()
settings.validate()



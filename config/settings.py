from pathlib import Path
from dotenv import load_dotenv
import os

ROOT_DIR = Path(__file__).resolve().parent.parent

load_dotenv(ROOT_DIR / ".env")

APP_NAME = os.getenv("APP_NAME")
APP_VERSION = os.getenv("APP_VERSION")
DEBUG = os.getenv("DEBUG")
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
        if not self.APP_NAME:
            raise ValueError("APP_NAME is missing.")
        
settings= Settings()
settings.validate()



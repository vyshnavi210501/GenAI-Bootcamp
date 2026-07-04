import os
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

class Settings:
    APP_NAME = os.getenv("APP_NAME", "GenAI Backend")
    APP_VERSION = os.getenv("APP_VERSION", "0.1.0")
    DEBUG = os.getenv("DEBUG", "false").lower() in {"true", "1", "yes"}
    MODEL_NAME = os.getenv("MODEL_NAME", os.getenv("LLM_MODEL", "gpt-4"))
    LLM_API_KEY = os.getenv("LLM_API_KEY", "")
    LLM_BASE_URL = os.getenv("LLM_BASE_URL", "")

settings = Settings()
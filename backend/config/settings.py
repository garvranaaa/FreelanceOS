import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv

# Locate project base directory containing the .env file
BASE_DIR = Path(__file__).resolve().parent.parent.parent
env_file_path = BASE_DIR / ".env"

if env_file_path.exists():
    load_dotenv(dotenv_path=env_file_path)

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=env_file_path if env_file_path.exists() else None,
        env_file_encoding='utf-8',
        extra='ignore'
    )

    # API Server configuration
    PORT: int = 8000
    HOST: str = "0.0.0.0"
    DEBUG: bool = True

    # LLM Provider API Keys
    GEMINI_API_KEY: str | None = None
    OPENAI_API_KEY: str | None = None

    # Database connection string
    DATABASE_URL: str = "sqlite:///./freelance_os.db"

    # Security config
    SECRET_KEY: str = "default_secret_key_for_development_purposes"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

settings = Settings()

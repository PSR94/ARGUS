from __future__ import annotations
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="ARGUS_", env_file=".env", extra="ignore")
    env: str = "local"
    database_url: str = "sqlite:///./argus-local.db"
    redis_url: str = "redis://localhost:6379/0"
    default_provider: str = "mock"
    report_dir: Path = Path("evidence-store/reports")
    log_level: str = "INFO"
    openai_compatible_base_url: str | None = None
    openai_compatible_api_key: str | None = None
    openai_compatible_model: str | None = None
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.1"

settings = Settings()

"""Configuration values for selecting external-service implementations."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    stt_provider: str = "whisper"
    tts_provider: str = "noop"
    llm_provider: str = "ollama"
    embedding_provider: str = "voyage"
    vector_store_provider: str = "chroma"


settings = Settings()

"""Runtime configuration. `PROVIDER` + model names select which back end runs,
which is what makes multi-provider / multi-model comparison a config swap.
"""

from __future__ import annotations

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="QUIRE_", env_file=".env", extra="ignore"
    )

    # Which provider implementation to use: "local" (Ollama) for now.
    provider: str = "local"

    # Local (Ollama) back end.
    ollama_host: str = "http://localhost:11434"
    llm_model: str = "qwen2.5:1.5b"
    embed_model: str = "bge-m3"

    request_timeout_s: float = 120.0


@lru_cache
def get_settings() -> Settings:
    return Settings()

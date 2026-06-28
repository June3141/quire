"""Provider factory. `get_provider()` reads settings and returns the back end
selected by `QUIRE_PROVIDER`. Today only "local" (Ollama) exists; vertex /
anthropic plug in here behind the same `LLM` / `Embedder` protocols.
"""

from __future__ import annotations

from quire.config import Settings, get_settings

from .base import LLM, Embedder, EmbeddingResult, LLMResult, Usage
from .local import OllamaProvider

__all__ = [
    "LLM",
    "Embedder",
    "EmbeddingResult",
    "LLMResult",
    "Usage",
    "OllamaProvider",
    "get_provider",
]


def get_provider(settings: Settings | None = None) -> OllamaProvider:
    settings = settings or get_settings()
    if settings.provider == "local":
        return OllamaProvider(
            host=settings.ollama_host,
            llm_model=settings.llm_model,
            embed_model=settings.embed_model,
            timeout_s=settings.request_timeout_s,
        )
    raise ValueError(f"Unknown provider: {settings.provider!r}")

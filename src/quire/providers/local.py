"""Local back end backed by Ollama (http://localhost:11434).

Used as the v0 dev driver: no API key, zero cost, and any pulled model can be
swapped in by name. Talks to Ollama's native HTTP API directly (no SDK) to keep
the token/latency plumbing visible.
"""

from __future__ import annotations

import httpx

from .base import EmbeddingResult, LLMResult, Usage

_NS = 1e9  # Ollama reports durations in nanoseconds.


class OllamaProvider:
    def __init__(
        self,
        host: str,
        llm_model: str,
        embed_model: str,
        timeout_s: float = 120.0,
    ) -> None:
        self.llm_model = llm_model
        self.embed_model = embed_model
        self._client = httpx.AsyncClient(base_url=host, timeout=timeout_s)

    async def aclose(self) -> None:
        await self._client.aclose()

    async def complete(self, prompt: str, **kwargs: object) -> LLMResult:
        resp = await self._client.post(
            "/api/generate",
            json={"model": self.llm_model, "prompt": prompt, "stream": False},
        )
        resp.raise_for_status()
        d = resp.json()
        return LLMResult(
            text=d["response"],
            model=self.llm_model,
            usage=Usage(
                prompt_tokens=d.get("prompt_eval_count"),
                output_tokens=d.get("eval_count"),
                total_seconds=d["total_duration"] / _NS,
                eval_seconds=d["eval_duration"] / _NS if "eval_duration" in d else None,
            ),
        )

    async def embed(self, texts: list[str]) -> EmbeddingResult:
        resp = await self._client.post(
            "/api/embed",
            json={"model": self.embed_model, "input": texts},
        )
        resp.raise_for_status()
        d = resp.json()
        return EmbeddingResult(
            vectors=d["embeddings"],
            model=self.embed_model,
            usage=Usage(
                prompt_tokens=d.get("prompt_eval_count"),
                total_seconds=d.get("total_duration", 0.0) / _NS,
            ),
        )

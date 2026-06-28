"""Provider abstraction: the seam that lets local / Vertex / Anthropic back ends be
compared with the *same* code.

Every call returns its token + latency usage so cost instrumentation can be layered
on without each provider knowing about it. Methods are async because provider calls
are I/O-bound (network round trips) and the API layer will be async too.
"""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from pydantic import BaseModel


class Usage(BaseModel):
    """Per-call accounting. The hook every cost/eval report reads from.

    Token counts are nullable because not every back end reports them; latency is
    always measured by the provider wrapper itself, so it is always present.
    """

    prompt_tokens: int | None = None
    output_tokens: int | None = None
    total_seconds: float
    eval_seconds: float | None = None


class LLMResult(BaseModel):
    text: str
    model: str
    usage: Usage


class EmbeddingResult(BaseModel):
    vectors: list[list[float]]
    model: str
    usage: Usage

    @property
    def dim(self) -> int:
        """Vector dimensionality — must match the pgvector column (e.g. bge-m3 -> 1024)."""
        return len(self.vectors[0]) if self.vectors else 0


@runtime_checkable
class LLM(Protocol):
    async def complete(self, prompt: str, **kwargs: object) -> LLMResult: ...


@runtime_checkable
class Embedder(Protocol):
    async def embed(self, texts: list[str]) -> EmbeddingResult: ...

# 0002. Use Python (not Rust) for the backend / AI core

- **Status:** Accepted
- **Date:** 2026-06-28

## Context

The author prefers statically typed languages (Rust) but explicitly de-prioritised
that preference for this project. The project targets Applied AI Engineer / FDE
roles and aligns with a GCP/Vertex day job. The work is dominated by the LLM/RAG
ecosystem (provider SDKs, PDF/OCR, Japanese morphological analysis, eval tooling,
pgvector clients), which is overwhelmingly Python-first. The workload is I/O-bound
(network calls to model endpoints), so raw language performance is not the
bottleneck.

## Decision

Write the backend and AI core in **Python 3.12 (managed by uv)**. Recover the
type-safety affinity with **pyright (strict) + Pydantic v2** at all boundaries. A
future frontend will be **TypeScript/Next.js**. Rust is reserved as an *optional
later* carve-out for a CPU hot path (e.g. PDF preprocessing) only if one ever
appears — not now.

## Consequences

- Maximum velocity and ecosystem access; matches the career narrative.
- Static-typing comfort via pyright/Pydantic, enforced in CI.
- We accept Python's runtime performance ceiling, which is irrelevant for an
  I/O-bound LLM app.

# 0005. Hand-roll the provider abstraction (no LLM framework)

- **Status:** Accepted
- **Date:** 2026-06-28

## Context

The project's differentiation is the visibility of token → cost accounting and
side-by-side provider comparison. Large frameworks (LangChain et al.) abstract over
providers but hide exactly the token/cost/latency plumbing we want to showcase.

## Decision

Hand-roll a thin abstraction in `src/quire/providers/`:

- `base.py` — `LLM` / `Embedder` **Protocols** (structural typing, no inheritance
  required) returning Pydantic results that always carry a `Usage` (tokens +
  latency) — the single hook cost/eval reads from.
- Methods are **async** (provider calls are I/O-bound; the API layer will be async).
- `local.py` talks to Ollama's HTTP API directly (no SDK).
- `get_provider()` selects the back end from `QUIRE_PROVIDER`; vertex / anthropic
  implement the same protocols.

## Consequences

- The cost/token seam is explicit and ours — the thing we want to demonstrate.
- We write per-provider adapters ourselves instead of getting them for free.
- Swapping or comparing providers/models is a config change, not a code change.

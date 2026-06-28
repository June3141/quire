# 0004. Use local Ollama as the v0 development driver

- **Status:** Accepted
- **Date:** 2026-06-28

## Context

We want the pipeline to *run* end to end (including L2 generation) and to compare
several models, while ignoring answer accuracy for now. Doing that against paid
cloud APIs means keys, cost, and rate limits from day one. The dev machine has an
**AMD Radeon RX 5700 XT (Navi10 / gfx1010)** — unsupported by ROCm but usable via
**Vulkan**.

## Decision

Run **Ollama (the `ollama-vulkan` build)** as the local back end and the v0 dev
driver. Vulkan gives real GPU acceleration on this card (~7.3 GiB VRAM, confirmed
full-layer offload). Starter models: `qwen2.5:1.5b`, `gemma2:2b` (LLM comparison),
`bge-m3` (embeddings, 1024-dim → pins the pgvector column). Cost instrumentation
still records tokens + latency locally and computes a **"shadow cost"** from cloud
price tables, so the cost dashboard grows without spending money. Vertex / Anthropic
plug in later behind the same abstraction (see ADR-0005).

## Consequences

- L2 runs with no API key, zero cost; multi-model comparison is a config swap.
- Accuracy is intentionally poor at first (small models, sometimes wrong language);
  this is acceptable at the "make it run" stage and addressed later via eval.
- Local serving is via `ollama serve` (user process, models in `~/.ollama`); for a
  persistent service, enable the systemd unit (runs as the `ollama` user → separate
  model store).

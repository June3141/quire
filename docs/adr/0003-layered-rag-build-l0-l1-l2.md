# 0003. Build retrieval in layers (L0→L1→L2) and let eval prove each

- **Status:** Accepted
- **Date:** 2026-06-28

## Context

"Book QA with cited answers" does not inherently require a generative LLM:
retrieval (finding the right passage) and generation (synthesising an answer) are
separable. An extractive search engine answers "where does the book say X?" with
zero hallucination and near-zero cost. The LLM only earns its place for synthesis
(summary, cross-chapter comparison, natural-language answers) — and that is exactly
where the project's differentiation (cost, provider comparison, faithfulness eval)
lives.

## Decision

Build in layers and measure the marginal value of each rather than assuming the LLM:

- **L0** — lexical search (SudachiPy + BM25 / pgroonga). No neural models, free.
- **L1** — add embeddings for semantic / hybrid retrieval.
- **L2** — add LLM generation for cited, synthesised answers.

The eval harness compares layers (e.g. extractive vs generated) so "is the LLM
worth it?" becomes a *measured result* — which is itself the eval story.

## Consequences

- A useful, evaluable product exists before any LLM cost/latency/keys are involved.
- The faithfulness/cost trade-off of generation is quantified, not asserted.
- Slightly more upfront structure (the harness must support comparing layers).

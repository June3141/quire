# Architecture Decision Records

We record every architecturally significant decision as a short, immutable ADR
(lightweight [Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) style).

## Rules

- One decision per file: `NNNN-kebab-title.md`, numbered sequentially.
- ADRs are **append-only**. Don't rewrite history — if a decision changes, add a
  new ADR and set the old one's status to `Superseded by ADR-XXXX`.
- Copy `template.md` for new records.

## Index

| ADR | Title | Status |
| --- | --- | --- |
| [0001](0001-record-architecture-decisions.md) | Record architecture decisions | Accepted |
| [0002](0002-use-python-not-rust.md) | Use Python (not Rust) for the backend / AI core | Accepted |
| [0003](0003-layered-rag-build-l0-l1-l2.md) | Build retrieval in layers (L0→L1→L2) and let eval prove each | Accepted |
| [0004](0004-local-ollama-as-dev-driver.md) | Use local Ollama as the v0 development driver | Accepted |
| [0005](0005-hand-rolled-provider-abstraction.md) | Hand-roll the provider abstraction (no LLM framework) | Accepted |
| [0006](0006-git-branching-and-squash-merge.md) | Git branching: main / develop / feature + squash merge | Accepted |
| [0007](0007-env-and-direnv.md) | Configuration via .env + direnv (.envrc) | Accepted |
| [0008](0008-secret-scanning.md) | Secret scanning (layered) | Accepted |
| [0009](0009-dependency-vulnerability-policy.md) | Dependency vulnerability policy (CI detect + block, no Dependabot PRs) | Accepted |

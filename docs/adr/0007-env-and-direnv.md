# 0007. Configuration via .env + direnv (.envrc)

- **Status:** Accepted
- **Date:** 2026-06-28

## Context

We need per-machine config and secrets (provider keys, DB URL, model names) kept
out of git, and a frictionless local dev shell that auto-loads them and the
project's virtualenv.

## Decision

- Runtime config lives in **`.env`** (git-ignored), templated by committed
  **`.env.example`**. Loaded by `pydantic-settings` (`QUIRE_` prefix) at runtime.
- **`.envrc`** (direnv) auto-loads `.env` and activates the uv-managed `.venv` on
  `cd`, so `python` / `quire-smoke` work without `uv run`. It is **git-ignored too**
  — only the committed **`.envrc.example`** template is tracked — so no
  machine-specific or personal content can leak into the public repo.
- Only `*.example` templates are committed; the real `.env` / `.envrc` stay local.

## Consequences

- Entering the directory yields a ready shell (env + venv); no manual activation.
- Each contributor copies `*.example` → real files and runs `direnv allow` once;
  secrets and machine-specific config stay local.
- Templates (`.env.example`, `.envrc.example`) must be kept in sync with the real
  files they document.

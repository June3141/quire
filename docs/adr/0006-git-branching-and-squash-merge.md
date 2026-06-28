# 0006. Git branching: main / develop / feature + squash merge

- **Status:** Accepted
- **Date:** 2026-06-28

## Context

A solo flagship repo still benefits from a clean, legible history (it's part of the
portfolio). We want a simple, conventional flow without release-branch ceremony.

## Decision

- **`main`** — stable / releasable.
- **`develop`** — integration branch; default base for PRs.
- **`feature/*`** — branched from `develop`, one per unit of work.
- Merge **feature → develop via a GitHub Pull Request, squash-merged** (one commit
  per feature on develop). Periodically merge `develop` → `main` for releases.
- Repo settings enforce the strategy: squash merge only (no merge-commit, no
  rebase-merge), delete head branch on merge.
- Commit/PR style: Conventional Commits + gitmoji (`<type>: <emoji> <subject>`).

## Consequences

- `develop` history is one tidy commit per feature; `main` tracks releases.
- The PR is the review/squash point even for solo work.
- Requires configuring GitHub merge settings (and re-authenticating `gh`).

# 0008. Secret scanning (layered)

- **Status:** Accepted
- **Date:** 2026-06-28

## Context

The repo is public; a leaked credential is the classic catastrophic failure. No
single tool catches everything — fast regex scanners miss live-credential context,
deep scanners are too slow for a commit hook, and platform scanning only sees what
is already pushed. Defense in depth is the established 2026 practice.

## Decision

Run three complementary layers:

1. **Platform backstop** — GitHub Secret Scanning + Push Protection (already
   enabled for the public repo). Blocks known provider-pattern secrets at push.
2. **pre-commit (fast, local)** — a regex scanner that blocks in milliseconds
   before the commit lands. Tool: **gitleaks** (mature, de-facto standard;
   SARIF → GitHub code scanning). **betterleaks** — gitleaks' original author's
   drop-in successor with better false-positive reduction — is an accepted swap at
   ~zero cost (config-compatible). The exact pick is an implementation detail of
   the rollout (issue #3).
3. **CI (deep, verified)** — **TruffleHog `--only-verified`** fails the build only
   when a detected credential is confirmed *live*, giving a high-signal gate; the
   pre-commit regex scanner also runs in CI over the full tree.

## Consequences

- Each layer catches what the others miss (push-time patterns, commit-time regex,
  CI-time live verification).
- `--only-verified` keeps CI low-noise (no failing on dead/example secrets).
- Slightly more CI/hook config to maintain; two scanners to keep updated.

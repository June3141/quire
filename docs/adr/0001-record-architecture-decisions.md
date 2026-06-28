# 0001. Record architecture decisions

- **Status:** Accepted
- **Date:** 2026-06-28

## Context

quire is a flagship/portfolio project; the *reasoning* behind design choices is
part of its value (it's meant to demonstrate engineering judgement, not just a
working app). Decisions made in chat or commit messages get lost.

## Decision

Keep an append-only log of architecturally significant decisions as ADRs under
`docs/adr/`, lightweight Nygard style, one decision per numbered file.

## Consequences

- Future-me and reviewers can see *why*, not just *what* — directly useful for the
  portfolio/interview narrative.
- Small ongoing cost: each significant decision needs a short write-up.
- Decisions are immutable; changes are made by adding a superseding ADR.

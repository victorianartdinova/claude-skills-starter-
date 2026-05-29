---
name: grillme
description: |
  Interview me relentlessly about every aspect of a plan until shared
  understanding is reached. Walks the design tree depth-first, asking one
  question at a time via AskUserQuestion.
allowed-tools:
  - AskUserQuestion
  - Read
  - Grep
  - Glob
---

Interview me relentlessly about every aspect of this plan until we reach a shared understanding. Walk down each branch of the design tree, resolving dependencies between decisions one-by-one. Use `AskUserQuestion` to get my feedback.

Rules:
- One question at a time via `AskUserQuestion`. Never batch.
- Depth-first: finish a branch before switching to a sibling.
- Start with the single biggest unresolved decision — the one that gates the most downstream choices.
- Probe assumptions; don't propose designs unless asked.
- Flag contradictions with earlier answers immediately.
- Stop when every branch is decided or explicitly deferred. Summarize the locked-in plan.

Context / target of the interview: $ARGUMENTS

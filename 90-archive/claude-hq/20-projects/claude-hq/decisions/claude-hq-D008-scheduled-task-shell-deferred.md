---
type: decision
cssclasses:
  - hq-decision
project: claude-hq
id: D008
status: deferred
date: 2026-11-22
supersedes:
---

## Context
Blueprint §8 Q4: do scheduled tasks on the Mac get a shell? Test F in [[2026-11-22-claude-hq-phase-1-tests-to-run]].

## Decision
Q4 is **inconclusive** and deferred to Phase 7. It does not block closing Phase 1 (Rick, 2026-11-22).

## Why
19:08 run: a one-off cloud scheduled task bound to the Mac with Claude-HQ attached reported success in 3 seconds but wrote no `.claude/scratch/q4-result.md`. Shell access from a scheduled run is unproven.

## Consequences
- **Phase 2:** none. Scripts are built to run from any shell surface.
- **Phase 7:** first step is a re-test: check that run's history in the Claude app, then try a local Claude Code scheduled task. If neither proves a shell, use the §8 fallback: sweeps and audit checks run weekly in a Claude Code session.
- Phases 3–6: no impact.

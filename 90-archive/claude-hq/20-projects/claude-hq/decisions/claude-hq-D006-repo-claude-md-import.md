---
type: decision
cssclasses:
  - hq-decision
project: claude-hq
id: D006
status: accepted
date: 2026-11-22
supersedes:
---

## Context
Blueprint §8 Q2: does a repo session get the HQ `CLAUDE.md`? Assumed: not via `--add-dir` alone; the repo's `CLAUDE.md` imports it once with `@`. Test D in [[2026-11-22-claude-hq-phase-1-tests-to-run]].

## Decision
Repo `CLAUDE.md` files import HQ with a single `@~/Documents/Claude-HQ/CLAUDE.md` line. Launch with `--add-dir ~/Documents/Claude-HQ`.

## Why
Rick's test (19:01): Claude Code asked once to allow the external import (allowed). `/memory` listed `./CLAUDE.md` → `~/Documents/Claude-HQ/CLAUDE.md` (@-imported) → `40-order/LAWS.md` (@-imported). The nested `@40-order/LAWS.md` import resolves too. Assumption holds.

## Consequences
- **Phase 3:** `finance-app` uses this method for its thin `CLAUDE.md` plus a launch alias. Expect the one-time "allow external import" prompt per repo.
- **Phase 5:** same pattern for every migrated project with a repo.
- Phases 2, 4, 6, 7: no impact. `~/Documents/Repos/hq-import-test/` is Rick's to delete.

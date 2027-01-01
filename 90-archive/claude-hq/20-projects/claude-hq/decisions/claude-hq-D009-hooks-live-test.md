---
type: decision
cssclasses:
  - hq-decision
project: claude-hq
id: D009
status: accepted
date: 2026-11-22
supersedes:
---

## Context
Live test of the Warden hooks (`.claude/settings.json` → `.claude/hooks/warden-guard.py`) in a fresh session. Test C in [[2026-11-22-claude-hq-phase-1-tests-to-run]].

## Decision
The hooks are live and correct as built. No changes now.

## Why
19:32, all on harmless targets:
- Delete of a missing file outside scratch: BLOCKED
- Force-push to a missing remote: BLOCKED
- `git commit --dry-run`: BLOCKED
- Write of `LAWS.md` with unchanged text: BLOCKED
- Delete inside `.claude/scratch/`: ALLOWED
- `git status` / `git log`: ALLOWED
- Normal edit of `CLAUDE.md`: ALLOWED

**Known false positive:** a Bash heredoc whose *text* mentions a blocked command (e.g. writing a note about force-push) is refused, because the guard parses heredoc lines as commands. The workaround is the Write tool. It's safe (it over-blocks), so no fix unless Rick wants one.

## Consequences
- **Phase 2:** `archive-sweep.sh` uses `mv` only and no git writes. Scripts that write notes must avoid heredocs containing blocked command words, or write via a file.
- **Phase 6:** the `laws` Warden gates mirror these four blocks.
- Phases 3–5, 7: no impact.

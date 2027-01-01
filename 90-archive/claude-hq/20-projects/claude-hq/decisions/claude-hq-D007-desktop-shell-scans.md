---
type: decision
cssclasses:
  - hq-decision
project: claude-hq
id: D007
status: accepted
date: 2026-11-22
supersedes:
---

## Context
Blueprint §8 Q1: can Claude Desktop run the grep/awk scans? Test E in [[2026-11-22-claude-hq-phase-1-tests-to-run]].

## Decision
Desktop chats with the Claude-HQ folder connected run the same shell scans as Claude Code. The partial-read fallback isn't needed.

## Why
18:59 test: a desktop-linked chat had a Mac shell (device_bash). grep, awk and sed worked, and the boot step-3 scan for `claude-hq` returned the expected file. Assumption holds.

## Consequences
- **Phase 2:** scripts in `.claude/scripts/` can be called from Desktop and Claude Code alike; workflow contracts need no Desktop variant.
- **Phase 7:** a Desktop-side check-in can call `hq-scan` directly (subject to Q4, [[claude-hq-D008-scheduled-task-shell-deferred]]).
- Phases 3–6: no impact.

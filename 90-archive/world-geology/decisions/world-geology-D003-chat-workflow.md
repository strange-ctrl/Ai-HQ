---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D003
status: accepted
date: 2026-11-22
supersedes:
---

## Context
Rick works in many short chats, one open at a time, and decides when to switch. Every chat pays a boot, so token efficiency is the top design rule. Rules in full: [[world-geology.instructions#Commands in full]].

## Decision
1. **Commands.** Main thread: `start` (full boot, first chat of a session) and `continue` (light boot + Now). Side chats: `task:`, `prompt:`, `handover:`; they never rewrite Now. Leaving: `handover for:`, `checkpoint`, `Run the session-end ritual`.
2. **Top-half reads.** Instructions and persona are read to `## Detail`; the state file to the end of Now, or frontmatter only in a light boot.
3. **Files.** Saved prompts in `prompts/` (`world-geology-<name>.prompt.md`). Handovers in `handovers/` (`YYYY-MM-DD-HHMM-world-geology-<title>.handover.md`), `status: open` → `used`.
4. **Budgets.** `start` ≤ ~2,000 words at boot; light boot ≤ ~1,000. Over budget is said in 1 line.
5. **Daily log.** One log per day, `50-logs/YYYY-MM-DD-world-geology.log.md`, append-only with `printf >>`. This is an exception to the per-session `YYYY-MM-DD-HHMM-<slug>.log.md` rule in `CLAUDE.md`.

## Why
Rick's design for the Phase 3 pilot. Short chats make a full boot per chat too costly.

## Consequences
- `audit-due.sh` counts log files matching `YYYY-MM-DD-HHMM-<slug>.log.md`. Daily logs don't match, so this project's activity isn't counted.
- The archive sweep doesn't yet handle `status: used` handovers; they stay where they are until the workflow is changed.
- `CLAUDE.md`, the templates and scripts are unchanged. Making this the default for all projects is put to the 29 Nov review: [[2026-11-22-world-geology-chat-workflow-default]].

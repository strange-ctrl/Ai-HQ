---
type: workflow
name: morning-check-in
version: 1.0
used_by: [claude-hq]
updated: 2026-11-22
status: active
script: .claude/scripts/hq-scan.sh
---
# Morning check-in (contract; changes need Rick's approval, Law 8)
**Frontmatter-only by contract** (blueprint §4.3). Run from Claude-HQ on any surface with a shell.

1. `.claude/scripts/hq-scan.sh states`: status, phase, now, blocker, needs_me, updated for every project.
2. `.claude/scripts/hq-scan.sh counts`: unclosed inbox items per project.
3. Last check-in = the date in the newest `10-inbox/*-claude-hq-morning-check-in*.md` filename (none: the last 24 hours). Open a state **body** only where `blocker` is set or `updated` is newer than that.
4. Write one `fyi` item, `10-inbox/YYYY-MM-DD-claude-hq-morning-check-in.md`: Ask is the standard fyi line; Context is one line (projects with blockers, items needing Rick); the per-project digest goes under `## Detail`, one line each.
5. Append one line to this session's log.

**Never opens** boards, logs, specs, decisions, project files or inbox bodies. **Never writes** state files (Law 5).

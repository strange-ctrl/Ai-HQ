---
type: workflow
name: archive-sweep
version: 1.0
used_by: [claude-hq]
updated: 2026-11-22
status: active
script: .claude/scripts/archive-sweep.sh
---
# Archive sweep (contract; changes need Rick's approval, Law 8)
The archive rules live here, not in `CLAUDE.md`. Rules from blueprint §2.4 and [[claude-hq-D010-sweep-and-audit-rules]] and [[claude-hq-D011-phase-2-contracts]].

| Item | Eligible when (frontmatter or filename only) | Goes to |
|---|---|---|
| Inbox item, any kind | `status: closed` and `closed:` 7+ days ago | `90-archive/YYYY-MM/` (month of `closed:`) |
| Session log | filename date 30+ days ago | `90-archive/YYYY-MM/logs/` |
| Audit report | `open_findings: 0` and `date:` 30+ days ago | `90-archive/YYYY-MM/reports/` |
| Board Done card | ` @done YYYY-MM-DD` 30+ days ago | appended to `90-archive/YYYY-MM/YYYY-MM-<slug>.board-done.md`, removed from the board |
| Scratch file | older than 24 hours | deleted (Law 1 exception) |
| Anything else | never | not moved |

**Run** (weekly, from Claude-HQ on a shell surface):
1. First week: `.claude/scripts/archive-sweep.sh --dry-run` only. It changes nothing and writes one `fyi` item listing what it would do.
2. After Rick has seen one dry run: `.claude/scripts/archive-sweep.sh --apply`.
3. Append the script's summary line to this session's log.

**Guarantees:** moves use `mv` and never overwrite (a clash is flagged). Nothing is deleted outside `.claude/scratch/`. No git writes. Anything that doesn't match a rule exactly (no `closed:`, bad date, odd filename, report without `open_findings:`) is left alone and listed in one `approval` item (Law 2).

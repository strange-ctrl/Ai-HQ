---
type: workflow
name: audit-run
version: 1.0
used_by: [claude-hq]
updated: 2026-11-22
status: active
script: .claude/scripts/audit-due.sh
---
# Audit run (contract; changes need Rick's approval, Law 8)
Triggers are activity-based (blueprint §4.6, [[claude-hq-D010-sweep-and-audit-rules]]). Run from Claude-HQ in Claude Code (subagents needed).

1. `.claude/scripts/audit-due.sh`. No output means nothing is due: log one line and stop.
2. For each line `<inquisitor> <target> <diff|full> <reasons>`: spawn that Inquisitor's agent (`.claude/agents/<inquisitor>.md`) with its charter, rubric, the target's paths and the audit kind. `diff` covers only files changed since the last report; `full` covers everything in scope. Subagents inherit `CLAUDE.md` and LAWS ([[claude-hq-D002-subagent-claude-md-inheritance]]); the brief carries only the task.
3. The Inquisitor writes one report from the report template: `40-order/reports/YYYY-MM-DD-<inquisitor>-<target>.md`, with `phase:` (the target's current phase) and `open_findings:`. It never implements fixes (Law 7).
4. Raise one `review` inbox item for the target, linking the report, with one `## F#.` per finding group, and put `open_findings: N` in its frontmatter.
5. `audit-run` never writes state files (Law 5). The target's lead copies `open_findings` into its state file at its next session end ([[claude-hq-D011-phase-2-contracts]]).
6. Append one line per audit to this session's log.

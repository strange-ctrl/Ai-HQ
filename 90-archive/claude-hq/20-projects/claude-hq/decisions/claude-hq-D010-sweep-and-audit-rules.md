---
type: decision
cssclasses:
  - hq-decision
project: claude-hq
id: D010
status: accepted
date: 2026-11-22
supersedes:
---

## Context
`archive-sweep.sh` and `audit-due.sh` needed five rules the blueprint (§2.4, §4.6) leaves open. Approved by Rick in [[2026-11-22-claude-hq-approve-phase-2-sweep-rules]].

## Decision
1. The sweep moves closed inbox items of **every kind** (blueprint §2.4; the handover's "fyi only" is dropped).
2. When Claude closes an inbox item it writes `closed: YYYY-MM-DD`. The sweep ages items by that field only. Items closed before this rule got `closed: 2026-11-22`. A closed item without `closed:` is never moved; it's flagged for approval.
3. When Claude moves a board card to Done it appends ` @done YYYY-MM-DD`. Only dated Done cards older than 30 days are swept; undated ones stay.
4. Reports carry `phase:` (the target's phase at audit time). `audit-due` compares it with the state file's `phase` for `milestone:phase-end`.
5. The sweep deletes files in `.claude/scratch/` older than 24 hours (Law 1 exception).

## Why
Frontmatter-only, deterministic eligibility; file modification dates are unreliable under Obsidian and Git.

## Consequences
- Templates: `closed:` added to `inbox.md`, `phase:` added to `report.md`.
- `CLAUDE.md`: the inbox close rule and board step mention `closed:` and `@done`.
- **Open issue:** Phase 4's source CSVs sit in `.claude/scratch/` and would be deleted under rule 5. Resolved in the contracts approval before any sweep runs for real.

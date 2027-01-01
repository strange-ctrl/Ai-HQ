---
type: decision
cssclasses:
  - hq-decision
project: claude-hq
id: D011
status: accepted
date: 2026-11-22
supersedes:
---

## Context
Phase 2 workflow contracts needed approval (Law 8), plus three gaps. Approved by Rick in [[2026-11-22-claude-hq-approve-phase-2-contracts]].

## Decision
1. [[morning-check-in]], [[archive-sweep]] and [[audit-run]] are approved and `status: active`.
2. The Phase 4 source files moved from `.claude/scratch/` to `20-projects/claude-hq/outputs/`, so the 24-hour scratch rule can't delete them.
3. `audit-run` never writes state files. It puts `open_findings: N` on the review item, and the target's lead copies it into its state file at session end (`CLAUDE.md` session-end step 1).
4. Board archives are named `90-archive/YYYY-MM/YYYY-MM-<slug>.board-done.md`, so filenames stay unique across the vault.

## Why
Keeps Law 5 (single writer) and the unique-filename rule intact, and protects the Phase 4 inputs.

## Consequences
- Blueprint §2.4 board-archive filename and §4.6 "audit-run updates state" are superseded.
- Phase 6: Inquisitor review items carry `open_findings:` in frontmatter.
- Phase 7: the scheduled sweep can run `--apply` after the first dry-run week.

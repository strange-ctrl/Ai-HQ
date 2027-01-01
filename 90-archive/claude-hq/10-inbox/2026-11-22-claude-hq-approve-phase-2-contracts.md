---
type: inbox
cssclasses:
  - hq-inbox
kind: approval
project: claude-hq
from: claude
status: closed
done: true
decision: approved
priority: high
created: 2026-11-22
closed: 2026-11-22
---
## Ask
Approve the three workflow contracts (Law 8) and settle three gaps.

## Context
[[morning-check-in]] · [[archive-sweep]] · [[audit-run]] · [[2026-11-22-claude-hq-archive-sweep-dry-run]] · [[#Detail]]

## Q1. Phase 4 CSVs sit in scratch; the sweep would delete them.
- [x] a. Move them to `claude-hq/outputs/` **(recommended)**
- [ ] b. Sweep skips files listed in `.keep`
> Answer:

## Q2. Who writes `open_findings` into a state file?
- [x] a. Target's lead, at session end **(recommended)**
Why: keeps Law 5 single-writer intact.
- [ ] b. `audit-run` writes that one field
> Answer:

## Q3. Monthly board archives share one filename.
- [x] a. Name them `YYYY-MM-<slug>.board-done.md` **(recommended)**
- [ ] b. Keep the blueprint name
> Answer:

## Decision
- [x] Approve
- [ ] Changes (write them below)
- [ ] Reject
> Changes:

Outcome: contracts approved and active; Q1–Q3 all a. Recorded in [[claude-hq-D011-phase-2-contracts]].

## Detail
- **Scripts (all in `.claude/scripts/`, all tested on fixtures and dry-run on the real vault):**
  - `hq-scan.sh inbox|open|counts|states`: frontmatter only. Real vault: nothing answered, 0 open items before this one, 9 projects read.
  - `archive-sweep.sh --dry-run|--apply`: real vault today: 0 moves, 0 flags (everything is less than 7 days old). On a copy of the vault dated 2026-12-23: 11 moves (7 closed inbox items, 4 logs), 0 flags. On a fixture: moves, board Done-lane rewrite, scratch clean-up and all 5 flag types worked; nothing outside scratch was deleted.
  - `audit-due.sh`: real vault: nothing due (no charters until Phase 6). Fixture: baseline, activity, phase-change and quarterly triggers all fire correctly.
- **Q1:** `.claude/scratch/` holds `artefacts.csv`, `conversations.csv`, `conversation-clusters.csv`, `projects.csv` and `inbox-status.md`, which are the Phase 4 inputs. They'd become eligible 24h after creation. Option a is a move of 5 files (Law 3 asks for approval). I won't run `--apply` until this is settled.
- **Q2:** Law 5 says only a project's lead rewrites its state file. Option a: `audit-run` puts the count in the review item, and the target's lead copies it at its next session end.
- **Q3:** "Filenames are unique across the whole vault", but `90-archive/2026-11/claude-hq.board-done.md` and `90-archive/2026-12/claude-hq.board-done.md` would clash.
- **Contract choice to check:** the morning check-in takes "last check-in" from the newest morning-check-in item's filename date, or the last 24h if there's none.
- Dashboard: the `open_findings` column was added to Active projects, and the state template has `open_findings: 0`.

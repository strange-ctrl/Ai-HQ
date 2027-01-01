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
closed: 2026-11-22
priority: high
created: 2026-11-22
---
## Ask
Five rule gaps block `archive-sweep.sh` and `audit-due.sh`. Tick one per question.

## Context
[[#Detail]] · blueprint §2.4, §4.6

## Q1. Which closed inbox items does the sweep move?
- [x] a. All kinds **(recommended)**
- [ ] b. `fyi` only
> Answer:

## Q2. How is "closed 7+ days" dated?
- [x] a. Claude writes `closed:` date **(recommended)**
- [ ] b. File modified date
> Answer:

## Q3. Done cards carry no date. Age them how?
- [x] a. Claude dates cards entering Done **(recommended)**
- [ ] b. Never sweep boards
> Answer:

## Q4. Where does `audit-due` find the last-audited phase?
- [x] a. New `phase:` field in reports **(recommended)**
- [ ] b. Only audit on manual request
> Answer:

## Q5. Sweep deletes scratch files older than 24h?
- [x] a. Yes **(recommended)**
- [ ] b. No, leave scratch alone
> Answer:

## Decision
- [x] Approve
- [ ] Changes (write them below)
- [ ] Reject
> Changes:

Outcome: all five approved as recommended. Recorded in [[claude-hq-D010-sweep-and-audit-rules]].

## Detail
- **Q1:** blueprint §2.4 says any inbox item closed 7+ days; the handover says closed `fyi` items. They differ.
- **Q2:** inbox frontmatter has only `created:`. Option a adds `closed: YYYY-MM-DD` to the template, written by Claude when closing. Existing closed items get `closed: 2026-11-22`. File dates (b) change whenever Obsidian or Git touches a file, so they're unreliable.
- **Q3:** Kanban cards have no date. Option a: Claude appends ` @done YYYY-MM-DD` to a card when it moves it to Done. Undated Done cards are never moved. The sweep rewrites only the board's Done lane and appends to `90-archive/YYYY-MM/<slug>.board-done.md`.
- **Q4:** `milestone:phase-end` needs the phase at the last audit. Option a adds `phase:` to the report template; `audit-due` compares it with the state file's `phase`. Log counts use filenames only (`50-logs/*-<slug>.log.md` newer than the last report's date).
- **Q5:** Law 1 already allows deleting inside `.claude/scratch/`. Option b means scratch grows until cleaned by hand.
- Already built and tested: `.claude/scripts/hq-scan.sh` (inbox · open · counts · states). Workflow contracts come next, for approval under Law 8.

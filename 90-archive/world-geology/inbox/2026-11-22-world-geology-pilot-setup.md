---
type: inbox
cssclasses:
  - hq-inbox
kind: question
project: world-geology
from: claude
status: closed
done: true
priority: med
created: 2026-11-22
closed: 2026-11-22
---
## Ask
Set up `world-geology` (the Vale) as a second pilot. It has no repo or work vault yet.

## Context
[[world-geology.project]] · [[#Detail]]

## Q1. Where should the Vale's working files live?
- [ ] a. New vault `Obsidian Vaults/The Vale` **(recommended)**
Why: it's a knowledge project, and the blueprint gives those a work vault.
- [x] b. Inside `The Red Maw of Doom` vault
- [ ] c. New repo (heightmap scripts)
> Answer:

## Q2. Which app will you use it from?
- [x] a. Claude Desktop, folders connected **(recommended)**
- [ ] b. Claude Code, alias `hq-vale`
> Answer:

## Q3. When does its pilot end?
- [x] a. With finance-app, 29 Nov **(recommended)**
- [ ] b. One week from first session
> Answer:

## Q4. Migrate it fully now (Phase 5 step)?
- [x] a. Yes, during pilot setup **(recommended)**
- [ ] b. Pilot only, migrate later
> Answer:

Outcome: Q1 b (Red Maw vault), Q2–Q4 a. Migrated: [[world-geology-D001-pilot-setup]], [[world-geology.state]]. Follow-up: [[2026-11-22-world-geology-provide-docs]].

## Detail
- It comes from the Claude Project "RMoD Landscape Consultant" (3 docs: `vale13_heightmap_v1_README.txt`, `vale13_range_heightmap_v2_README.txt`, `vale13_audit_handover.md`). These are listed in `20-projects/claude-hq/outputs/projects.csv`.
- **Q1 a:** I create an empty vault folder. Work vaults are read-only unless a task says otherwise (Law 4), so the pilot task makes this one writable.
- **Q2 a:** Desktop runs the shell scans ([[claude-hq-D007-desktop-shell-scans]]). Its pilot log line is the same as finance-app's.
- **Q4 a:** fill in the project file (`work_vault`, `load:`), write a real first state file, and give you steps to wind down the Claude Project. It moves ahead of `roll-smith` in the Phase 5 order.

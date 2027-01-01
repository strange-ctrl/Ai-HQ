---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D002
status: accepted
date: 2026-11-22
supersedes:
---

## Context
The old Claude Project's persona sat as `Instructions.md` at the work vault root, and every chat had to read all ~1,290 words of it. Library harvesting is planned for Phase 4.

## Decision
1. Harvest it now, ahead of Phase 4, as [[landscape-consultant]] (v1.0, `used_by: [world-geology]`): a Core of ≤200 words, then `## Detail` with the rest, compressed but complete.
2. Claude Project mechanics ("this conversation, plus any files in this project") are replaced by "State lives in Claude-HQ; follow the boot." The "no world bible" rule is kept; the HQ state file isn't one.
3. Vale-specific content (the campaign premise and its gating rule) moves to [[world-geology.instructions]].
4. The original is archived, verbatim, as [[world-geology-landscape-consultant.prompt]] in the project's `archive/` folder. [[landscape-consultant]] is the only live version.
5. `load: [landscape-consultant]` in [[world-geology.project]].

## Why
Rick asked for it for the pilot. Boots read only the Core, which cuts the persona's boot cost by about 85%.

## Consequences
- An early harvest: Phase 4 should review it rather than redo it.
- Edit the library copy only. The archived original is never loaded.

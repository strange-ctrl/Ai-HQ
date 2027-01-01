---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D038
status: accepted
date: 2026-12-23
supersedes:
---

## Context
S5e ([[world-geology-s5c2-work-order.spec]]): the finished S5c2 height map is kept as it is ([[world-geology-D036-s5c2-map-kept-as-it-is]]). Its four maps and the notes had to be accepted before promotion.

## Decision
Rick, 2026-12-23, in chat:
1. **Maps 1, 6, 9 and 10** on rev 2 accepted (20:44).
2. **Notes** for rev 2 accepted (21:23).
3. **v4 rev 2 is current** (21:25). Moves approved under Law 3:
   - `Mapping/current-v4/` → `Mapping/archive/v4/`, with the 15 maps that weren't redrawn. The notes still show them, labelled "v4, before the 2026-12 changes".
   - New `Mapping/current-v4r2/`: `dem/` (height map `vale13_range_heightmap_v4r2_s5c2_*`, decoded `bbe5c0dc…499a23c`), `maps/`, `scripts/`.
   - Old notes → `archive/v4/Landscape Notes v4 2026-12-19.md`.
4. **HANDOVER §3** (vault copy): lake 113.5 km², deepest 181 m, mean 88 m, 10.0 km³.

**Choices Claude made in the maps, shown to Rick:** riverside forest 2–5 km from the main river (was a flat 9 km); wetlands split into permanent and seasonal; rainfall re-graded on the new SW divide (mean 1,443 mm).

## Consequences
- This is the pristine baseline for P4 on. S6 (satellite render) is what's left of P3.
- Build stages, tests and patches stay in `drafts/v4r2/`. Nothing was deleted.
- The straight step at y 118 barely shows on maps 9 and 10, but may show in a satellite render ([[world-geology-known-map-issues.spec]]).
- The audit-kit repo copy of HANDOVER still differs (held, B013).

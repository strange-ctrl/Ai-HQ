---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D011
status: accepted
date: 2026-12-08
supersedes:
---

## Context
The board's DEM audit card asked for v1 and v2 of the height map to be audited against `audit-kit/HANDOVER.md` §3. It needed the v1 TIFF, which was never added to the vault. Since then the science audit has covered v2 and v3 ([[2026-12-05-science-plausibility-world-geology]]), and the current height map is v3 rev 3.

## Decision
1. **Height map v1 is retired as superseded.** It is no longer used, and no further work refers to it.
2. **The DEM audit card is retired.** Its v2 half is covered by the science audit, and its v1 half is no longer needed.
3. Audits from now on cover the current height map only (v3 onward).

## Consequences
- The v1 TIFF does not need to be added to the vault.
- No files are moved or deleted: v1 was never in the vault.
- Notes in the state file about the missing v1 DEM and the DEM audit card are dropped at the next state rewrite.

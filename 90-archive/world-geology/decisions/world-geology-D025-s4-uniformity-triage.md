---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D025
status: accepted
date: 2026-12-17
supersedes:
---

## Context
P3 S4 ([[world-geology-p3-audits-and-satellite.spec]]): full uniformity audit of v4 rev 1, [[2026-12-17-uniformity-world-geology]] (40/100; WG-UN-001 to 013: 4 high, 7 med, 2 low). Review item [[2026-12-17-world-geology-review-uniformity-audit]].

## Decision
Rick, 2026-12-17, in chat ("accept all recommendations"):
1. **F1, seams (WG-UN-001, 011, 012):** accepted. Divide-ring band, floor build lines and grooves, inner-range N–S/E–W seams.
2. **F2, straight and grid-direction channels (WG-UN-002, 003, 004):** accepted. Plateau and savanna rivers, inner design valleys and fan channels, grid-following floor flow.
3. **F3, featureless savanna and floor (WG-UN-005, 006):** accepted.
4. **F4, mountain grain and roughness (WG-UN-007, 008, 009):** accepted. SE outer face, 45° fine grain, NW plateau texture.
5. **F5, concavity and blind-check result (WG-UN-010, 013):** later. Re-measure after S5; no patch of their own.

## Why
The four high findings are visible at a glance on the whole-range hillshade, and the blind reviewer picked out 8 of 10 Vale windows. S5 exists to fix exactly these before the satellite render.

## Consequences
- S5 builds the accepted fixes as **v4 rev 2** in `Mapping/drafts/`, smallest change first, using each finding's `patch:` note. `current-v4/` and `drafts/v4r1/` are untouched.
- Every patch holds the HANDOVER §3 facts named in the report (catchment 44,016 km² and 1,510 m saddle, river below B, savanna 600–700 m, floor heights, levees, trench, gorge head y ≈ 118–120).
- After rev 2: probe, short science diff audit of the changed areas (science notes on 001, 003, 004, 006, 010, 012), a uniformity diff re-run (which re-measures F5), Rick approves, promote, redraw affected maps.
- Several fixes cover large areas (savanna 92,900 km², NW plateau, divide band), so S5 may need more than one chat; how to split it is asked in chat at the start of S5.

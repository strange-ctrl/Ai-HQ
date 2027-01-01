---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D028
status: accepted
date: 2026-12-19
supersedes:
---

## Context
The missing-features audit ([[2026-12-19-missing-features-audit-world-geology]]) found 16 gaps (GAP-01 to 16: 4 A, 6 B, 2 C, 4 D) and, in passing, two likely height-map errors.

## Decision
Rick, 2026-12-19, in chat:
1. **All 16 gaps are accepted,** including the optional ones (C).
2. **Both errors get fixed:** the dead-level table at ~3,057 m near (118, 191), ~48 km²; and the raised strip below B, about (181, 45) to (195, 20), ~37–48 m above the savanna.
3. **Timing:** all of it goes in when the new map set is made (S5, v4 rev 2). Nothing changes before then, notes included.

**Defaults Claude took** where the report gave a choice (Rick can change any of them before the build):
- **Optional height-map versions are built, not just noted** (GAP-04, 05, 08, 11, 16).
- **GAP-01:** the western tributaries get trenches, not their own rock bar and falls.
- **GAP-04:** the scar goes on the east wall, x 178–182, y 65–72.
- **GAP-13:** map symbols only.
- **GAP-07, 09, 10, 12:** notes, plus symbols for 07.
- **Table:** replaced with eroded mountain terrain like its surroundings (*changed the same day to a rolling old upland, [[world-geology-D029-landscape-timeline]]*). **Strip:** lowered to the savanna beside it.

## Why
Rick wants the landscape complete before the maps are redrawn, and one combined run avoids drawing them twice.

## Consequences
- S5 in [[world-geology-p3-audits-and-satellite.spec]] carries the work list and build order. S5 grows a lot and needs several chats; the split is still to be agreed.
- GAP-01 is in the same place as the parked gorge-head question (WG-UN-011). Settle them together.
- GAP-08 (strike ridges and valleys) bears on the open lode sites ([[world-geology-D026-metals-and-gems]]). Settle the sites first.
- GAP-02, 03 and 06 change more terrain than the fixes in [[world-geology-D025-s4-uniformity-triage]], so the science re-check after S5 must cover them.
- HANDOVER §3 holds throughout: no fixed fact is meant to move.

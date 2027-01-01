---
type: handover
project: world-geology
status: used
created: 2026-12-12
---

**Goal:** v4 stage S1 of [[world-geology-v4-rollout.spec]]: apply every audit fix to the floor on the 100 m design grid, then show Rick a preview and the floor cross-sections.

**Known:** v4 = the v3.1 draft plus all fixes WG-SP-010–021 ([[world-geology-D016-v4-scope]], accepted 2026-12-12). S0 is settled (the spec's S0 section):
- The river runs mid-floor towards the NW side at y ~165–229.
- The river passes through the remnant lake.
- The trench dies out ~70 km above the gorge head.
- The 1,510 m saddle stays the lowest point, so the 1,506 m col at (152.1, 70.1) is raised by ≥5 m.

The audit gives the targets and patches for each fix ([[2026-12-12-science-plausibility-world-geology]]). Above ~1,150 m, v3.1 is identical to v3 rev 3.

**Files:**
- `Mapping/drafts/v3.1/vale13_range_heightmap_v3.1_draft_metres.tif` (start grid).
- `Mapping/current-v3r3/dem/vale13_range_heightmap_v3_metres.tif`, only if an edit is easier redone from v3.
- `Mapping/drafts/v3.1/scripts/` (`build.py`, `pf.c`).
- `Mapping/drafts/v4/scripts/probes/`: the audit's probes; merge them into one reusable probe script first.
- Stage the TIFFs one per call; each takes a few minutes.

**First action:** stage the v3.1 TIFF and the probes. Write the single probe script and confirm it reproduces the audit's numbers on v3.1 (lake 121.9 km², catchment ~44,016 km² at (174.95, 67.05)).

**Done when:** the fixes in the spec's S1 order are applied. Then:
- The probes show each finding resolved.
- The design grid and the vector lines (channel, levees, lake fault) are saved to `Mapping/drafts/v4/work/` and the scripts to `Mapping/drafts/v4/scripts/`.
- The relief-and-rivers preview and the cross-sections are sent to Rick.
- `checkpoint` is done, and the S2 handover is written.

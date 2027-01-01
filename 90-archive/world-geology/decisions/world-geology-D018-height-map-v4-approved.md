---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D018
status: accepted
date: 2026-12-13
supersedes:
---

## Context
v4 S3 ([[world-geology-v4-rollout.spec]]) verified height map v4 at 50 m (decoded sha256 `e7ff91c9…ec7fea5`). The probe matches S1/S2 on every check ([[vale13_v4s3_results]]). Three points needed a call. First, the 50 m detail pass moved the divide slightly (43 km² gained, 44 km² lost, 99.9 % of v3 kept), although the spec said it would not. Second, the col at (152.1, 70.0) reads 1,515.5 m, not 1,512 m. Third, a one-cell pocket remains at (254.6, 265.3).

## Decision
Rick, 2026-12-13: **height map v4 is approved** as built, the gate before the maps.
1. **Divide swaps accepted.** They are high headwater patches (2,600–3,900 m, the largest 12 km²), with none near B, the saddle or the floor.
2. **Col kept at 1,515.5 m.** The saddle (1,510 m) stays the lowest point, now by 5.5 m.
3. **Pocket left as is.** It drains to the lake diagonally and is invisible at map scale.

4. **East-inflow fix (Rick, 2026-12-13, during S4).** At 50 m the ~950 km² eastern tributary bypassed the lake (lake catchment 6,042 km² against the design's 6,989 km²), which S3 did not measure. The design's inflow path is cut into the grid: 59 cells, at most 1.55 m. Lake catchment 6,996 km², every other probe check unchanged. Approved v4 is the fixed grid, decoded sha256 `4faf59d7…4815f3b3` (README, [[vale13_v4s3_results]]).

## Why
Pinning the divide would mean reworking the detail pass for a 0.1 % change. The col and the pocket change nothing a map or the notes rely on.

## Consequences
- Catchment above B is 44,016 km², and the v4 divide is the one to draw on every map.
- The S7 notes quote the col as ~1,515 m; the §3 saddle wording is unchanged.
- Map work (S4) uses the fixed grid in `Mapping/drafts/v4/dem/`. The probe now reports the lake catchment.

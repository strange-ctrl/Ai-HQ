---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D006
status: accepted
date: 2026-12-05
supersedes:
---

## Context
The first full science audit ([[2026-12-05-science-plausibility-world-geology]], 85/100) found nine issues. Rick accepted all five finding groups ([[2026-12-05-world-geology-review-science-audit]]) and decided that the range was glaciated in colder times (audit Q3).

## Decision
1. **Glaciation:** the range carried small glaciers in cold phases. The landscape keeps cirques and short U-shaped troughs on the High NE block and below the 3,950 m summit. There are no glaciers today.
2. **Height map v3** replaces v2 (now in `Mapping/archive/v2/`). It applies fixes WG-SP-002 to 009 as patched in the report; see `vale13_range_heightmap_v3_README.txt`.
3. **Defaults taken for the open owner questions** (Rick can reverse either):
   - Q2: 3,470 m stays the SW block's highest point; the 3,480 m point was lowered.
   - Q4: the DEM trench was cut back toward §3 (~40 m, dying out by ~100 km); §3 is unchanged.
4. **Q1:** Rick chose ~365 × 140 km ridge to ridge ([[2026-12-05-world-geology-vale-size-in-handover]]). HANDOVER §3 and the notes now say so.
5. **Revision 2 (same evening):** v3 was rebuilt. The first build had breach-carved slots along parts of the divide and kept v2's cliff seam there. Revision 2 uses a pit-free regrade, rebuilds the outer 0–2 km band next to the divide, and regrades the SW block too (Rick: "fix all of this").

## Consequences
- The catchment above B is 44,023 km² (v2: 44,008 km²).
- The 16-bit PNG base moved from 562.6 m to 560.0 m (scale 3,800 m).
- Approved full-DEM access ([[2026-11-22-world-geology-approve-full-dem-audit]]) now points at v3.

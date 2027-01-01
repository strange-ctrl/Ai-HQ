---
type: decision
cssclasses:
  - hq-decision
project: world-geology
id: D019
status: accepted
date: 2026-12-16
supersedes:
---

## Context
v4 S6 ([[world-geology-v4-rollout.spec]]) rendered maps 16–19 from the approved height map v4. The [[2026-12-16-1810-world-geology-v4-s6-maps-batch-c.handover]] left several points open. About a third of the v3.1 → v4 floor change fell outside its map 19 window. The rain model's script had been lost, so it had to be rebuilt from [[2026-12-05-landscape-consultant-vale-rainfall]].

## Decision
Rick, 2026-12-16:
1. **Map 19 window x 150–275, y 120–280** (not 180–280, 150–285). It now covers the whole NW tilt basin (S1 step 016, lowered by up to ~18 m) and the lower new course down to y ≈ 120.
2. **Map 19 floor-tuned style:** colour stretched over 990–1,100 m, 10 m contours from 1,010 to 1,090 m, relief exaggerated 4× (stated in the title). In the plain v3 style the floor came out one flat blue.
3. **Map 16 without a v3.1 line.** Same layout as the v3 sheet: v4 filled, v7 profile dashed.
4. **Map 17 as built:** bilinear colour and half the ray step (removes streaks at 2×), observer ground 1,012 m, and peaks labelled 3,804 m and 3,719 m (were 3,777 and 3,709). No wetland, because the mask wasn't saved after S4; not rebuilt.
5. **Map 18 compared with the v4 rainfall map** (the v3 field, catchment mean 1,442 mm), not the v7 ranges.
6. **Rebuilt rain model accepted as verified,** with a caption that says how it was rebuilt. Annual rain = (P0 + A × LT rate) × exp(−upwind rain / L), fitted on the v3 rev 3 catchment and floor statistics. The original calibrated on the savanna foot. Regions outside the fit match the v3 check within 1–5%; the NE block, inner SE slopes and outer SE face are within 10–15%, depending on where their outlines are drawn.

## Why
Each map shows what it exists for: map 19 the full floor change, map 16 the fit to v7, map 18 the gap between forced uplift and the map in use.

## Consequences
- On v4 the model gives a catchment mean of 751 mm (v3 rev 3: 750), so the 2026-12-05 verdict holds: about half the mapped rain needs convective rain over the mountains.
- S7: check anything that quotes 3,777 m or 3,709 m (Landscape Notes and HANDOVER don't).
- Constants and per-region results are in `Mapping/drafts/v4/scripts/s6/`.
